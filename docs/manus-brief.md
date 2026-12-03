# Manus implementation brief — ESCAI

You are continuing an existing Python project named ESCAI. Do not rewrite it from scratch. First inspect the repository, README, architecture and tests. Treat the code here as the current intended architecture, and treat the original Colab notebook as legacy research source material.

## Objective

Finish a simple but credible local web application for fictional, unclassified exercise-report drafting. Use FastAPI for the API, Streamlit for the UI, PyMuPDF for PDF ingestion, SentenceTransformers MiniLM embeddings, FAISS dense retrieval, BM25 sparse retrieval, RRF, BGE cross-encoder reranking, page deduplication, MMR, Groq generation, deterministic structural checks, and SQLite run/feedback history.

## Non-negotiable constraints

1. Never commit private API keys, doctrine PDFs, generated user reports, databases, or private experiment assets.
2. Use only public, unclassified and redistributable documents for the demo corpus. Do not ingest classified, controlled, personal or sensitive information.
3. The tool is a drafting assistant for fictional exercise scenarios. No real-world operational planning, targeting, strike advice, autonomous release or command decisions.
4. Missing facts must become `Not Provided` or `Unknown`. Do not invent grid references, unit designations, timestamps, casualties, medical details or logistics quantities.
5. Citation ID validity is not citation entailment. Never show a green “verified” state based only on `[DOC-N]` mapping.
6. Keep the research paper's four-model/three-method benchmark separate from the Groq-based application. Never invent benchmark scores.
7. Preserve stable chunk IDs and PDF page provenance in every retrieval result.
8. Make the smallest changes that complete the project. Do not add Next.js, Redis, Kubernetes, agents or a vector DB service unless a measured need justifies them.

## Implementation order

1. Run and fix the tests. Add coverage for settings aliases, page labels, page deduplication, MMR, invalid citations and API request validation.
2. Inspect the supplied original notebook (provided separately by the user) and reconcile its final intended retrieval/generation behaviours with `src/escai/`. Do not merge duplicate notebook definitions blindly; the final runtime version depends on notebook execution order.
3. Ask the project owner to place approved PDFs under `data/doctrine_pdfs/`; run ingestion and inspect the `manifest.json` and chunk samples.
4. Generate and inspect one fictional case for each of INTREP, SITREP, CASREP and MEDIA. Confirm source links and `Not Provided` handling.
5. Create manual relevance labels before changing retrieval thresholds. Use qrels and evaluation scripts.
6. Implement evidence abstention only after calibrating a threshold on held-out relevance labels. Include a no-evidence test.
7. Improve claim-level source verification and keep it visibly separate from deterministic format checks.
8. Run the app locally and verify API health, UI flow, persistence, feedback and downloads.
9. Prepare deployment only after data rights, index persistence, DB persistence, visitor authentication, per-user history isolation, API authentication, rate limiting and data-retention controls are resolved.

## Acceptance criteria

- `pytest` passes.
- The app runs locally with documented commands on Python 3.11.
- The UI displays retrieved passage text, source filename, PDF page and chunk ID.
- The API has correct readiness health status and never returns secrets/provider tracebacks.
- History and feedback survive process restart locally.
- Evaluation scripts refuse to run when the user has not created real gold labels/annotations.
- README states the current limitations and does not use unsubstantiated “production-ready” claims.

## Deliverables

- Updated source files and tests.
- An architecture diagram and short decision log for any changes.
- One actual ingestion manifest generated from owner-approved corpus.
- A small manually reviewed retrieval qrels dataset.
- A demo recording or screenshots only after the application has genuinely run.
