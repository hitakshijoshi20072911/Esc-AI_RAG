# ESCAI architecture

## Scope

ESCAI is an evidence-grounded drafting assistant for **fictional, unclassified exercise reports**. It is not a command system, an operational planning tool, or an autonomous release authority. A person must review every generated draft.

## Request path

1. Streamlit collects report type and scenario facts.
2. FastAPI validates the request and applies optional API-key authentication.
3. The retrieval service expands the query for INTREP, then runs BM25 and dense FAISS retrieval.
4. Reciprocal Rank Fusion combines ranks. A BGE cross-encoder reranks the candidate pool.
5. Candidates are deduplicated by source PDF page and diversified with MMR using normalized relevance and normalized embedding cosine similarity.
6. The report type selects primary, related, or weak-primary doctrine categories.
7. The generator receives the scenario, a type-specific template, and at most the selected evidence bundle. Evidence is labelled `[DOC-1]`, `[DOC-2]`, etc. The response maps each marker to a stable chunk ID, file and PDF page.
8. Deterministic validation checks report structure, citation ID range, unsupported grid references, and a limited casualty contradiction pattern. It does **not** prove claim-level entailment.
9. SQLite stores the run, source metadata, metrics and feedback. The UI shows the output and passages.

## Key design decisions

| Decision | Reason | Trade-off |
|---|---|---|
| FastAPI + Streamlit | Reuses the notebook's backend/UI concept without a second frontend framework | Less bespoke UI than Next.js |
| Direct FAISS + BM25 APIs | Avoids framework coupling and exposes retrieval behaviour clearly | More retrieval plumbing is owned by this repository |
| MiniLM embeddings | Lightweight local embeddings for a 1.7k-chunk-scale corpus | Less expressive than larger embedding models; must be evaluated |
| BGE cross-encoder | Improves pairwise query-passage relevance after candidate generation | Model download, RAM and CPU latency |
| SQLite + WAL | Low-friction local persistence | Single-instance storage; use Postgres for multi-instance deployment |
| Human-readable chunk manifest + FAISS + vectors | Keeps provenance inspectable and enables deterministic MMR | Three artifacts must be rebuilt together |
| Human review + explicit `Not Provided` | Avoids turning missing scenario facts into generated facts | Drafts may look less complete, but are more honest |

## Index artifacts

`data/indexes/chunks.jsonl` is the canonical text/provenance manifest. `vectors.npy` contains normalized embedding vectors aligned by row. `doctrine.faiss` is a FAISS inner-product index built from those same vectors. `manifest.json` records the model, chunker parameters, source hashes and SHA-256 checksums of all three aligned artifacts. The API verifies those checksums, model name, chunk count, vector dimension, unique chunk IDs and one FAISS/vector row before loading the index. Chunk IDs include a content hash so a chunker change cannot silently reuse an old ID. Rebuild all artifacts together whenever source PDFs, chunking, or embedding model changes.

The BM25 index is constructed in memory at startup from `chunks.jsonl`; this avoids loading an unsafe Python pickle and avoids stale pickled class state.

## Failure behaviour

- Missing PDFs or index artifacts: ingestion exits with an explicit error; API health is `not_ready`.
- Missing Groq key: retrieval and history remain available; generation returns HTTP 503 with a configuration message.
- Provider/network failure: API returns a sanitized provider error; details remain in server logs.
- No relevant doctrine: the current prototype may return the best available category matches. A calibrated abstention threshold is a release blocker before describing evidence selection as reliable.
- Citations: a valid marker only means it maps to a retrieved chunk. Claim-level support needs a separate entailment evaluation and human review.

## Future production hardening

- Calibrate an abstention threshold on manually judged query/chunk relevance labels.
- Add claim extraction and citation-to-claim entailment checks.
- Add request rate limiting and user identity before public exposure.
- Add background ingestion jobs if corpus updates become frequent.
- Move SQLite to Postgres before horizontal scaling; move model work to a worker pool if concurrent generation grows.
- Add OpenTelemetry or Phoenix/LangSmith traces after the baseline metrics and evaluation set are stable.

## System diagram

```mermaid
flowchart LR
    U[Streamlit UI] -->|validated request| A[FastAPI]
    A --> P[Pipeline]
    P --> R[Hybrid retriever]
    R --> B[BM25]
    R --> D[MiniLM + FAISS]
    B --> F[RRF fusion]
    D --> F
    F --> X[BGE reranker]
    X --> M[Page dedup + MMR]
    M --> E[Evidence bundle]
    E --> G[Groq LLM]
    G --> V[Deterministic validator]
    V --> S[(SQLite runs + feedback)]
    V --> O[Draft + sources + checks]
    O --> U
```
