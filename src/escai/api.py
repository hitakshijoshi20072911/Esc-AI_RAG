from __future__ import annotations

import hmac
import logging
from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import Depends, FastAPI, Header, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware

from escai.generation import GenerationError, GenerationNotConfiguredError
from escai.pipeline import ESCAIPipeline
from escai.schemas import FeedbackRequest, GenerateRequest, RetrievalRequest
from escai.settings import get_settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("escai.api")
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.pipeline = None
    try:
        app.state.pipeline = ESCAIPipeline(settings)
        logger.info("ESCAI pipeline initialized")
    except Exception as exc:
        # The health endpoint remains available to explain missing local configuration/indexes.
        app.state.startup_error = f"{type(exc).__name__}: {exc}"
        logger.exception("ESCAI pipeline initialization failed")
    yield


app = FastAPI(
    title="ESCAI API",
    version="0.1.0",
    description="Evidence-grounded drafting for fictional, unclassified exercise reports.",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
)


def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    configured = settings.api_token.get_secret_value() if settings.api_token else ""
    if configured and (not x_api_key or not hmac.compare_digest(configured, x_api_key)):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")


def get_pipeline(request: Request) -> ESCAIPipeline:
    pipeline = getattr(request.app.state, "pipeline", None)
    if pipeline is None:
        detail = getattr(request.app.state, "startup_error", "Pipeline is not initialized")
        raise HTTPException(status_code=503, detail=f"ESCAI is not ready: {detail}")
    return pipeline


@app.get("/")
def root() -> dict:
    return {"service": "ESCAI API", "version": app.version, "docs": "/docs"}


@app.get("/health")
def health(request: Request) -> dict:
    pipeline = getattr(request.app.state, "pipeline", None)
    if pipeline is None:
        return {
            "status": "not_ready",
            "pipeline_loaded": False,
            "reason": getattr(request.app.state, "startup_error", "Pipeline has not initialized"),
        }
    return {
        "status": "ok",
        "pipeline_loaded": True,
        "generation_enabled": pipeline.generator is not None,
        "indexed_chunks": len(pipeline.retriever.chunks),
        "embedding_model": settings.embedding_model,
        "reranker_enabled": pipeline.retriever.reranker is not None,
        "chunker_version": pipeline.retriever.manifest.get("chunker_version"),
        "llm_model": settings.groq_model,
    }


@app.post("/v1/retrieve", dependencies=[Depends(require_api_key)])
def retrieve(req: RetrievalRequest, pipeline: ESCAIPipeline = Depends(get_pipeline)) -> dict:
    try:
        return pipeline.retrieve(req.query, req.inject_type, req.top_k)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Retrieval failed")
        raise HTTPException(status_code=500, detail="Retrieval failed; check server logs") from exc


@app.post("/v1/generate", dependencies=[Depends(require_api_key)])
def generate(req: GenerateRequest, pipeline: ESCAIPipeline = Depends(get_pipeline)) -> dict:
    try:
        return pipeline.generate(req)
    except (ValueError, FileNotFoundError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except GenerationNotConfiguredError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except GenerationError as exc:
        logger.warning("Generation provider error: %s", exc)
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Unexpected generation failure")
        raise HTTPException(status_code=500, detail="Generation failed; check server logs") from exc


@app.post("/v1/feedback", dependencies=[Depends(require_api_key)])
def feedback(req: FeedbackRequest, pipeline: ESCAIPipeline = Depends(get_pipeline)) -> dict:
    try:
        feedback_id = pipeline.store.add_feedback(req.run_id, req.rating, req.comment)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"saved": True, "feedback_id": feedback_id}


@app.get("/v1/history", dependencies=[Depends(require_api_key)])
def history(limit: int = 20, pipeline: ESCAIPipeline = Depends(get_pipeline)) -> dict:
    if not 1 <= limit <= 100:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 100")
    return {"items": pipeline.store.history(limit)}
