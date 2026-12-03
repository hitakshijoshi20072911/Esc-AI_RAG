<div align="center">

# ESCAI

**Exercise Scenario Control AI**

*An evidence-grounded drafting assistant for fictional, unclassified training-exercise reports.*

<p>
  <img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white">
  <img alt="Sentence Transformers" src="https://img.shields.io/badge/Embeddings-Sentence%20Transformers-FFB000?logo=huggingface&logoColor=black">
  <img alt="FAISS" src="https://img.shields.io/badge/Vector%20Search-FAISS-00599C">
  <img alt="BM25" src="https://img.shields.io/badge/Sparse%20Search-BM25-4B5563">
  <img alt="PyMuPDF" src="https://img.shields.io/badge/PDF-PyMuPDF-7C3AED">
  <img alt="Groq" src="https://img.shields.io/badge/LLM-Groq-F55036?logo=groq&logoColor=white">
  <img alt="SQLite" src="https://img.shields.io/badge/Storage-SQLite-003B57?logo=sqlite&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/DevOps-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Pytest" src="https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white">
</p>

*Research-backed prototype · Hybrid RAG · Structured generation · Human-in-the-loop*

</div>

---

## Start here

ESCAI helps exercise authors turn a fictional training scenario into a structured draft report. It retrieves relevant passages from approved doctrine PDFs, gives the selected evidence to a language model, drafts in one of four report formats, and runs deterministic checks before showing the draft and its sources.

It is designed to reduce repetitive document preparation and make the basis of a draft easier to inspect. It does not make decisions, verify real-world intelligence, issue orders, or replace an exercise controller or subject-matter reviewer.

> [!IMPORTANT]
> **Use only fictional, unclassified training material and documents you are authorised to process.** Do not upload classified, controlled, export-restricted, sensitive, personal, medical, or operational information. ESCAI is not an operational military system, intelligence product, targeting tool, medical decision-support tool, public-release authority, or autonomous command system. Every output is an editable draft and requires human review.

### Two ways to read this README

