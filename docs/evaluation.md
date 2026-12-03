# Evaluation plan

A strong ESCAI project should report retrieval quality, generation quality, structural reliability, latency and cost separately.

## 1. Retrieval benchmark

Create `evals/retrieval_qrels.jsonl` from `retrieval_qrels.schema.example.jsonl`. Each query needs human-reviewed relevant `chunk_id` labels drawn from the current index. Include at least 10–20 queries per report type for an initial smoke benchmark; expand to 50+ per type for a more credible comparison. Include exact-term, paraphrased, underspecified and no-evidence queries.

Run:

```bash
python scripts/evaluate_retrieval.py
```

The script reports macro Precision@K, Recall@K, MRR and nDCG@K. Compare BM25-only, dense-only, hybrid, reranker-off and MMR-off variants in subsequent controlled runs. Keep query IDs and qrels fixed across variants.

## 2. Generation evaluation

For a small curated set, have at least one human reviewer (preferably two independent reviewers for a portfolio claim) score:

- Hallucination absence
- Doctrine accuracy
- Format compliance
- Relevance
- Internal consistency

Use the paper's published formula only when deliberately matching that rubric:

`Q = 0.30H + 0.25D + 0.20F + 0.15R + 0.10C`

Place annotations in `evals/generation_annotations.jsonl` and run:

```bash
python scripts/evaluate_generation.py
```

Record annotator identity/role, rubric version, model, prompt version, date, temperature and test case ID. Do not compare scores across different judges or rubrics without stating the difference. The paper's GPT-4o-mini score is a research result, not an automatically reproduced app score.

## 3. Deterministic checks

The app checks report-type-specific header fields (Type, Classification, DTG, sender/recipient or Source, Precedence where applicable, Subject), required section headings, citation-ID range, grid references against the scenario, unresolved placeholders and a narrow casualty-statement contradiction pattern. DTG and Classification checks are format/policy checks, not evidence of factual truth.

Report each flag count and affected-run count separately. A single output may have multiple flags. Keep citation-ID validity separate from citation faithfulness. Grid extraction is only a pattern check; it does not establish that a coordinate is true.

## 4. Operational metrics

Log retrieval latency, generation latency, total latency, prompt/completion tokens, chosen retrieval stage, source count, reranker enabled state, provider errors and user feedback. Add provider cost only from actual provider usage/pricing, not guessed constants.

## 5. Release gates

Before public deployment:

- Ingestion has no unexplained parsing failures.
- All citation links resolve to a stored chunk and correct PDF page.
- No-evidence queries abstain rather than fabricate citations.
- The curated evaluation set has documented gold labels.
- Scenario facts (names, timestamps, coordinates, quantities and casualty details) are checked against the input.
- Human reviewers approve every output class in the demo dataset.
- Secrets and unlicensed documents are absent from Git history.
