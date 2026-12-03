# ESCAI — Exercise Scenario Control AI

**Evidence-grounded drafting assistant for fictional, unclassified exercise reports.**

ESCAI turns a scenario description into a structured draft for one of four report types: INTREP, SITREP, CASREP or MEDIA. It retrieves documentary passages from a local PDF corpus, shows those passages with source/page provenance, drafts with an LLM, performs deterministic checks, and records runs and reviewer feedback.

> **Important scope:** ESCAI is a research/portfolio prototype for fictional training scenarios only. It is not a military command, operational planning, targeting, medical, intelligence or public-release authority. It must not be used with classified, controlled, sensitive or personal information. Every output requires human review.

## What is already implemented here

- PDF ingestion with paragraph/heading-aware chunking and stable chunk IDs.
- Per-chunk provenance: source file, source hash, physical PDF page, printed page label where available, document category and section metadata.
- Dense retrieval with normalized MiniLM embeddings and FAISS inner-product search.
- Sparse retrieval with BM25; RRF rank fusion (`k=60`).
- Optional BGE cross-encoder reranking, source-page deduplication and MMR diversification (`lambda=0.7`).
- Report-type-aware primary/related/fallback retrieval.
- Groq chat-completion generation using report templates and `[DOC-N]` references mapped to real retrieved chunks.
- Deterministic structure/citation-ID/grid-pattern/limited consistency checks.
- FastAPI endpoints and a minimal Streamlit interface.
- SQLite run history and human feedback.
- Retrieval and generation evaluation scripts, with no fabricated benchmark metrics.

## Repository layout

```text
ESCAI/
├── src/escai/
│   ├── api.py             # FastAPI service
│   ├── ui.py              # Streamlit UI
│   ├── settings.py        # Environment configuration
│   ├── schemas.py         # Validated request/response inputs
│   ├── ingestion.py       # PDF extraction and chunking
│   ├── retrieval.py       # BM25 + FAISS + RRF + rerank + MMR
│   ├── generation.py      # Groq prompt and generation
│   ├── validation.py      # Deterministic checks
│   ├── pipeline.py        # End-to-end orchestration
│   ├── storage.py         # SQLite history and feedback
│   └── evaluation.py      # Retrieval metrics and paper composite
├── scripts/
│   ├── ingest.py
│   ├── evaluate_retrieval.py
│   └── evaluate_generation.py
├── data/
│   ├── doctrine_pdfs/     # Put approved PDFs here; ignored by Git
│   ├── examples/          # Optional source examples; ignored by Git
│   ├── templates/         # Four report templates
│   └── indexes/           # Generated index artifacts; ignored by Git
├── evals/                 # Gold labels, annotations, generated reports
├── tests/
├── docs/
└── pyproject.toml
```

## Requirements

- Python 3.11 (recommended; supported range in `pyproject.toml` is 3.11–3.12).
- A Groq API key for generation.
The default Groq model is `openai/gpt-oss-120b`; the notebook's historic `llama-3.3-70b-versatile` ID was shut down for free/developer tiers on 16 August 2026. See [`docs/research-vs-app.md`](docs/research-vs-app.md).
- Enough disk space for the embedding and reranker model caches. First model load downloads model files.
- Public, unclassified, redistributable doctrine PDFs supplied by the project owner. They are not included in this repository.

The default device is CPU to keep the local setup predictable. The local install command installs the API, RAG and UI extras together; the Streamlit deployment `requirements.txt` is UI-only to avoid installing Torch/FAISS in the frontend service. You can set `ESCAI_DEVICE=cuda` after verifying that your PyTorch installation supports your GPU and memory budget.

## Run locally — Windows PowerShell

From the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[api,rag,ui,dev]"
Copy-Item .env.example .env
```

Edit `.env` and add your key:

```dotenv
GROQ_API_KEY=your_real_key_here
GROQ_MODEL=openai/gpt-oss-120b
ESCAI_DEVICE=cpu
ESCAI_RERANKER_ENABLED=true
ESCAI_API_URL=http://127.0.0.1:8000
```

Do not paste a real key into a source file, notebook, issue or Git commit.

Place only approved, public/releasable PDFs in:

```text
data/doctrine_pdfs/
```

Build the searchable index:

```powershell
python scripts/ingest.py
```

This creates:

- `data/indexes/chunks.jsonl` — readable chunk text and provenance.
- `data/indexes/vectors.npy` — normalized embedding vectors aligned to the JSONL rows.
- `data/indexes/doctrine.faiss` — FAISS index over those vectors.
- `data/indexes/manifest.json` — corpus hashes, source statistics, chunking/embedding details and checksums for the aligned artifacts.

Open two PowerShell terminals from the repo root.

**Terminal 1 — API**

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn escai.api:app --reload --app-dir src --host 127.0.0.1 --port 8000
```

