# ESCAI — Exercise Scenario & Communication Intelligence Assistant

**ESCAI** is a doctrine-grounded AI system for generating and analyzing structured military exercise injects such as **INTREP, SITREP, CASREP, and MEDIA** reports.

It combines:

* **hybrid retrieval** over doctrine PDFs and example injects,
* **LLM-powered generation**,
* **scenario-aware validation**,
* **hallucination/consistency checks**,
* and a **Streamlit + FastAPI** application layer.

The goal is to help users create **clear, structured, realistic, and doctrine-aligned exercise outputs** for training, analysis, and research workflows.

---

## Why ESCAI?

Military and defence training documents often follow rigid reporting formats, but creating realistic injects manually is time-consuming.

ESCAI helps by:

* generating structured report drafts from a scenario prompt,
* grounding outputs in doctrine references,
* retrieving similar examples for consistency,
* validating whether required sections are present,
* and reducing unsupported or noisy content.

It is designed as a **research and training assistant**, not as a replacement for human review.

---

## Core Features

### Doctrine-grounded generation

ESCAI uses uploaded doctrine PDFs and curated templates to generate structured outputs aligned to reporting formats.

### Hybrid retrieval

The system combines:

* **FAISS** for dense semantic search,
* **BM25** for lexical retrieval,
* and **retrieval fusion** to improve evidence coverage.

### Example-driven generation

The project includes a library of example injects across multiple categories to improve formatting, realism, and consistency.

### Scenario-aware validation

Outputs are checked against:

* expected report structure,
* inject type,
* completeness of required fields,
* and domain-specific constraints.

### Hallucination guardrails

ESCAI includes a verification layer to reduce unsupported claims and improve output reliability.

### Multi-format support

Current supported formats include:

* **INTREP** — Intelligence Report
* **SITREP** — Situation Report
* **CASREP** — Casualty Report
* **MEDIA** — Public Affairs / Press Inject

---

## What ESCAI Does

A user can provide a scenario such as:

* enemy movement near a sector,
* logistics buildup,
* cyber reconnaissance activity,
* casualty incident,
* media query,
* viral video event,
* or fact-check request.

ESCAI then helps generate a structured, formatted response with relevant sections such as:

* source and situation,
* analysis,
* assessment,
* recommendations,
* personnel/logistics status,
* claims and impact analysis,
* or notification steps.

---

## System Architecture

```text
User Scenario
    ↓
Input Classification
    ↓
Retrieve Relevant Doctrine + Examples
    ↓
Hybrid Search (FAISS + BM25)
    ↓
Fusion + Reranking
    ↓
LLM Generation
    ↓
Validation / Hallucination Check
    ↓
Final Structured Inject
```

---

## Supported Report Types

### INTREP

Intelligence reports with source, analysis, assessment, and recommendations.

### SITREP

Situation reports covering enemy, friendly, personnel, logistics, communications, and commander assessment.

### CASREP

Casualty reports with incident details, casualty summary, equipment damage, and notification workflow.

### MEDIA

Public affairs / press injects including interview requests, viral content, fact-checking, social media monitoring, and response planning.

---

## Tech Stack

* **Python**
* **Streamlit**
* **FastAPI**
* **LangChain**
* **FAISS**
* **BM25**
* **PyMuPDF**
* **Sentence Transformers**
* **Cross-Encoder reranking**
* **Groq / LLM inference**
* **Doctrine templates and structured text parsing**

---

## Repository Structure

```text
ESCAI/
├── core/
├── docs/
├── tests/
├── data/
│   ├── doctrine_pdfs/
│   ├── templates/
│   ├── examples/
│   │   ├── intreps/
│   │   ├── sitreps/
│   │   ├── casreps/
│   │   └── media/
│   └── indexes/
├── app.py
├── backend.py
├── requirements.txt
└── README.md
```

---

## Setup

### 1) Clone the repository

```bash
git clone https://github.com/<your-username>/escai.git
cd escai
```

### 2) Create a virtual environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and add your API keys and backend settings:

```env
GROQ_API_KEY=your_groq_key
```

If you use a database, vector store, or other backend services, add the required values there as well.

---

## Running the Project

### Streamlit UI

```bash
streamlit run app.py
```

### Backend API

```bash
uvicorn backend:app --reload
```

---

## Example Workflow

1. Choose an inject type: `INTREP`, `SITREP`, `CASREP`, or `MEDIA`
2. Provide a scenario or prompt
3. Retrieve matching doctrine + example context
4. Generate a structured draft
5. Run validation and hallucination checks
6. Export or refine the final output

---

## Example Use Cases

### INTREP generation

A scenario involving adversary logistics buildup or reconnaissance activity can be turned into a structured intelligence report.

### SITREP generation

A unit-level operational update can be formatted into a clear situation report with personnel and logistics status.

### CASREP generation

A casualty incident can be structured into a formal casualty report with treatment and notification workflow.

### MEDIA response drafting

A press query, viral video incident, or fact-check request can be turned into a public affairs response with impact analysis.

---

## Evaluation Approach

ESCAI is designed to be evaluated on:

* structural correctness,
* doctrinal alignment,
* completeness of required sections,
* retrieval quality,
* unsupported claim rate,
* usefulness to a human reviewer,
* and generation latency.

Possible benchmark metrics include:

* section completeness score,
* retrieval recall@k,
* hallucination rate,
* expert usefulness rating,
* and formatting accuracy.

---

## Current Status

ESCAI currently includes:

* doctrine ingestion,
* structured templates,
* example-based generation support,
* hybrid retrieval,
* ranking and validation logic,
* and a working UI/backend foundation.

---

## Roadmap

Planned improvements:

* stronger source-level citations,
* more robust retrieval evaluation,
* better scenario classification,
* expanded doctrine library,
* improved validation rules,
* expert review workflow,
* export to PDF / DOCX,
* and more rigorous benchmark datasets.

---

## Safety and Usage Note

ESCAI is intended for **exercise, training, and research workflows**.

It should be used with:

* human oversight,
* doctrinal review,
* operational safety awareness,
* and appropriate restrictions for real-world deployment.

---

## Author

**Hitakshi Joshi**

If you want this README to feel more polished for GitHub, the next step would be to add:

* a banner,
* badges,
* screenshots,
* architecture diagram,
* and a short benchmark section.

---

## License

Add your preferred license here.
