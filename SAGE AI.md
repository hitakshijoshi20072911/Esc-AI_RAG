# SAGE AI — Scientific AI Research & Knowledge Engine

> **An evidence-grounded multimodal research intelligence platform for exploring scientific literature, synthesizing findings, discovering research gaps, and tracing answers back to their source documents.**

SAGE AI transforms collections of scientific papers and technical documents into an interactive, searchable research knowledge base.

Instead of treating research papers as plain text and relying on a single vector search pipeline, SAGE combines **hybrid retrieval, cross-encoder reranking, knowledge graphs, entity extraction, multimodal document understanding, and LLM-based evidence verification** to provide more reliable and context-aware research assistance.

The goal is simple:

> **Move from "chatting with PDFs" to actually understanding and navigating a body of research.**

---

##  Why SAGE?

Scientific literature is difficult to analyze at scale.

A researcher may need to:

* Read dozens of papers to understand a research area
* Compare methodologies across studies
* Find datasets and models used by different researchers
* Trace claims back to their original sources
* Identify conflicting findings
* Understand tables, figures, and diagrams
* Discover limitations repeatedly mentioned across the literature
* Find unexplored research directions

Traditional keyword search is too narrow.

Basic vector RAG often retrieves semantically similar text without understanding relationships between entities, documents, and research concepts.

SAGE addresses this by combining multiple retrieval and reasoning strategies into a unified research intelligence pipeline.

---

# Addition of metrics and results on the basis of test scores and accuracy (imp): 
1. need to test it on various amounts of pdfs and parsing details 
---

#  Core Capabilities

### Multimodal Research Document Processing

Process collections of research papers and technical PDFs containing:

* Text
* Tables
* Figures
* Captions
* Page metadata
* Document structure

SAGE uses adaptive document processing to extract and organize heterogeneous PDF content into a searchable research knowledge base.

---

### Hybrid Retrieval

Combines multiple retrieval strategies:

* Dense semantic retrieval using **FAISS**
* Sparse keyword retrieval using **BM25**
* Graph-based retrieval using **Neo4j**
* Reciprocal Rank Fusion for combining candidate results

This allows SAGE to capture both:

> "What concepts are semantically related?"

and:

> "Where is this exact technical term mentioned?"

---

### 🎯 Cross-Encoder Reranking

Initial retrieval produces a larger candidate pool.

A cross-encoder reranker then evaluates the relevance between the user's query and candidate passages to improve the quality of the final evidence set.

```text
User Query
    │
    ├───────────────┐
    ▼               ▼
 FAISS             BM25
Semantic Search   Keyword Search
    │               │
    └───────┬───────┘
            ▼
      Result Fusion
            │
            ▼
     Cross-Encoder
       Reranking
            │
            ▼
     Relevant Evidence
```

---

### 🕸️ Research Knowledge Graph

SAGE extracts entities and relationships from research documents and stores them as a graph.

The graph can represent relationships between:

* Papers
* Authors
* Methods
* Models
* Datasets
* Organizations
* Research topics
* Findings
* Limitations

For example:

```text
Paper A
   │
   ├── uses ──────────► XGBoost
   │
   ├── trained on ────► Sentinel-2
   │
   ├── predicts ──────► PM2.5
   │
   └── limitation ────► Temporal Resolution
```

This allows SAGE to move beyond isolated text chunks and reason over relationships across a research corpus.

---

### 🧠 Entity & Relationship Extraction

SAGE uses NLP models such as **GLiNER** to identify important entities from research content.

Entities can be used to enrich the knowledge graph and improve retrieval.

The system can also extract typed relationships between entities using LLM-assisted processing.

---

### 🖼️ Multimodal Research Understanding

Scientific papers often contain critical information that is not present in paragraphs.

SAGE can process visual research content such as:

* Charts
* Figures
* Diagrams
* Tables
* Visual comparisons

Vision-capable language models can be used to interpret complex visual content and convert it into searchable descriptions.

```text
Research Paper
      │
      ├── Text ───────────► Text Index
      │
      ├── Tables ─────────► Structured Evidence
      │
      └── Figures ────────► Vision Analysis
                               │
                               ▼
                       Searchable Context
```

---

### 💬 Evidence-Grounded Research Assistant

Users can ask questions across one or multiple research documents.

Example questions:

> "What machine learning methods have been used to estimate PM2.5?"