Check `http://127.0.0.1:8000/health` and `http://127.0.0.1:8000/docs`.

**Terminal 2 — UI**

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run src/escai/ui.py
```

Open the local Streamlit URL shown in the terminal (usually `http://localhost:8501`).

## Run locally — macOS / Linux

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[api,rag,ui,dev]'
cp .env.example .env
# Edit .env and add GROQ_API_KEY, then add approved PDFs to data/doctrine_pdfs/
python scripts/ingest.py
```

Start services in separate terminals:

```bash
uvicorn escai.api:app --reload --app-dir src --host 127.0.0.1 --port 8000
streamlit run src/escai/ui.py
```

## Evaluate it — do not invent metrics

### Retrieval

Create `evals/retrieval_qrels.jsonl` using `evals/retrieval_qrels.schema.example.jsonl` as the schema. Replace the example chunk ID with IDs from your own `chunks.jsonl`, and have a reviewer judge relevance.

```bash
python scripts/evaluate_retrieval.py
```

The script reports macro Precision@K, Recall@K, MRR and nDCG@K. For an honest comparison, use the same queries and labels for BM25-only, dense-only, hybrid, reranker-off and MMR-off configurations.

### Generation

Create `evals/generation_annotations.jsonl` using `evals/generation_annotations.schema.example.jsonl`. Score actual outputs on the five criteria described in `docs/evaluation.md`.

```bash
python scripts/evaluate_generation.py
```

The paper's weighted composite is implemented as a calculation helper. The script does not call a judge model and does not claim to reproduce the paper's GPT-4o-mini evaluation.

### Tests and CI

```bash
python -m compileall -q src scripts tests
pytest
```

GitHub Actions runs the compile check and unit suite on pushes and pull requests to `main`. The CI job installs only the lightweight test dependencies; it does not download the transformer models or require a Groq key.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Service info |
| GET | `/health` | Readiness, model and index status |
| POST | `/v1/retrieve` | Inspect retrieved evidence before generation |
| POST | `/v1/generate` | Generate a structured draft |
| POST | `/v1/feedback` | Save human rating/comment against a run |
| GET | `/v1/history?limit=10` | Recent stored runs |

Set `ESCAI_API_TOKEN` in `.env` before exposing the API beyond localhost. The UI reads the same value and sends `X-API-Key`. This is service-to-service authentication only; it does not protect a publicly accessible UI or isolate users.

## Architecture and design rationale

Read [`docs/architecture.md`](docs/architecture.md) for the request path, trade-offs and failure behaviour, and [`docs/decision-log.md`](docs/decision-log.md) for the engineering rationale behind the main changes. The expected eight publications named in the paper and document-rights checklist are in [`docs/corpus-sources.md`](docs/corpus-sources.md). Read [`docs/research-vs-app.md`](docs/research-vs-app.md) before reporting the paper's experimental results on a resume or project page. Deployment steps for a later public demo are in [`docs/deployment.md`](docs/deployment.md). The detailed [Manus handoff brief](docs/manus-brief.md) gives implementation order and acceptance criteria.

## Known limitations / next engineering tasks

1. **Corpus and qrels are not bundled.** The notebook and paper were supplied, but the eight PDFs, example library, TEST24 cases, QLoRA adapters and original scored outputs were not. Add only documents whose release and redistribution rights are clear.
2. **Retrieval abstention needs calibration.** Do not treat the top result as relevant just because it is the best in a weak candidate pool. Create human relevance labels and calibrate an evidence threshold before a public demo.
3. **Citation-ID validation is not entailment.** The app verifies that `[DOC-N]` points to a retrieved chunk. It does not prove that the passage supports the nearby claim.
4. **Validator coverage is intentionally limited.** Pattern checks cannot guarantee fact preservation or domain correctness. A reviewer must check every draft.
5. **The app generation model differs from the paper experiment.** The notebook's app calls Groq Llama 3.3; the paper compared four open-weight models under RAG/FT/Hybrid conditions. These results are not interchangeable.
6. **This is a single-operator prototype, not a multi-user public service.** The global API token authenticates the UI-to-API hop but does not authenticate visitors. All visitors to a public UI could otherwise generate paid requests and see shared history. Add user authentication, per-user run/feedback isolation, rate limits/quotas and data-retention controls before opening the UI to the public.
7. **No public production deployment is configured yet.** First validate the local pipeline, document rights, persistent index storage, database persistence, authentication and rate limiting. A live site cannot be responsibly claimed ready without the corpus and provider key.

## GitHub

After reviewing the repository and ensuring `.env`, PDFs, index files and SQLite databases are not staged:

```bash
git init
git add .
git status
git commit -m "Build ESCAI evidence-grounded RAG application"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

The supplied message did not contain a GitHub repository URL, so no remote has been configured and nothing has been pushed.