- **New to RAG or military exercise reporting?** Start with [The problem ESCAI addresses](#the-problem-escai-addresses), [How ESCAI works](#how-escai-works), and [Glossary for newcomers](#glossary-for-newcomers).
- **Building or evaluating the system?** Go to [Architecture](#system-architecture), [Run locally](#run-locally), [Evaluation](#evaluation), and [Deployment](#deployment).

### Quick links

| Resource | Description |
|---|---|
| Architecture notes | Component responsibilities, data flow, design trade-offs and failure behaviour |
| Research vs. application | Which features and results belong to the paper versus the current app |
| Evaluation guide | How to create gold labels and run this repository's evaluation scripts |
| Doctrine source register | Publication links, editions, access conditions and document-rights notes |
| Engineering decisions | Why the implementation is structured as it is |
| Legacy notebook map | How the original Colab notebook maps to application modules |
| Manus implementation brief | Handoff instructions and acceptance criteria for continuing development |
| Deployment guide | Render + Streamlit Community Cloud deployment notes |

---

## The problem ESCAI addresses

A training exercise is often coordinated through a series of short, structured messages called injects. An exercise control team may need to create situation updates, intelligence summaries, casualty reports, or public-affairs responses as a scenario unfolds. These documents must be readable, follow a prescribed format, and remain consistent with the facts supplied in the exercise scenario.

The difficulty is not just writing fluent prose. A polished report can still be unsuitable when it:

- adds a unit, date, location, quantity, or casualty figure that was never supplied;
- presents an uncertain or disputed statement as confirmed;
- uses a report structure that does not match the selected report type;
- includes a source marker that does not point to a real retrieved passage;
- cites a real passage that does not actually support the claim being made.

ESCAI approaches this as a document-grounding and consistency problem, not simply a text-generation problem. The paper's central finding is that semantic quality and rule-level reliability are different dimensions and should be measured separately.

### The four report types

| Type | Plain-language purpose | Examples of fields the template expects |
|---|---|---|
| INTREP | Intelligence report / assessment | Source and situation, source reliability, confidence, assessment and information gaps |
| SITREP | Situation report / status update | Enemy and friendly situation, personnel, logistics, communications and next-period status |
| CASREP | Casualty report / incident record | Incident details, casualty summary, equipment impact and notification fields |
| MEDIA | Media query / public-affairs response | Query and deadline, allegations or claims, evidence status, impact and proposed response |

The application includes one editable text template for each type in `data/templates/`. The templates are format aids; they are not evidence and must not be treated as authoritative doctrine.

---

## How ESCAI works

In everyday terms, ESCAI follows this sequence:

1. **Describe a fictional scenario.** The user selects INTREP, SITREP, CASREP or MEDIA and enters only the facts that should appear in the draft.
2. **Find useful reference passages.** The retriever searches doctrine text using both exact-word matching and semantic similarity.
3. **Rank and diversify evidence.** It combines the two result lists, reranks the candidates and avoids selecting several near-duplicate passages from the same PDF page.
4. **Draft with the selected evidence.** The model receives the scenario, the report template and the retrieved passages. The passages are assigned identifiers such as `[DOC-1]` so the application can map them back to a source file, page and chunk.
5. **Run checks.** Deterministic validators inspect report structure, citation identifiers and selected scenario-consistency patterns.
6. **Review and record.** The UI displays the draft, evidence and validation findings. A local SQLite database stores generation history and reviewer feedback.

> [!NOTE]
> A valid `[DOC-N]` marker only proves that the identifier refers to one of the passages retrieved for that request. It does not prove that the cited passage supports the nearby claim. Claim-level citation verification is a planned improvement, not a capability that should be assumed today.

---

## Research paper: what was evaluated

The supplied manuscript is titled **"ESCAI: A Three-Way Comparison of RAG, Fine-Tuning, and Hybrid Adaptation for Doctrine-Grounded Military Exercise Inject Generation."** It compares retrieval-augmented generation, supervised QLoRA fine-tuning without live retrieval, and hybrid inference that combines a fine-tuned adapter with retrieved doctrine.

The figures below are results reported by that paper, not measurements produced by the current Groq-based application in this repository.

### Research dataset at a glance

| Resource | Paper-reported quantity | Details |
|---|---|---|
| Doctrine / wargaming publications | 8 | Publications from Indian, U.S., U.K. and joint-doctrine sources |
| Indexed doctrine chunks | 1,718 | Original paper corpus; not the chunk count produced by this repository's new ingester |
| Supervised examples | 72 | 21 INTREP, 20 SITREP, 16 CASREP and 15 MEDIA |
| Held-out scenarios | 24 | Six per report type: two easy, two medium and two hard |
| Model families | 4 | Phi-4-mini, Gemma-3, Qwen3 and Llama 3.1 |
| Adaptation conditions | 3 | RAG, fine-tuning (FT), and Hybrid |
| Generated outputs | 288 | 4 models × 3 methods × 24 held-out scenarios |

All 12 model/method conditions received the same 24 held-out scenarios. The paper describes checking the training and test scenario strings for normalized-text overlap. The design is matched by scenario, which supports paired comparisons across methods.

### The eight publications listed in the paper

The chunk counts below are the paper's original index counts. They are not guaranteed to be reproduced by a new ingestion run: PDF editions, extraction quality, chunking boundaries and text-cleaning rules can all change the index.

| Publication as named in the paper | Chunks | Intended corpus category | Source / rights notes |
|---|---|---|---|
| Joint Doctrine, Indian Armed Forces | 62 | `joint_operations` | Official Indian Ministry of Defence announcement and a historical direct IDS PDF URL are listed in the source register; verify the direct URL and reuse restrictions before use. |
| U.S. FM 2-0, Intelligence | 433 | `intelligence` | A 2023 PDF copy and the current Army Publishing Directorate record are linked in the source register; confirm the exact edition used in the paper. |
| U.S. FM 3-0, Operations | 446 | `operations` | The paper does not specify the edition. The source register links the October 2022 PDF copy and the current official catalogue entry. |
| U.K. Wargaming Handbook | 91 | `wargaming` | The official 2017 PDF has restrictive conditions of release. Do not put it in an external RAG index without written permission. |
| ATP 4-02.2, MEDEVAC | 156 | `casualty_medical` | Official July 2019 Army PDF; marked approved for public release, distribution unlimited. |
| U.S. ATP 4-02, Casualty | 178 | `casualty_medical` | The paper's number/title is ambiguous. The Army catalogue distinguishes ATP 4-02.5, Casualty Care, from ATP 4-02.2, Medical Evacuation. Confirm the original file before substituting. |
| JP 2-0, Joint Intelligence | 125 | `intelligence` | Official Joint Chiefs page is linked; the full JP collection may require CAC/JEL+ access. |
| U.S. FM 3-61, Public Affairs | 227 | `public_affairs` | The paper does not specify an edition. The source register links the 2014 version and the current 2022 publication with Change 1. |
| **Total** | **1,718** | | |

> [!CAUTION]
> The source list above documents what the paper reports; it is not a blanket statement that all eight documents can be downloaded, redistributed, uploaded to GitHub, or stored in a third-party vector database. See [Doctrine PDF links and rights](#doctrine-pdf-links-and-rights) before adding files to `data/doctrine_pdfs/`.

### Models used in the paper

All four base checkpoints were loaded in 4-bit NF4 quantization with FP16 computation.

| Model family | Parameters | Hugging Face checkpoint |
|---|---|---|
| Microsoft Phi-4-mini | 3.8B | `microsoft/phi-4-mini-instruct` |
| Google Gemma-3 | 4B | `google/gemma-3-4b-it` |
| Alibaba Qwen3 | 8B | `Qwen/Qwen3-8B` |
| Meta Llama 3.1 | 8B | `meta-llama/Llama-3.1-8B-Instruct` |

### Three experimental conditions

| Condition | Model state | Live doctrine retrieval at inference? | Meaning |
|---|---|---|---|
| RAG | Unadapted base model | Yes | The base model receives retrieved passages in the prompt. |
| FT | Supervised QLoRA adapter | No | The model has learned report patterns from worked examples but does not receive live retrieved doctrine. |
| Hybrid | Supervised QLoRA adapter | Yes | The adapted model receives both the scenario and retrieved doctrine. |

The paper explicitly distinguishes this Hybrid setup from RAFT: the adapters were trained on structured report examples without live retrieved passages; retrieval was added at inference time.

### Research retrieval configuration

The paper's RAG/Hybrid retrieval stack is described as follows:

| Stage | Paper configuration | Why it is used |
|---|---|---|
| Sparse retrieval | BM25, top 8 | Recovers exact terms and domain vocabulary |
| Dense retrieval | FAISS + `all-MiniLM-L6-v2`, top 8; 384-dimensional embeddings | Recovers passages with similar meaning even when the wording differs |
| Rank fusion | Reciprocal Rank Fusion, `k = 60` | Combines sparse and dense rankings without directly mixing their raw score scales |
| Cross-encoder | `BAAI/bge-reranker-base`, maximum length 512; minimum reranking cutoff 0.05 | Scores query/passage pairs after the candidate stage |
| Filtering | Remove passages below 25 words and glossary/index noise | Reduces low-value retrieval results |
| Deduplication | At most one chunk per source-page pair | Avoids repeating evidence from the same page |
| Diversification | MMR, `lambda = 0.7`; up to 3 passages | Balances query relevance and evidence diversity |
| Prompt budget | Up to 1,800 characters per selected passage | Keeps evidence context bounded |
| Fallback | Primary → related → weak-primary evidence | Attempts a wider relevant source set when the primary category is weak |

The paper says the retrieval setting `anchor_all_types=True` was held fixed and that, for a given scenario, identical retrieved passages were supplied to all four model families. That helped separate retrieval differences from downstream model differences in the comparison.

### QLoRA training configuration

| Setting | Value reported in the paper |
|---|---|
| LoRA rank `r` | 16 |
| Scaling `alpha` | 16 |
| Dropout | 0.05 |
| Bias | None |
| Target modules | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Epochs | 2 |
| Learning rate | `2 × 10^-4` |
| Optimizer | `paged_adamw_8bit` |
| Batch size | 1 |
| Gradient accumulation | 4 steps |
| Warmup | 5 steps |
| Compute precision | FP16 |

The paper notes that the Qwen3 8B training loss fell from 3.03 to 1.09 over 36 optimizer steps. It correctly treats this as a training-optimization signal, not as a substitute for held-out output evaluation.

### Prompt and decoding controls

Each research prompt included the inject category, its report template, a fixed worked example for that category, the scenario and 20 output rules. The worked example contained two short doctrinal excerpts. Only the RAG and Hybrid arms appended live retrieved snippets marked `[DOC-1]` through `[DOC-3]`.

The prompt rules prohibited invented units, grid references, casualties, dates and ungrounded citations. Where the scenario did not supply a field, the report was expected to use `Not Provided` or `Unknown`. They also constrained headings and precedence vocabulary and prohibited an appended reference list.

The paper's common decoding settings were temperature 0.3, `top_p=0.9`, `top_k=50`, repetition penalty 1.08, maximum 500 new tokens and seed 42. Qwen3 used `enable_thinking=False`; other models used their standard chat templates.

---

## Research evaluation: metrics and reported results

The paper intentionally keeps two evaluation layers separate:

- **Semantic composite:** a model judge scores the overall usefulness and content quality of each generated report.
- **Deterministic diagnostics:** explicit rules detect selected report-format, citation and scenario-consistency errors.

A report can score well semantically and still trigger an important deterministic rule. The rule flags are therefore not mathematically added to the composite.

### Five semantic criteria

A GPT-4o-mini judge at temperature 0 returned structured JSON with five criteria, each scored from 0 to 1:

| Symbol | Criterion | What a high score means |
|---|---|---|
| `H` | Hallucination absence | The report avoids unsupported scenario-specific claims. A score of 1 means no scenario-specific hallucination. |
| `D` | Doctrine accuracy | Doctrine-related content is accurate. |
| `F` | Format compliance | The report follows the applicable template and common required fields. |
| `R` | Relevance | The report addresses the given scenario and report purpose. |
| `C` | Internal consistency | The report is internally coherent and does not contradict itself. |

The paper's weighted composite is:

```text
Q = 0.30H + 0.25D + 0.20F + 0.15R + 0.10C
```

The paper evaluates seven common header fields for format: Type, Classification, DTG, From, To, Precedence and Subject. It also describes a support guard for cases where the automated hallucination judgment conflicts with facts explicitly supplied in the scenario.

### Full 12-condition result table

The following values are transcribed from the paper's Table 4. `Q` is the weighted composite. `D`, `H`, `R`, `F` and `C` are the five criterion scores. `Flag` is the percentage of the 24 outputs in that model/method condition that triggered at least one deterministic rule.

| Model | Method | Q | D | H | R | F | C | Flagged reports |
|---|---|---|---|---|---|---|---|---|
| Phi-4-mini 3.8B | RAG | 0.701 | 0.740 | 0.490 | 0.938 | 0.857 | 0.573 | 8.3% |
| Phi-4-mini 3.8B | FT | 0.757 | 0.958 | 0.469 | 0.938 | 0.857 | 0.646 | 75.0% |
| Phi-4-mini 3.8B | Hybrid | 0.749 | 0.927 | 0.531 | 0.958 | 0.839 | 0.458 | 45.8% |
| Qwen3 8B | RAG | 0.767 | 0.823 | 0.615 | 0.990 | 0.857 | 0.573 | 4.2% |
| Qwen3 8B | FT | 0.811 | 0.979 | 0.531 | 0.969 | 0.923 | 0.771 | 20.8% |
| Qwen3 8B | Hybrid | 0.759 | 0.823 | 0.625 | 0.958 | 0.845 | 0.531 | 16.7% |
| Llama 3.1 8B | RAG | 0.765 | 0.760 | 0.635 | 0.979 | 0.857 | 0.656 | 8.3% |
| Llama 3.1 8B | FT | 0.813 | 0.990 | 0.531 | 0.990 | 0.952 | 0.677 | 50.0% |
| Llama 3.1 8B | Hybrid | 0.779 | 0.917 | 0.531 | 0.979 | 0.857 | 0.719 | 20.8% |
| Gemma-3 4B | RAG | 0.772 | 0.854 | 0.573 | 0.990 | 0.857 | 0.667 | 29.2% |
| Gemma-3 4B | FT | 0.846 | 0.969 | 0.688 | 0.979 | 0.863 | 0.781 | 12.5% |
| Gemma-3 4B | Hybrid | 0.755 | 0.885 | 0.542 | 0.969 | 0.857 | 0.542 | 25.0% |

### Aggregate comparison

Each method produced 96 reports across the four model families. The table below gives the mean composite and standard deviation reported in the paper.

| Method | Mean composite | Standard deviation | Difference from RAG |
|---|---|---|---|
| RAG | 0.751 | 0.123 | — |
| Fine-tuning (FT) | 0.807 | 0.080 | +0.056 |
| Hybrid | 0.760 | 0.104 | +0.009 |

**Key interpretation:**

- Fine-tuning had the highest mean composite and was the best-scoring method within each of the four model families.
- Gemma-3 4B + FT was the strongest individual condition at 0.846.
- Hybrid did not consistently combine the benefits of adaptation and live retrieval; it did not achieve the best composite for any of the four model checkpoints.
- Semantic ranking and deterministic rule-flag ranking were not the same. For example, Phi-4-mini FT scored 0.757 but had a 75.0% flagged-report rate.

For additional context, an unweighted average of the Table 4 criterion columns across the four model families gives:

| Method | Doctrine `D` | Hallucination absence `H` | Relevance `R` | Format `F` | Consistency `C` | Flagged reports |
|---|---|---|---|---|---|---|
| RAG | 0.794 | 0.578 | 0.974 | 0.857 | 0.617 | 12.5% |
| FT | 0.974 | 0.555 | 0.969 | 0.899 | 0.719 | 39.6% |
| Hybrid | 0.888 | 0.557 | 0.966 | 0.850 | 0.563 | 27.1% |

These criterion means are calculated directly from the four corresponding rows in the paper's Table 4; they are unweighted averages across model families, not separately reported means from a new experiment.

### Retrieval-specific evaluation

For RAG and Hybrid, the paper measured context precision and citation faithfulness separately from the semantic composite. These are task-specific metrics inspired by component-wise RAG evaluation; the paper says they are not direct RAGAS package calls.

| Model | Mode | Context precision | Chunks evaluated | Citation faithfulness | Citations evaluated |
|---|---|---|---|---|---|
| Phi-4-mini | RAG | 0.900 | 45 | 0.900 | 10 |
| Phi-4-mini | Hybrid | 0.906 | 45 | 0.824 | 34 |
| Qwen3 | RAG | 0.928 | 45 | 1.000 | 16 |
| Qwen3 | Hybrid | 0.900 | 45 | 1.000 | 33 |
| Llama 3.1 | RAG | 0.889 | 45 | 0.800 | 10 |
| Llama 3.1 | Hybrid | 0.906 | 45 | 0.643 | 28 |
| Gemma-3 | RAG | 0.933 | 45 | 0.867 | 45 |
| Gemma-3 | Hybrid | 0.933 | 45 | 0.913 | 46 |

The reported context precision range is 0.889–0.933. Citation faithfulness ranges from 0.643 (Llama 3.1 Hybrid) to 1.000 (Qwen3 RAG and Hybrid). The paper also observes that each Hybrid condition emitted more evaluated citations than its corresponding RAG condition; more citation markers did not automatically mean stronger citation support.

### Deterministic diagnostic errors

The paper says seven deterministic rules were applied; four had non-zero occurrences in the evaluated outputs. It reports:

| Non-zero diagnostic | Occurrences | Share of 288 outputs |
|---|---|---|
| Invalid / unsupported document citation | 48 | 16.7% |
| Fabricated grid coordinate | 32 | 11.1% |
| Injury–casualty contradiction | 8 | 2.8% |
| Missing classification | 3 | 1.0% |
| Total rule occurrences | 91 | — |

These 91 occurrences affected 76 of 288 reports (26.4%). A single report could trigger more than one rule, so 91 is not the number of flagged reports. Unsupported citations were the largest category. The paper treats a citation/provenance error as distinct from a fabricated scenario fact: those error types should not be collapsed into one vague "hallucination" count.

The four non-zero rules are explicitly named in the paper. It does not enumerate the names of the other three zero-occurrence rules in the main text, so this README does not invent them.

### Error rates by model/method

The Table 4 flag percentages are important to interpret alongside the semantic composite:

- Phi-4-mini: RAG 8.3%, FT 75.0%, Hybrid 45.8%.
- Qwen3: RAG 4.2%, FT 20.8%, Hybrid 16.7%.
- Llama 3.1: RAG 8.3%, FT 50.0%, Hybrid 20.8%.
- Gemma-3: RAG 29.2%, FT 12.5%, Hybrid 25.0%.

Fine-tuning had the largest flagged-report rate in three of the four model families. Gemma-3 FT is an important exception: it achieved the highest composite score and a lower flag rate than its own RAG condition.

### Sensitivity to metric weights

The paper tested four alternative weight schemes. The order of the three adaptation methods did not change under any of them.

| Alternative composite | Weight change described in paper | Maximum change in score | Aggregate method order changed? |
|---|---|---|---|
| Equal weights | 0.20 per criterion | ±0.023 | No |
| Doctrine-heavy | `D = 0.40` | ±0.030 | No |
| Hallucination-heavy | `H = 0.45` | ±0.044 | No |
| Format removed | `F = 0` | ±0.034 | No |

This is evidence that the aggregate method ordering was not changed by those four specific perturbations. It is not proof that the ordering is robust to every possible judge, rubric or metric weighting.

### Paired bootstrap comparisons

For each model, the paper compared FT with RAG and FT with Hybrid over the same 24 held-out scenarios. It used 10,000 percentile bootstrap replications with seed 42. Confidence intervals are nominal 95% intervals and were not adjusted for the eight model-specific comparisons.

| Model | Contrast | Mean difference `Δ` | 95% confidence interval | Excludes zero? |
|---|---|---|---|---|
| Gemma-3 4B | FT − RAG | +0.0741 | [+0.0205, +0.1243] | Yes |
| Gemma-3 4B | FT − Hybrid | +0.0913 | [+0.0521, +0.1308] | Yes |
| Llama 3.1 8B | FT − RAG | +0.0487 | [+0.0033, +0.0973] | Yes |
| Llama 3.1 8B | FT − Hybrid | +0.0347 | [−0.0143, +0.0811] | No |
| Phi-4-mini 3.8B | FT − RAG | +0.0557 | [+0.0229, +0.0875] | Yes |
| Phi-4-mini 3.8B | FT − Hybrid | +0.0083 | [−0.0310, +0.0409] | No |
| Qwen3 8B | FT − RAG | +0.0438 | [−0.0007, +0.0920] | No |
| Qwen3 8B | FT − Hybrid | +0.0519 | [+0.0115, +0.0929] | Yes |

Five of the eight nominal intervals exclude zero. The paper cautions that these intervals describe scenario-to-scenario uncertainty in the evaluated test set; they do not quantify variability across training seeds, generation seeds or different scenario distributions.

### Report-type variation

Pooled across model and method combinations, the paper reports these mean composites by report type:

| Report type | Pooled composite |
|---|---|
| INTREP | 0.853 |
| SITREP | 0.784 |
| MEDIA | 0.750 |
| CASREP | 0.704 |

The paper notes unequal corpus coverage: INTREP has roughly five supporting doctrinal sources, while the other categories have approximately one primary reference each. It does not claim this alone caused the category score differences; report complexity, scenario ambiguity, example frequency and evaluation sensitivity also differ.

### Human review and study limitations

The paper includes a 12-case stratified human spot-check protocol. Reviewers blind-rated doctrine accuracy, hallucination severity and relevance on a 0–4 scale. It is described as supplementary validation, not as a large independent subject-matter-expert panel.

The authors explicitly identify these limitations:

- only 24 held-out scenarios (six per report type);
- one generation seed and one training seed;
- the eight-publication corpus spans several doctrinal traditions but is weighted toward U.S. publications;
- the 72 training examples favour INTREP and SITREP;
- the semantic composite relies on one GPT-4o-mini judge and a fixed rubric;
- deterministic checks cover only a limited set of patterns;
- citation-related errors are not directly comparable between FT (no live evidence bundle) and RAG/Hybrid (live evidence bundle);
- only 3.8B–8B models with NF4/FP16 are represented.

The paper's conclusion is not that one method is universally best. It is that learned report structure, available evidence and faithful attribution are separate capabilities. It recommends human-in-the-loop drafting, explicit source inspection and preserving `Unknown` as a valid output.

---

## System architecture

The current repository implements the application path, not all 12 research conditions.

```mermaid
flowchart TD
    U[Exercise author] --> UI[Streamlit interface]
    UI --> API[FastAPI endpoints]
    API --> PIPE[Request validation and pipeline]
    PIPE --> TYPE[Report type and query preparation]
    TYPE --> RET[Hybrid doctrine retrieval]
    RET --> BM[BM25 sparse search]
    RET --> FAISS[MiniLM embeddings + FAISS]
    BM --> RRF[Reciprocal Rank Fusion]
    FAISS --> RRF
    RRF --> RERANK[BGE cross-encoder reranker]
    RERANK --> MMR[Page deduplication + MMR]
    MMR --> EVID[Passages with source/page/chunk provenance]
    TYPE --> PROMPT[Template + scenario prompt]
    EVID --> PROMPT
    PROMPT --> LLM[Groq-hosted LLM]
    LLM --> VALID[Deterministic validation]
    VALID --> DB[(SQLite run history + feedback)]
    VALID --> OUT[Draft + sources + checks]
    OUT --> UI
```

### Main components

| Component | Implementation in this repository | Responsibility |
|---|---|---|
| User interface | Streamlit | Scenario input, report type selection, output display, source inspection, checks, feedback and report downloads |
| API | FastAPI + Pydantic | Validates input, exposes retrieval/generation/history/feedback endpoints and handles provider failures |
| PDF extraction | PyMuPDF (`fitz`) | Extracts PDF text and page-level provenance |
| Chunking | Page-aware paragraph chunker | Preserves paragraph boundaries and creates traceable chunks |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2` | Converts chunks and queries into 384-dimensional semantic vectors |
| Vector index | FAISS CPU, inner-product index over normalized vectors | Performs dense similarity retrieval |
| Sparse search | `rank-bm25` | Finds literal terms and lexical matches |
| Rank fusion | Reciprocal Rank Fusion (`k=60`) | Combines sparse and dense candidate rankings |
| Reranking | `BAAI/bge-reranker-base` | Re-scores query/passage relevance |
| Diversification | Source-page deduplication + MMR (`lambda=0.7`) | Reduces repeated evidence and encourages diversity |
| Generation | Groq API, model configurable with `GROQ_MODEL` | Produces the draft from scenario, template and retrieved evidence |
| Validation | Deterministic Python checks | Flags selected structural and scenario-consistency issues |
| Persistence | SQLite | Stores local run history and user feedback |
| Evaluation | Python scripts + JSONL annotations | Calculates retrieval metrics and the paper's five-score composite from supplied annotations |
| Packaging / CI | Docker, Docker Compose, GitHub Actions, pytest | Supports repeatable local deployment and automated checks |

### Why this stack?

- **FastAPI + Streamlit:** a small, understandable backend/frontend split that reuses the notebook's architecture. A separate Next.js frontend is not needed to prove the RAG engineering.
- **BM25 + FAISS:** exact-word and semantic retrieval complement one another. The corpus is small enough for local FAISS rather than a managed vector database.
- **RRF:** combines ranked lists without assuming BM25 and vector scores share the same scale.
- **Cross-encoder reranking:** adds a more contextual second-stage relevance score, at the cost of CPU/GPU memory and extra latency.
- **MMR:** controls redundancy among retrieved passages. It is not a confidence score and should not be interpreted as evidence certainty.
- **SQLite:** practical for a local/single-operator prototype. Multi-user or multi-instance deployment should move to a managed relational database and per-user access controls.

The implementation stores readable chunk records, vectors, a FAISS index and a manifest with SHA-256 checksums. These artifacts must be rebuilt together after changing the corpus, chunking configuration or embedding model. BM25 is built in memory from the canonical chunk file at startup; it is not loaded from a Python pickle.

---

## Research implementation versus current application

This distinction is essential when presenting ESCAI in a portfolio or discussing the paper.

| Area | Research paper | Current application in this repository |
|---|---|---|
| Models | Four open-weight model families: Phi-4-mini, Gemma-3, Qwen3, Llama 3.1 | One configurable Groq-hosted LLM for the application path |
| Methods | Controlled comparison of RAG, QLoRA FT and Hybrid | Retrieval-grounded generation (RAG application) |
| Fine-tuning | QLoRA experiment with 72 supervised examples | QLoRA training is not part of the API runtime |
| Corpus | Original eight PDFs and 1,718 original chunks | User supplies authorised PDFs; new page-aware chunker and index manifest |
| Retrieval | Paper settings documented above | Configurable BM25 + FAISS + RRF + optional BGE reranker + page dedup + MMR |
| Examples | Worked examples and two short doctrinal excerpts in the research prompt | Separate worked-example retrieval is deferred until it can be evaluated independently |
| Evaluation | GPT-4o-mini judge, deterministic diagnostics, context precision and citation faithfulness | Human-entered annotations and deterministic checks; no automated claim-entailment judge is included |
| Serving | Colab/notebook-based experimental workflow | FastAPI + Streamlit + SQLite + Docker options |

The current ingester uses target 420 words, maximum 600 words and 50-word overlap, and stores physical PDF page and printed page label separately when available. These settings are intentionally different from the original notebook/paper pipeline. The new corpus will not necessarily produce 1,718 chunks or the same retrieval rankings.

The notebook's historic Groq model ID, `llama-3.3-70b-versatile`, was shut down for free/developer-tier usage on 16 August 2026. Groq recommends `openai/gpt-oss-120b` as a replacement for that ID; this repository uses it as the configurable default. Confirm model availability and account limits with the Groq model deprecation page before deployment.

> [!WARNING]
> Do not claim the paper's 0.807 fine-tuning mean as the current application's score. It belongs to the paper's controlled four-model/three-method experiment. The application needs its own labelled evaluation results.

---

## Doctrine PDF links and rights

The following are links to the publications named by the paper or to the official publication catalogue. A link is not permission to redistribute, embed, or store a document. Verify the exact edition, distribution statement, copyright terms and intended hosting environment before ingestion.

> **Link and edition check last reviewed:** 3 December 2026. URLs may move; use the issuing authority catalogue to confirm the current file before ingestion.

| Paper source | Link(s) | Edition / access note |
|---|---|---|
| Joint Doctrine, Indian Armed Forces | Official IDS PDF (historical direct URL) · Integrated Defence Staff doctrine portal · Official Ministry of Defence / PIB release | PIB confirms release of Joint Doctrine Indian Armed Forces – 2017 on 25 April 2017. The historic IDS PDF URL is listed in secondary citations to the official document but was not directly fetchable during this link check; verify it in a browser. The document copy appears to carry a reproduction restriction, so do not redistribute or externally index it without permission. |
| U.S. FM 2-0, Intelligence | 2023 PDF copy (FAS mirror) · Current Army Publishing Directorate record · Current APD PDF | The paper does not state the edition. The APD record now lists a 1 October 2026 edition; that is not assumed to be the version used to create the paper's 433 chunks. The 2023 copy is a third-party hosted PDF, not the official publishing portal. |
| U.S. FM 3-0, Operations | October 2022 PDF copy · Current Army Publishing Directorate record · Current APD PDF | The paper does not state the edition. The APD record lists a 21 March 2025 edition; it is not assumed to be the version used to create the paper's 446 chunks. The October 2022 PDF link is a third-party mirror. |
| U.K. Wargaming Handbook | Official GOV.UK publication page · Official 2017 PDF | Restricted for external retrieval use. The PDF says MOD owns the IP and prohibits forwarding, copying, distribution, reproduction, storage in a retrieval system or transmission outside MOD without VCDS permission. Do not add it to a public or externally hosted RAG index without written permission. |
| ATP 4-02.2, Medical Evacuation | Official Army Publishing Directorate PDF, July 2019 · APD ATP catalogue | The official PDF identifies the publication as dated 12 July 2019 and says distribution is approved for public release and unlimited. Confirm the terms still apply to your intended redistribution and hosting use. |
| U.S. ATP 4-02, Casualty | Possible catalogue match: ATP 4-02.5, Casualty Care · Possible match PDF · APD ATP catalogue | Do not assume this is the paper's file. The paper writes "ATP 4-02, Casualty"; APD lists ATP 4-02.5 as Casualty Care (10 May 2013, with Change 1 dated 14 August 2020) and marks parts superseded by later publications. Confirm the exact original PDF before matching its 178 chunks. |
| JP 2-0, Joint Intelligence | Official Joint Chiefs of Staff 2-0 Intelligence Series page · Public PDF copy hosted by FAS / external mirror | The official page describes JP 2-0 and says the full list is on JEL+, which requires CAC access. The linked public PDF is an external copy and may be an older edition; do not assume it matches the paper's 125-chunk source. Confirm edition/date and rights before using it. |
| U.S. FM 3-61, Public Affairs | 2014 FM 3-61 PDF copy · Current APD record · Current FM 3-61 PDF, Feb. 2022 with Change 1 (Aug. 2025) | Current APD version is titled Communication Strategy and Public Affairs Operations and supersedes the 1 April 2014 version. The paper's shorter title does not identify which version was indexed. |

### Recommended source verification before ingestion

For each file, record:

- exact title and publication number;
- edition/publication date and all change notices;
- issuing authority and official source URL;
- retrieval date;
- distribution statement / reuse rights;
- SHA-256 digest;
- whether the document may be stored in the planned local or hosted retrieval system.

The ingestion manifest records input filenames and hashes, but maintain the release/rights record separately. Put only approved files into `data/doctrine_pdfs/`. The directory is ignored by Git and PDFs are not bundled with this repository.

---

## Repository structure

```text
ESCAI/
├── .github/workflows/ci.yml       # Compile + automated tests on GitHub Actions
├── data/
│   ├── doctrine_pdfs/             # Approved PDFs only; ignored by Git
│   ├── examples/                  # Optional worked examples; not used by baseline RAG
│   ├── templates/                 # INTREP, SITREP, CASREP and MEDIA templates
│   └── indexes/                   # Generated chunk/vector/FAISS/manifest artifacts; ignored
├── docs/
│   ├── architecture.md
│   ├── corpus-sources.md
│   ├── decision-log.md
│   ├── deployment.md
│   ├── evaluation.md
│   ├── legacy-notebook-map.md
│   ├── manus-brief.md
│   └── research-vs-app.md
├── evals/
│   ├── retrieval_qrels.schema.example.jsonl
│   └── generation_annotations.schema.example.jsonl
├── scripts/
│   ├── ingest.py
│   ├── evaluate_retrieval.py
│   └── evaluate_generation.py
├── src/escai/
│   ├── api.py                     # FastAPI routes and readiness
│   ├── evaluation.py              # Retrieval metrics and paper composite
│   ├── generation.py              # Groq prompt construction and generation
│   ├── ingestion.py               # PDF extraction, cleaning and chunking
│   ├── pipeline.py                # Orchestrates retrieval, generation and checks
│   ├── retrieval.py               # BM25 + FAISS + RRF + reranking + MMR
│   ├── retrieval_utils.py         # RRF/MMR helpers
│   ├── schemas.py                 # Request/response validation
│   ├── settings.py                # Environment-driven configuration
│   ├── storage.py                 # SQLite history and feedback
│   ├── ui.py                      # Streamlit user interface
│   └── validation.py              # Deterministic checks
├── tests/                         # Unit and integration-level tests
├── Dockerfile.api
├── Dockerfile.ui
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt                # UI-only dependencies for Streamlit Cloud
└── README.md
```

---

## Run locally

### Requirements

- Python 3.11 recommended; `pyproject.toml` supports Python 3.11 and 3.12.
- Windows PowerShell, macOS Terminal or Linux shell.
- Internet connection on first run to install Python packages and download embedding/reranker weights.
- Sufficient disk space and memory for the local transformer model cache, embeddings and reranker.
- A Groq API key for text generation. PDF ingestion and retrieval can be tested separately from generation.
- Doctrine PDFs that you are allowed to process. They are not included in this repository.

The default runtime device is CPU. CUDA can be selected only after installing a PyTorch build compatible with the local GPU and validating available memory. CPU is slower but simplifies the first local setup.

### 1. Clone and create a virtual environment

```powershell
# Windows PowerShell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[api,rag,ui,dev]"
```

macOS / Linux:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[api,rag,ui,dev]'
```

### 2. Configure environment variables

Copy the example environment file:

```powershell
# Windows PowerShell
Copy-Item .env.example .env
```

```bash
# macOS / Linux
cp .env.example .env
```

Edit `.env`:

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

ESCAI_DATA_DIR=data
ESCAI_INDEX_DIR=data/indexes
ESCAI_TEMPLATES_DIR=data/templates
ESCAI_DB_PATH=data/escai.sqlite3

ESCAI_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
ESCAI_RERANKER_MODEL=BAAI/bge-reranker-base
ESCAI_DEVICE=cpu
ESCAI_RERANKER_ENABLED=true

ESCAI_SPARSE_TOP_K=8
ESCAI_DENSE_TOP_K=8
ESCAI_RERANK_CANDIDATES=20
ESCAI_FINAL_TOP_K=3
ESCAI_RRF_K=60
ESCAI_MMR_LAMBDA=0.7

ESCAI_API_TOKEN=
ESCAI_API_URL=http://127.0.0.1:8000
```

> [!WARNING]
> Keep the real Groq key and any API token out of notebooks, screenshots, source files, issues and Git history. `.env` is ignored by Git.

### 3. Add approved doctrine PDFs

Place approved PDF files under:

```text
data/doctrine_pdfs/
```

Do not copy the paper's expected count of eight files blindly. Resolve the source editions and rights first. If a document cannot be hosted or stored in a RAG index under its release conditions, omit it or seek permission.

### 4. Build the index

From the repository root:

```bash
python scripts/ingest.py
```

The script:

- extracts text and page metadata from each PDF;
- creates page-aware paragraph chunks;
- computes normalized MiniLM embeddings;
- creates a FAISS inner-product index;
- writes a manifest with source statistics, parameters and SHA-256 checksums.

Expected artefacts:

| File | Purpose |
|---|---|
| `data/indexes/chunks.jsonl` | Canonical readable chunk text and provenance |
| `data/indexes/vectors.npy` | Normalized vector matrix aligned by row to the chunk file |
| `data/indexes/doctrine.faiss` | FAISS index over those aligned vectors |
| `data/indexes/manifest.json` | Chunk count, embedding model, chunk settings, source hashes and artifact checksums |

The API verifies the integrity and alignment of these artefacts before using them. Rebuild all four after changing the PDF corpus, chunker or embedding model. Do not hand-edit the JSONL after the index is created.

### 5. Start the API

In terminal 1:

```bash
uvicorn escai.api:app --reload --app-dir src --host 127.0.0.1 --port 8000
```

Check:

- API root: <http://127.0.0.1:8000/>
- Readiness: <http://127.0.0.1:8000/health>
- Interactive API documentation: <http://127.0.0.1:8000/docs>

If the API reports `not_ready`, check that the index exists and that its manifest and artifact checksums match. A missing Groq key should disable generation but does not mean local indexing has failed.

### 6. Start the Streamlit UI

In terminal 2, from the repository root and with the virtual environment active:

```bash
streamlit run src/escai/ui.py
```

Open the local URL shown in the terminal, normally <http://localhost:8501>.

The UI supports scenario entry, report-type selection, generation, source review, validation display, feedback and report downloads. Run history is stored in SQLite and is available through the API history endpoint; a dedicated history screen is not implemented in the current UI. Every report still needs human review.

### 7. Test the setup

```bash
python -m compileall -q src scripts tests
pytest
```

GitHub Actions runs a lightweight compile/test workflow on pushes and pull requests. It does not download the full transformer weights or call Groq during CI.

---

## Run with Docker Compose

Docker is optional. It can make local service startup repeatable, but the first build still downloads Python packages and model weights.

1. Create `.env` and set the Groq key as described above.
2. Add approved PDFs and run ingestion on the host, or make sure your generated index files are visible under `./data/indexes`.
3. Start both services:

```bash
docker compose up --build
```

Open:

- Streamlit: <http://localhost:8501>
- FastAPI docs: <http://localhost:8000/docs>

Stop the services:

```bash
docker compose down
```

The Compose file mounts `./data` into the API container so the local index and SQLite database survive container recreation. Do not bake private doctrine PDFs, model keys or user-generated reports into a public image.

---

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Service identity and version |
| `GET` | `/health` | Readiness and index/model status |
| `POST` | `/v1/retrieve` | Retrieve and inspect evidence without generating a report |
| `POST` | `/v1/generate` | Generate a structured draft and return its evidence and validation result |
| `POST` | `/v1/feedback` | Store a human rating/comment against a run |
| `GET` | `/v1/history?limit=20` | Retrieve recent stored runs |

When `ESCAI_API_TOKEN` is non-empty, protected routes expect an `X-API-Key` header. Leave it blank for a private localhost-only development setup. This token protects the UI-to-API connection; it is not end-user authentication.

---

## Evaluation

A portfolio-worthy RAG project should show both what the retriever finds and whether the generated output is supported. ESCAI keeps these evaluations separate.

### 1. Retrieval evaluation in this repository

The current retrieval evaluation script reports macro-averaged:

- **Precision@K:** how many of the returned top-K chunks are relevant;
- **Recall@K:** how much of the labelled relevant set was retrieved;
- **MRR:** how highly the first relevant chunk appears;
- **nDCG@K:** ranking quality with binary relevance in the current qrels schema (a chunk is labelled relevant or not relevant; graded relevance is not currently represented).

Create `evals/retrieval_qrels.jsonl` from the schema example. Replace example IDs with actual `chunk_id` values from `data/indexes/chunks.jsonl` and have a human reviewer assign relevance labels. The first baseline should use the same query set and relevance judgements for every retriever variant.

Example JSONL record:

```json
{"query_id":"example-001","inject_type":"INTREP","query":"Find doctrine about source reliability and information credibility","relevant_chunk_ids":["replace-with-real-chunk-id"],"k":5}
```

Run:

```bash
python scripts/evaluate_retrieval.py
```

The report is written to `evals/retrieval_report.json`. Compare at least these configurations in controlled runs:

- BM25 only;
- dense FAISS only;
- hybrid BM25 + dense + RRF;
- hybrid with reranking disabled/enabled;
- hybrid with MMR disabled/enabled.

The current script executes the configured hybrid retriever. If you add experiment switches for BM25-only, dense-only or component ablations, keep query IDs, qrels and evaluation settings identical across runs.

Suggested initial label set: 10–20 queries per report type, including exact terminology, paraphrased questions, ambiguous requests and no-evidence queries. Expand to 50+ per type for a more credible comparison. These are project recommendations, not paper-reported sample sizes.

### 2. Generation evaluation in this repository

The current generation evaluation script calculates the five-score paper composite from actual annotations entered by a reviewer or explicitly attributed judge. It does not call GPT-4o-mini automatically.

Create `evals/generation_annotations.jsonl` using the example schema. Each record includes:

- `hallucination_absence`;
- `doctrine_accuracy`;
- `format_compliance`;
- `relevance`;
- `consistency`;
- the deterministic flags observed for that run;
- an annotator identifier/role and notes.

All five criterion scores must be on the 0–1 scale. Example:

```json
{"run_id":"real-run-id","inject_type":"INTREP","hallucination_absence":0.8,"doctrine_accuracy":0.9,"format_compliance":1.0,"relevance":0.9,"consistency":0.8,"deterministic_flags":[],"annotator":"reviewer-1","notes":"Replace with an actual review"}
```

Run:

```bash
python scripts/evaluate_generation.py
```

The output is `evals/generation_report.json`. The report includes the mean weighted composite, the fraction of annotated reports with one or more flags and per-rule occurrence counts.

Use the paper's formula only when you intend to compare against its rubric:

```text
Q = 0.30H + 0.25D + 0.20F + 0.15R + 0.10C
```

For stronger review quality, use two independent reviewers on at least a subset, record disagreement, report the rubric version and keep model, prompt, temperature, test case ID and date for every output. Do not compare scores across different judges or evaluation sets as though they were the same benchmark.

### 3. Deterministic validation and provenance checks

The current app validates selected report structure, citation IDs, scenario-grid consistency and a limited casualty contradiction pattern. The validator is a practical guardrail, not a proof of truth. In particular:

- citation-ID validity does not imply that the cited passage supports the claim;
- a coordinate pattern check does not establish that a location is true;
- required-heading checks do not establish that the report is complete or doctrinally correct;
- no automated rule can replace an exercise controller's review.

The research paper's original seven diagnostics are not identical to the validator implementation in this repository. Keep the research metric names and new app flags clearly separated in experiment reports.

### 4. Operational observability

For each run, measure and retain (where available):

- embedding/index load time and cold-start time;
- sparse, dense, fusion, reranker and total retrieval latency;
- generation latency and total request latency;
- retrieved passage count and retrieval fallback stage;
- prompt/completion/total tokens and the selected model ID;
- validation errors and warnings;
- provider failures and HTTP status codes;
- human feedback and reviewer outcome.

Only report cost when it is calculated from real provider usage and a dated provider price source. Do not make up latency, token or dollar savings.

### 5. How to reproduce the paper's evaluation

A genuine replication requires the original:

- eight PDFs with exact edition/change metadata;
- 1,718-chunk index or enough ingestion artefacts to reproduce it;
- 72 supervised examples and the training/test split manifest;
- 24 TEST24 scenarios with difficulty labels;
- all four exact base model revisions/tokenizers;
- QLoRA adapters or the exact training code/configuration;
- 288 outputs, GPT-4o-mini judge scores and deterministic flag records;
- retrieval and citation annotations.

Those assets were not included with the uploaded notebook and paper. The scripts in this repository support new, transparent application evaluation; they do not reconstruct missing research data or claim a paper replication by themselves.

---

## Deployment

### Recommended first hosted-demo topology

- **Render Web Service:** FastAPI backend, with a persistent disk mounted at `/var/data` for the index artefacts and SQLite database. Render persistent disks require a paid service; the disk is attached to one service instance and prevents horizontal scaling while attached.
- **Streamlit Community Cloud:** Streamlit frontend, connected to the same GitHub repository and using `src/escai/ui.py` as the entrypoint.
- **Groq:** server-side model provider. Keep `GROQ_API_KEY` only in the backend environment.

This keeps the frontend small and avoids adding a separate React/Next application. The local Docker option remains available for an all-in-one demo.

### Deploy the API to Render

1. Push the repository to GitHub.
2. Create a new Render Web Service from that repository.
3. Use the Python runtime.
4. Set the build command:

   ```bash
   pip install ".[api,rag]"
   ```

5. Set the start command:

   ```bash
   uvicorn escai.api:app --host 0.0.0.0 --port $PORT --app-dir src
   ```

6. Attach a persistent disk mounted at `/var/data`.
7. Set backend environment variables:

   ```dotenv
   GROQ_API_KEY=your_server_side_key
   GROQ_MODEL=openai/gpt-oss-120b
   ESCAI_DATA_DIR=/var/data
   ESCAI_INDEX_DIR=/var/data/indexes
   ESCAI_TEMPLATES_DIR=data/templates
   ESCAI_DB_PATH=/var/data/escai.sqlite3
   ESCAI_DEVICE=cpu
   ESCAI_API_TOKEN=a-long-random-secret
   ```

8. Copy the approved index artefacts into `/var/data/indexes` using a controlled deployment or restoration process. The repository does not automatically upload your PDFs or FAISS index to Render.
9. Check `https://YOUR-API.onrender.com/health` and inspect startup logs.

### Deploy the UI to Streamlit Community Cloud

1. Connect the GitHub repository to Streamlit Community Cloud.
2. Set the application entrypoint to `src/escai/ui.py`.
3. The root `requirements.txt` is deliberately UI-only; it avoids installing FAISS and PyTorch in the frontend container.
4. Configure Streamlit secrets:

   ```toml
   ESCAI_API_URL = "https://YOUR-API.onrender.com"
   ESCAI_API_TOKEN = "the-same-long-random-token-as-the-API-service"
   ```

5. Open the app and verify one request per report type plus a no-evidence case.

### Public-release security gate

> [!WARNING]
> **Do not expose this prototype to unauthenticated visitors as-is.** The shared UI-to-API token does not authenticate visitors. A public Streamlit UI can let anyone trigger generation using the server-side provider key, and the history route stores shared run records. Before public exposure, implement visitor authentication, per-user authorization and history isolation, rate limiting/quotas, deletion and retention controls, request monitoring and an abuse-response plan. Until then, prefer localhost, a private deployment or a controlled demo.

Render's default filesystem is ephemeral. Use a persistent disk or managed storage for index files and SQLite. Persistent disks are available for paid Render services, are attached to one service instance, and prevent horizontal scaling while attached; they also affect deploy availability. Budget for the paid API service and storage before choosing this route. A single Render instance is the intended first deployment shape; before horizontal scaling or concurrent workloads, move SQLite to Postgres and consider a worker process for model inference. Review the official Render disk documentation, FastAPI deployment guide, and Streamlit Community Cloud deployment guide.

---

## Important limitations

- The source PDFs are not bundled. The paper and notebook were supplied, but the source documents and several original experiment assets were not. Use only the exact versions you can lawfully obtain and process.
- The original 1,718 chunk count is not a target for the new ingester. Chunking and page mapping have been revised; evaluate the new index independently.
- Retrieval confidence is not calibrated. A top result is still only the best item in a candidate pool. Build qrels and calibrate no-evidence abstention before claiming reliable retrieval.
- Citation support is not verified end-to-end. The app maps `[DOC-N]` identifiers to real retrieved chunks, but it does not prove that each claim is entailed by its cited passage.
- Validator coverage is limited. Deterministic checks cover selected patterns, not all factual or doctrinal errors.
- Worked-example retrieval is deferred. The notebook's 28-example index can be added back after it is separately evaluated for style benefit and scenario-information leakage.
- The research benchmark and live app use different generation setups. The app's Groq model and new corpus index are not the same experimental arms as the paper's four-model RAG/FT/Hybrid comparison.
- The current history model is single-operator. SQLite and the shared history endpoint are not multi-tenant storage.
- No production security claim is made. Authentication, rate limiting, multi-user access controls, audit/retention, and operational monitoring require additional work.
- No open-source license is asserted here. `pyproject.toml` currently carries a proprietary/source-rights review notice. Review code ownership, third-party package licences and doctrine permissions before adding an OSS license or inviting redistribution.

---

## Further implementations

The following roadmap prioritises evidence quality and system reliability over adding complexity for its own sake.

### Priority 1 — Evidence quality

- Claim extraction and claim-to-passage entailment checks.
- Source-aware citation rendering with PDF page links and passage snippets.
- Retrieval abstention when no evidence crosses a calibrated threshold.
- Human-reviewed qrels for every report type and controlled retriever ablations.
- Explicit handling of contradictory sources, edition dates and source authority.

### Priority 2 — Evaluation and observability

- Expand the benchmark beyond 100 scenarios as recommended in the paper.
- Run multiple training and generation seeds for research comparisons.
- Add blinded expert review and reviewer-agreement analysis.
- Capture token usage, latency, provider errors and per-stage traces.
- Add prompt/model/index version IDs to every saved run.
- Add regression tests for document-version changes and known failure cases.

### Priority 3 — Product and operations

- Add user authentication, per-user history, rate limits, quotas and deletion controls.
- Move multi-user history from SQLite to Postgres.
- Add controlled background ingestion/re-indexing if the corpus grows.
- Add a reviewer approval state before reports can be exported or shared.
- Add DOCX/PDF exports after the report schema and source rendering are stable.

### Priority 4 — Research extensions

- Reintroduce the notebook's separate few-shot example index and measure whether it improves format/style without leaking facts.
- Reproduce QLoRA and Hybrid experiments after the original training/evaluation assets are recovered.
- Test retrieval-aware adapter training, query-adaptive source selection and corpus-coverage ablations, as proposed in the paper.
- Compare a broader model-size range using controlled prompts, test scenarios and scoring rubrics.

LangGraph, Redis, Kubernetes, a hosted vector database and a separate Next.js frontend are intentionally not part of the first version. Add them only when a measured requirement—multi-step state, concurrency, multiple instances, corpus size or UI capability—justifies the extra operational cost.

---

## Glossary for newcomers

| Term | Simple explanation |
|---|---|
| LLM | A large language model that generates or transforms text from instructions and context. |
| RAG | Retrieval-Augmented Generation: find relevant source material first, then pass it to a model as context for its response. |
| Chunk | A smaller, searchable piece of a longer document. Each ESCAI chunk keeps source and page metadata. |
| Embedding | A numeric representation of text that lets the system search for semantic similarity. |
| Vector database / index | A structure for searching embedding vectors. ESCAI uses a local FAISS index rather than a separate hosted database. |
| BM25 | A keyword-based search algorithm. It is useful when the exact term or phrase matters. |
| Dense retrieval | Semantic search using embeddings rather than exact word overlap. |
| RRF | Reciprocal Rank Fusion: a method for combining multiple ranked search-result lists. |
| Cross-encoder reranker | A model that scores a query and a candidate passage together to improve the order of retrieved passages. |
| MMR | Maximal Marginal Relevance: a selection method that balances relevance with diversity. |
| QLoRA | A memory-efficient fine-tuning approach that trains low-rank adapters while using a quantized base model. |
| Faithfulness / citation support | Whether a generated claim is actually supported by the source passage cited for it. |
| Precision@K / Recall@K | How many of the top-K retrieved results are relevant, and how many relevant results were found. |
| nDCG / MRR | Ranking metrics that reward relevant passages appearing near the top of search results. |

---

## Contributing and repository hygiene

Contributions should preserve traceability and reproducibility. Before opening a pull request:

- Run `python -m compileall -q src scripts tests` and `pytest`.
- Add tests for changed ingestion, retrieval, API or validation behaviour.
- Record changes to chunking, embedding model, reranker, prompt or evaluation rubric in `docs/decision-log.md`.
- Rebuild the index after changing corpus, chunker or embedding configuration.
- Never commit `.env`, API keys, doctrine PDFs, FAISS/vector artefacts, SQLite databases, generated reports or private evaluation assets.
- Keep research results and current-app results separately labelled.
- Do not change the source-rights or safety scope without documenting the reason and review requirements.

### Push to GitHub

```bash
git init
git add .
git status                 # verify no .env, PDFs, indexes or local DB are staged
git commit -m "Document ESCAI research and RAG application"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

No remote URL was supplied with the notebook/paper upload, so this README does not assume a GitHub repository address.

---

## Research reference

The research figures and methodological details in this README are taken from the supplied 10-page ESCAI manuscript, particularly:

- **Pages 1–3:** task definition, eight-publication corpus, 1,718 chunks, 72 examples, TEST24 design, model checkpoints and QLoRA settings.
- **Pages 4–5:** prompt/decoding controls, two-layer evaluation, semantic composite and Table 4 results.
- **Pages 5–7:** retrieval context precision, citation faithfulness, report-type results, sensitivity analysis, paired bootstrap comparisons and deterministic error counts.
- **Pages 8–10:** discussion, limitations, human spot-check protocol, conclusion and future work.

The supplied manuscript's first page leaves the author/affiliation field blank; this README therefore does not invent author names or citation metadata.