> "Compare the methodologies used in these papers."

> "Which studies use satellite-derived data?"

> "What are the most common limitations reported across the literature?"

> "Which research directions appear underexplored?"

SAGE retrieves relevant evidence before generating a response, reducing dependence on the LLM's parametric knowledge.

---

### 🔗 Source-Aware Answers

SAGE is designed around an evidence-first approach.

Responses can be associated with:

* Source document
* Page number
* Relevant chunk
* Figure or table reference

The objective is to allow researchers to move from:

```text
Answer
   │
   ▼
Evidence
   │
   ▼
Original Paper
   │
   ▼
Exact Page / Section
```

This makes the system more useful for research and technical analysis where traceability matters.

---

### 🛡️ LLM Response Verification

Generated answers can be passed through an additional verification stage to evaluate whether the response is sufficiently supported by the retrieved evidence.

The system is designed to help identify:

* Unsupported claims
* Missing evidence
* Potential hallucinations
* Weakly grounded answers

This creates a pipeline closer to:

```text
Retrieve
   ↓
Rerank
   ↓
Generate
   ↓
Verify
   ↓
Return Evidence-Grounded Answer
```

---

### 📊 RAG Evaluation

SAGE includes evaluation capabilities for measuring retrieval and generation quality.

The evaluation pipeline can be extended to benchmark:

* Retrieval Recall@K
* Precision@K
* Mean Reciprocal Rank (MRR)
* Context Relevancy
* Answer Relevancy
* Faithfulness
* Response latency

This enables systematic comparison between retrieval architectures instead of relying only on subjective response quality.

---

# 🏗️ System Architecture

```text
                       ┌───────────────────────┐
                       │      Researcher       │
                       └───────────┬───────────┘
                                   │
                                   ▼
                        ┌─────────────────────┐
                        │   Research Query    │
                        └──────────┬──────────┘
                                   │
             ┌─────────────────────┼─────────────────────┐
             │                     │                     │
             ▼                     ▼                     ▼
      Dense Retrieval        Sparse Retrieval      Graph Retrieval
          FAISS                   BM25                  Neo4j
             │                     │                     │
             └─────────────────────┼─────────────────────┘
                                   │
                                   ▼
                         Reciprocal Rank Fusion
                                   │
                                   ▼
                         Cross-Encoder Reranker
                                   │
                                   ▼
                       Top Relevant Evidence
                                   │
                  ┌────────────────┴────────────────┐
                  │                                 │
                  ▼                                 ▼
             Text Evidence                    Visual Evidence
                  │                                 │
                  └────────────────┬────────────────┘
                                   │
                                   ▼
                            LLM Synthesis
                                   │
                                   ▼
                         Evidence Verification
                                   │
                                   ▼
                        Research Intelligence
                                   │
                     ┌─────────────┼─────────────┐
                     ▼             ▼             ▼
                  Answer       Citations      Insights
                     │             │             │
                     └─────────────┼─────────────┘
                                   ▼
                              Researcher
```

---

# 🔄 End-to-End Pipeline

## 1. Document Ingestion

Researchers upload one or more scientific papers or technical documents.

```text
PDF Collection
      │
      ▼
Document Profiling
      │
      ▼
Text / Table / Figure Extraction
```

---

## 2. Document Preprocessing

Extracted content is cleaned and normalized.

Processing may include:

* Line-break normalization
* Hyphenation repair
* Duplicate text removal
* Page metadata extraction
* Table and figure identification
* Printed page-number detection

---

## 3. Semantic Chunking

Documents are divided into overlapping chunks while preserving relevant metadata.

Each chunk retains information such as:

```text
Document
Page
Section
Chunk ID
Content Type
Source Metadata
```

---

## 4. Embedding & Indexing

Text chunks are converted into dense vector representations.

```text
Text Chunk
    │
    ▼
Sentence Transformer
    │
    ▼
Embedding
    │
    ▼
FAISS Vector Index
```

At the same time, lexical retrieval structures are built using BM25.

Entities and relationships can be stored in Neo4j for graph-based retrieval.

---

## 5. Query Processing

When a user submits a research question:

```text
User Query
    │
    ├──────────► FAISS
    │
    ├──────────► BM25
    │
    └──────────► Neo4j
```

Multiple candidate evidence sets are generated.

---

## 6. Retrieval Fusion

