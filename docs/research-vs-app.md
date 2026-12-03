# Research implementation vs. application implementation

These two tracks must remain separate.

## Research track in the supplied paper

The paper reports 8 doctrine/wargaming PDFs, 1,718 chunks, 72 supervised examples, 24 held-out scenarios (6 per report type), four model families, three adaptation modes, and 288 generated outputs. Its RAG/Hybrid retrieval description uses BM25 top-8, dense top-8, RRF with `k=60`, BGE reranking, MMR `lambda=0.7`, up to three selected passages and source-page deduplication. Its QLoRA experiment is evaluated separately from live inference.

## Application track in this repository

The notebook's application path uses Groq `llama-3.3-70b-versatile` (the notebook's historic model ID; it was shut down for free/developer tiers on 16 August 2026) for generation, combined with retrieved doctrine and worked examples. This repository defaults to a currently supported configurable Groq model and defers the separate worked-example index until it can be evaluated independently. It uses a new page-aware paragraph chunker (target 420 words, max 600, 50-word overlap), so its chunk IDs/counts and rankings are not expected to match the paper's original 1,718-chunk index. The app's candidate pool, prompt, validators and serving runtime are not identical to the controlled research experiment. This repo's RAG configuration is an engineering baseline, not a recreation of the paper's entire 4-model × 3-method study.

## Do not claim

- Do not report a new 0.807 application score unless the same evaluation protocol and relevant test cases have actually been run.
- Do not call the live Groq-based application a replication of the four open-weight model comparison.
- Do not state that deterministic checks eliminate hallucinations.
- Do not call the system production-ready or operationally safe based on the notebook's older dashboard labels.

## Reproduction assets still required

- The exact eight PDFs and their version/revision metadata.
- The original 72 training examples and the split manifest.
- The exact 24 TEST24 scenario inputs and difficulty labels.
- The 288 generated output records, judge scores, deterministic flags, and retrieval/citation annotations.
- QLoRA adapter checkpoints and model/tokenizer config if the fine-tuning arms are to be rerun.
- Environment lockfile, model revisions, prompt version, seeds and original index/chunk artifacts.

The paper reports important results, but the upload in this conversation contains the paper and notebook only; it does not contain these experiment assets. The new app therefore ships without fabricated evaluation numbers.


## Current provider configuration note

The original notebook's Groq model ID `llama-3.3-70b-versatile` is retired for free/developer tiers as of 16 August 2026. This application scaffold defaults to `openai/gpt-oss-120b`, a replacement recommended in Groq's model deprecation guide. Model IDs are configurable using `GROQ_MODEL`; verify availability and account limits in the provider console before deploying.

Reference: https://console.groq.com/docs/deprecations
