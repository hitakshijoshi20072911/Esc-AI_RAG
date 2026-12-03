from __future__ import annotations

import time
from typing import Any

from escai.generation import GenerationNotConfiguredError, ReportGenerator
from escai.retrieval import HybridRetriever
from escai.schemas import GenerateRequest
from escai.settings import Settings
from escai.storage import SQLiteStore
from escai.validation import validate_report


class ESCAIPipeline:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.retriever = HybridRetriever(settings)
        self.store = SQLiteStore(settings.db_path)
        self.generator: ReportGenerator | None = None
        if settings.groq_api_key is not None and settings.groq_api_key.get_secret_value().strip():
            self.generator = ReportGenerator(settings)

    def retrieve(self, query: str, inject_type: str, top_k: int | None = None) -> dict[str, Any]:
        started = time.perf_counter()
        evidence, stage, diagnostics = self.retriever.retrieve(query, inject_type, top_k)
        latency_ms = round((time.perf_counter() - started) * 1000, 2)
        return {
            "query": query,
            "inject_type": inject_type,
            "retrieval_stage": stage,
            "evidence": [item.to_dict() for item in evidence],
            "diagnostics": diagnostics,
            "latency_ms": latency_ms,
        }

    def generate(self, request: GenerateRequest) -> dict[str, Any]:
        if self.generator is None:
            raise GenerationNotConfiguredError(
                "GROQ_API_KEY is not configured; retrieval is available but generation is disabled"
            )
        total_started = time.perf_counter()
        retrieval_started = time.perf_counter()
        evidence, retrieval_stage, retrieval_diagnostics = self.retriever.retrieve(
            request.scenario, request.inject_type, request.top_k_doctrine
        )
        retrieval_ms = round((time.perf_counter() - retrieval_started) * 1000, 2)

        generation_started = time.perf_counter()
        generated = self.generator.generate(
            request.scenario,
            request.inject_type,
            evidence,
            temperature=request.temperature,
        )
        generation_ms = round((time.perf_counter() - generation_started) * 1000, 2)

        validation = validate_report(
            generated["output"], request.inject_type, request.scenario, len(evidence)
        ).to_dict()
        payload: dict[str, Any] = {
            "success": True,
            "inject_type": request.inject_type,
            "scenario": request.scenario,
            "output": generated["output"],
            "retrieval_stage": retrieval_stage,
            "doctrine_sources": [item.to_dict() for item in evidence],
            "validation": validation,
            "model": generated["model"],
            "usage": generated["usage"],
            "prompt_version": generated["prompt_version"],
            "generation_parameters": {"temperature": request.temperature, "top_k_doctrine": request.top_k_doctrine},
            "retrieval_diagnostics": retrieval_diagnostics,
            "latency_ms": {
                "retrieval": retrieval_ms,
                "generation": generation_ms,
                "total": round((time.perf_counter() - total_started) * 1000, 2),
            },
        }
        payload["run_id"] = self.store.save_run(payload)
        return payload
