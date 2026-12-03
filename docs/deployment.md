# Deployment path

## Recommended first public demo topology

Keep the interface simple:

- **Streamlit Community Cloud** for the UI, connected to the GitHub repository and entrypoint `src/escai/ui.py`.
- **Render Web Service** for FastAPI, deployed from the same repository with build command `pip install ".[api,rag]"` and start command `uvicorn escai.api:app --host 0.0.0.0 --port $PORT --app-dir src`. The repository `requirements.txt` is intentionally UI-only for Streamlit Community Cloud, keeping Torch/FAISS out of the frontend environment.
- A Render persistent disk mounted at `/var/data` for the FAISS artifacts and SQLite database, or an object store / managed database if scaling later.

This split avoids building a separate React/Next frontend while keeping the retrieval and generation service isolated behind an API.

## Before deployment

1. Confirm that every PDF is public, unclassified/releasable and licensed for the way it will be stored and redistributed. The original doctrine PDFs were not supplied in this upload. In particular, the UK Wargaming Handbook PDF carries a restrictive conditions-of-release notice; see `docs/corpus-sources.md` and obtain permission before using it in a non-MOD retrieval system.
2. Build the index locally using `python scripts/ingest.py` and inspect the manifest, source files, chunk count and sample pages.
3. Place the approved `chunks.jsonl`, `vectors.npy`, `doctrine.faiss` and `manifest.json` on persistent storage. The repository `.gitignore` intentionally excludes these artifacts.
4. Set `ESCAI_DATA_DIR=/var/data`, `ESCAI_INDEX_DIR=/var/data/indexes` and `ESCAI_DB_PATH=/var/data/escai.sqlite3` in the API service environment. Keep `ESCAI_TEMPLATES_DIR=data/templates` so the four checked-in templates are loaded from the application image.
5. Set `GROQ_API_KEY` and `GROQ_MODEL=openai/gpt-oss-120b` as Render environment variables. Set a strong random `ESCAI_API_TOKEN` too.
6. Set the Streamlit Community Cloud secrets:

```toml
ESCAI_API_URL = "https://YOUR-API-SERVICE.onrender.com"
ESCAI_API_TOKEN = "the-same-long-random-token-as-the-api-service"
```

7. Verify `/health`, then test a request against each report type and one no-evidence query. Inspect logs, retrieval source pages, latency and feedback persistence.

## Render-specific storage behaviour

Render services use an ephemeral filesystem by default. Files that the service writes can be lost when it redeploys. Attach a persistent disk or move data to a managed store. A persistent disk also has deployment/availability trade-offs, so a single-instance demo is a better fit than a horizontally scaled API while using SQLite.

The application does not automatically upload the corpus/index to Render. That is deliberate: source documents and generated indices are not silently copied into a public container image. Plan a secure, reproducible index restoration process before enabling auto-deploys.

## Limits and security

- Set `ESCAI_API_TOKEN` for the UI-to-API hop. This is not end-user authentication: anyone with access to a public Streamlit UI can submit generation requests using the server-side token.
- The SQLite history endpoint is shared and returns prior scenarios and outputs. Do not expose the UI publicly until you add visitor authentication, per-user authorization/isolation, data-retention controls, and deletion support.
- Add request rate limiting and quotas at a gateway or reverse proxy before sharing the app publicly. This scaffold validates input length and the service API key but does not implement rate limiting.
- Do not accept classified, sensitive, controlled or personal documents.
- Keep the UI and API in one region where possible to reduce round trips.
- The FastAPI process currently loads the embedding and reranker models into memory. Measure cold-start and memory use on the chosen instance before selecting a hosting plan.
- If history becomes multi-user or the service needs multiple instances, replace SQLite with Postgres and add user identity/authorization.
- Community Cloud reads secrets configured in its app settings; `ui.py` supports both environment variables and Streamlit secrets.

## Official platform references

- Render FastAPI deployment: https://render.com/docs/deploy-fastapi
- Render web services and health checks: https://render.com/docs/web-services
- Render filesystem persistence: https://render.com/docs/disks
- Streamlit Community Cloud deployment: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