Results from different retrieval methods are combined using Reciprocal Rank Fusion.

This allows the system to benefit from:

* Semantic similarity
* Exact keyword matching
* Entity relationships

---

## 7. Reranking

The candidate passages are scored by a cross-encoder model.

Only the highest-quality evidence is passed to the generation stage.

---

## 8. LLM Synthesis

The selected context is provided to an LLM to generate a research-oriented answer.

The system is designed to prioritize retrieved evidence over unsupported model knowledge.

---

## 9. Verification

The generated response can be evaluated against the retrieved evidence to identify unsupported claims and improve answer reliability.

---

# 🧪 Example Research Workflow

Imagine a researcher studying:

> **The relationship between urban green cover and PM2.5 pollution.**

They upload:

```text
Paper 01.pdf
Paper 02.pdf
Paper 03.pdf
...
Paper 30.pdf
```

They ask:

> "What machine learning methods have been used to estimate PM2.5 from satellite-derived features?"

SAGE processes the query through:

```text
FAISS
+
BM25
+
Neo4j
      │
      ▼
Reranking
      │
      ▼
Evidence Selection
      │
      ▼
LLM Synthesis
      │
      ▼
Verified Answer
```

The researcher can then ask follow-up questions such as:

> "Compare XGBoost and Random Forest approaches."

> "Which studies incorporate meteorological variables?"

> "What datasets are most commonly used?"

> "What limitations appear repeatedly?"

> "What research gaps can be identified across these studies?"

This transforms SAGE from a document question-answering tool into a **research exploration and synthesis system**.

---

# 🛠️ Technology Stack

| Category                 | Technology             |
| ------------------------ | ---------------------- |
| Language                 | Python                 |
| LLM Framework            | LangChain              |
| LLM Inference            | Groq / Local LLMs      |
| Embeddings               | Sentence Transformers  |
| Vector Search            | FAISS                  |
| Keyword Search           | BM25                   |
| Reranking                | Cross-Encoder          |
| Entity Extraction        | GLiNER                 |
| Knowledge Graph          | Neo4j                  |
| PDF Processing           | PyMuPDF                |
| Multimodal Understanding | Vision-capable LLM     |
| Evaluation               | RAG evaluation metrics |
| Interface                | Streamlit              |

---

# 📁 Project Structure

```text
SAGE-AI/
│
├── app/
│   ├── ui/
│   │   └── streamlit_app.py
│   │
│   ├── ingestion/
│   │   ├── pdf_parser.py
│   │   ├── document_profiler.py
│   │   └── multimodal_extractor.py
│   │
│   ├── retrieval/
│   │   ├── faiss_retriever.py
│   │   ├── bm25_retriever.py
│   │   ├── hybrid_retriever.py
│   │   └── reranker.py
│   │
│   ├── knowledge_graph/
│   │   ├── entity_extraction.py
│   │   └── neo4j_graph.py
│   │
│   ├── generation/
│   │   ├── llm.py
│   │   └── answer_generator.py
│   │
│   └── evaluation/
│       ├── retrieval_eval.py
│       └── rag_eval.py
│
├── data/
│   └── sample_documents/
│
├── notebooks/
│   └── experiments/
│
├── tests/
│
├── requirements.txt
├── .env.example
└── README.md
```

*The exact structure may differ depending on the final repository organization.*

---

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/<your-username>/sage-ai.git
cd sage-ai
```

## Create a virtual environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
NEO4J_URI=your_neo4j_uri
NEO4J_USERNAME=your_username
NEO4J_PASSWORD=your_password
```

Additional environment variables may be required depending on the selected LLM provider and deployment configuration.

---

# ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app/ui/streamlit_app.py
```

Open the local application in your browser and upload your research documents.

---

# 📈 Evaluation & Benchmarking

SAGE is designed to be evaluated at multiple stages of the RAG pipeline.

### Retrieval Evaluation

Compare:

```text
Dense Retrieval
      vs
BM25
      vs
Hybrid Retrieval
      vs
Hybrid + Reranking
      vs
