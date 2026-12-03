# Legacy notebook map and migration notes

The supplied Colab script is 7,912 lines. It is an evolving notebook, not a linear Python module: it contains setup/debug cells, successive versions of functions, tests, app launch code and research utilities. The latest executed definition wins when a function name is redefined.

## Functional map

| Original notebook lines | Section / functions | Role | Migration decision |
|---:|---|---|---|
| 1–1,454 | Colab setup, Drive mount, data folders, templates, 8-PDF checks, package installs, Groq key tests | Environment bootstrap and assets | Replace Drive paths and notebook installs with `.env`, `pyproject.toml`, local directories and CLI ingestion |
| 1,455–2,348 | `clean_text`, front-matter detection, publisher/type mapping, page-ref extraction, `extract_section_info`, `section_aware_chunk`, `sentence_aware_chunk`, `add_smart_overlap`, `process_pdf_smart_v7` | PDF text processing and chunk metadata | Port the useful metadata/provenance logic; correct newline loss and page numbering; preserve content hash and physical PDF page separately |
| 2,349–3,491 | BM25, FAISS, `reciprocal_rank_fusion`, two `hybrid_retrieve` definitions, BGE upgrade, `deduplicate_by_source_page`, `mmr_rerank`, `hybrid_retrieve_v2` | Hybrid doctrine retrieval | Consolidate into one retriever; retain BM25 + dense + RRF + BGE + page dedup + MMR |
| 3,492–4,009 | `parse_inject_metadata`, examples FAISS and `retrieve_examples` | Few-shot style examples | Defer from first MVP; re-add as a separate example corpus, never as doctrinal evidence |
| 4,010–4,282 | Type mappings, query keyword extraction, `hybrid_retrieve_filter_multi`, first `smart_retrieve` | Type-aware retrieval and query expansion | Preserve type maps and fallback; calibrate thresholds against qrels rather than carrying over arbitrary values |
| 4,283–5,150 | `validate_inject_output`, repeated `generate_inject_v3`, `build_inject_prompt_v3_5`, prompt rules | Validation, prompt and LLM generation | Preserve four templates and prompt separation; replace inferred facts with `Not Provided`; distinguish citation-ID validity from entailment |
| 5,151–5,730 | multi-type tests and quality comparisons | Notebook smoke tests and output inspection | Replace with repeatable test fixtures and versioned evaluation datasets |
| 5,731–5,833 | FastAPI `root`, `health`, `generate`, `start_api` | Colab-thread API | Port to a normal Uvicorn process, validated Pydantic models and readiness state |
| 5,834–6,392 | Feedback, history, analytics, hallucination helper, PDF/DOCX/JSON export | Application persistence and exports | Port run/feedback storage to SQLite; export JSON/text in the base scaffold; add richer exports after validation |
| 6,393–6,975 | Second feedback/history/export implementation | Repeated UI/backend iteration | Consolidate; do not retain duplicate implementations |
| 6,976–7,115 | Streamlit + ngrok tunnel | Colab UI deployment | Replace ngrok with local Streamlit and an independently hosted FastAPI service |
| 7,116–7,912 | Batch data generation for fine-tuning / QLoRA preparation | Research adaptation track | Keep outside runtime app; require original training split, model revisions, adapters and test artefacts to reproduce results |

## Duplicate definitions that make notebook execution order matter

- `hybrid_retrieve` is defined at lines 2,471 and 2,894. The later definition is the upgraded BGE version. A later assignment at approximately line 3,485 saves the current definition as `hybrid_retrieve_v1` and replaces the global name with `hybrid_retrieve_v2`.
- `smart_retrieve` is defined at lines 4,235 and 4,948. The later version adds INTREP query expansion and type-specific thresholds (0.01 for INTREP, 0.05 for the other types).
- `generate_inject_v3` is defined at lines 4,398 and 5,017. The later version uses `build_inject_prompt_v3_5`.
- The notebook also upgrades the reranker from `cross-encoder/ms-marco-MiniLM-L-6-v2` to `BAAI/bge-reranker-base`.

Do not copy the first occurrence of a function into the new app and assume it is the final behaviour. Review the final global binding and active model objects.

## Important defects / risks found in the legacy code

1. `clean_text()` collapses all whitespace with `re.sub(r'\\s+', ' ', text)` before trying to remove page-number lines using newline anchors. Newlines are already gone, which undermines the following section-aware chunking assumptions.
2. `actual_page_counter` starts at zero after the detected content start and increments only over later pages. It is not the physical PDF page number. The notebook also stores `absolute_page`; the new index instead explicitly stores physical 1-based PDF page and a separate printed page label.
3. The content-start detector can skip pages heuristically and has a half-document fallback when numbered content is not found. That may remove real content in a publication with different layout. The new ingester skips only clear TOC/front-matter patterns and records skipped pages.
4. The original MMR combines raw BGE reranker logits and Jaccard similarity. These values are not calibrated to the same numerical scale. The new implementation uses per-query normalized relevance and cosine similarity over normalized embedding vectors.
5. `smart_retrieve` uses type-specific raw score thresholds (0.01 and 0.05). They must be revalidated if the reranker, chunking, corpus or prompt changes; raw reranker scores are not universal probabilities.
6. The validator detects sections with substring matching; the grid-reference check reports `pass: True` without comparing against scenario facts; citation count does not verify citation support; a unit heuristic only identifies a narrow pattern.
7. The prompt's later v3.7 changes allow realistic logistics estimates marked `[INFERRED]`. This can still introduce unprovided facts. The new default uses `Not Provided`/`Unknown` and requires explicit governance before introducing estimation.
8. The original health check checks names through `dir()` inside the function, which inspects local scope rather than reliably verifying global pipeline state.
9. History and feedback are file-based with timestamp-based names, which can collide for rapid repeated requests. The new store uses UUIDs and SQLite transactions.
10. The original UI contains hardcoded positive quality/prod-readiness indicators and corpus counts that should never be displayed as measured runtime results. Remove them until sourced from actual evaluations.
11. The app starts the API inside a Colab thread and exposes it with ngrok. That is useful for a notebook demo, not a clean deployment/runtime process.
12. The notebook's Groq default `llama-3.3-70b-versatile` was shut down for free/developer tiers on 16 August 2026. The new scaffold defaults to the replacement `openai/gpt-oss-120b` and keeps the model ID configurable.

## Functionality intentionally deferred from this MVP

- The 28-file few-shot examples index: keep it separate from doctrine retrieval and add after the baseline RAG app has been evaluated. Examples teach report style, not facts.
- QLoRA training and hybrid research comparison: keep in a separate research directory or experiment notebook. Do not bundle training dependencies into the API runtime.
- DOCX/PDF export and the notebook's analytics dashboard: add only after the generation schema and validation reports are stable.
- Agent frameworks: no LangGraph is needed for a deterministic retrieve → generate → validate workflow. Add a graph only if there are multiple conditional branches, retries or human approval states that cannot be represented cleanly in the existing pipeline.