Hybrid + Graph Retrieval
```

Recommended metrics:

* Recall@5
* Recall@10
* MRR
* Precision@K
* Retrieval latency

### Generation Evaluation

Evaluate:

* Faithfulness
* Answer relevancy
* Context relevancy
* Citation correctness
* Unsupported claim rate

### Planned Benchmark

| Pipeline                  | Recall@10 | MRR | Faithfulness | Latency |
| ------------------------- | --------: | --: | -----------: | ------: |
| FAISS                     |       TBD | TBD |          TBD |     TBD |
| BM25                      |       TBD | TBD |          TBD |     TBD |
| FAISS + BM25              |       TBD | TBD |          TBD |     TBD |
| Hybrid + Reranker         |       TBD | TBD |          TBD |     TBD |
| Hybrid + Graph + Reranker |       TBD | TBD |          TBD |     TBD |

> **Note:** Benchmark results will be added after evaluation on a curated research-question dataset.

---

# 🔬 Research Intelligence Roadmap

### Completed / In Progress

* [x] Multi-PDF ingestion
* [x] PDF text extraction
* [x] Text preprocessing
* [x] Semantic embeddings
* [x] FAISS vector retrieval
* [x] BM25 keyword retrieval
* [x] Hybrid retrieval
* [x] Cross-encoder reranking
* [x] Neo4j knowledge graph integration
* [x] Entity extraction
* [x] LLM-based answer generation
* [x] Multimodal document processing
* [x] Initial RAG evaluation pipeline

### Planned

* [ ] Page-level source citations
* [ ] Clickable evidence references
* [ ] Research paper comparison tables
* [ ] Automated methodology extraction
* [ ] Research gap discovery
* [ ] Contradiction detection across papers
* [ ] Research timeline visualization
* [ ] Interactive knowledge graph exploration
* [ ] Claim-level citation verification
* [ ] Improved multimodal table understanding
* [ ] Local LLM support
* [ ] Automated literature review generation
* [ ] Production API and deployment

---

# 🧠 Design Philosophy

SAGE is built around four principles:

### 1. Evidence over fluency

A convincing answer is not necessarily a correct answer.

SAGE prioritizes retrieved evidence and source traceability.

### 2. Hybrid retrieval over single retrieval

Different retrieval methods solve different problems.

Combining semantic, lexical, and graph-based retrieval provides broader coverage.

### 3. Research context over isolated chunks

Research findings are connected through:

* Methods
* Datasets
* Authors
* Topics
* Findings
* Limitations

Knowledge graphs help preserve these relationships.

### 4. Evaluation over assumptions

RAG systems should be measured systematically.

SAGE therefore treats retrieval and answer quality as measurable engineering problems.

---

# 🌍 Potential Applications

Although initially designed for scientific literature, the underlying architecture can support:

* Scientific research
* Systematic literature reviews
* Policy research
* Technical intelligence
* Defence research
* Legal document analysis
* Patent analysis
* Enterprise knowledge management
* Regulatory research

---

# 🚧 Current Limitations

SAGE is an actively evolving research project.

Current limitations include:

* Retrieval quality depends on document chunking and embedding quality
* Knowledge graph completeness depends on entity and relation extraction
* Vision-based extraction can introduce interpretation errors
* LLM-generated answers require evidence verification
* Large document collections can increase indexing and inference latency
* Evaluation quality depends on the construction of reliable ground-truth datasets

These limitations are being addressed through continuous benchmarking and pipeline improvements.

---

# 🗺️ Future Vision

The long-term goal of SAGE is to evolve from a document question-answering system into an **AI-powered research intelligence layer**.

The envisioned workflow is:

```text
Research Question
       │
       ▼
Literature Discovery
       │
       ▼
Document Ingestion
       │
       ▼
Multimodal Understanding
       │
       ▼
Hybrid + Graph Retrieval
       │
       ▼
Evidence Synthesis
       │
       ▼
Cross-Paper Comparison
       │
       ▼
Contradiction Detection
       │
       ▼
Research Gap Discovery
       │
       ▼
Evidence-Grounded Research Insights
```

The ultimate objective is to help researchers move from:

> **"Finding papers"**

to:

> **"Understanding the research landscape."**

---

# 👩‍💻 Author

**Hitakshi Joshi**


Interested in:

* Artificial Intelligence
* Machine Learning
* Computer Vision
* LLM Systems
* Information Retrieval
* Research Engineering
* Full-Stack AI Systems

---

# ⭐ If you find this project interesting

Consider starring the repository and exploring the architecture.

SAGE is an ongoing project focused on building reliable, evidence-grounded AI systems for complex research and knowledge-intensive workflows.
