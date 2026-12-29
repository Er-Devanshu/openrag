<div align="center">

<img src="docs/assets/openrag-hero.svg" alt="OpenRAG — Your knowledge, connected" width="100%">

<p>
  <a href="https://github.com/Er-Devanshu/openrag"><img src="https://img.shields.io/badge/Project-OpenRAG-2563EB?style=flat-square" alt="OpenRAG"></a>
  <img src="https://img.shields.io/badge/Status-Active%20Development-0F766E?style=flat-square" alt="Active development">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.13">
  <img src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Platform-Local--First-4F46E5?style=flat-square" alt="Local first">
</p>

**An open, modular Retrieval-Augmented Generation platform for turning documents into searchable, evidence-backed answers.**

[Overview](#-what-is-openrag) · [Architecture](#-how-it-works) · [Technology](#-technology) · [Roadmap](#-roadmap) · [Setup](#-getting-started)

</div>

---

## The idea in 10 seconds

**OpenRAG makes your documents usable by AI.**

Upload documents, extract their content, organize that content into knowledge bases, retrieve relevant evidence for a question, and generate an answer grounded in the retrieved material.

|  |  |  |  |
|---|---|---|---|
| **INGEST** | **PROCESS** | **RETRIEVE** | **ANSWER** |
| Upload documents | Extract and prepare text | Find relevant evidence | Generate grounded responses |

> **The principle:** the model should answer from relevant evidence—not rely only on what it remembers from training.

## ✦ What is OpenRAG?

OpenRAG is a project to build a complete, modular RAG application—not just a chatbot or a thin wrapper around a language model.

It is designed around four engineering goals:

- **Local-first development:** build and run the core workflow locally, without requiring a paid model API.
- **Modular components:** keep storage, embeddings, retrieval, reranking, and inference behind replaceable boundaries.
- **Traceable answers:** make it possible to connect generated answers to the documents and passages that support them.
- **Measurable quality:** evaluate retrieval and answer quality rather than assuming that fluent output is correct.

### Why build it?

| Common RAG challenge | OpenRAG engineering direction |
|---|---|
| Information is buried in files | Document ingestion and text extraction |
| Long documents are difficult to search | Chunking with source and page metadata |
| Keyword matching misses meaning | Semantic and hybrid retrieval |
| Similarity results may be poorly ranked | Reranking and relevance evaluation |
| Answers can lack evidence | Context-grounded generation and citations |
| Hosted services add cost and dependencies | Local inference architecture |

## ◈ How it works

The intended end-to-end workflow is:

```mermaid
flowchart LR
    A["📄 Documents"] --> B["Ingestion"]
    B --> C["Text extraction"]
    C --> D["Chunking"]
    D --> E["Embeddings"]
    E --> F[("Vector index")]
    G["User question"] --> H["Retrieval"]
    F --> H
    H --> I["Reranking"]
    I --> J["Context assembly"]
    J --> K["LLM generation"]
    K --> L["Answer + citations"]

    classDef input fill:#EFF6FF,stroke:#60A5FA,color:#1E3A8A
    classDef process fill:#F0FDFA,stroke:#2DD4BF,color:#134E4A
    classDef store fill:#EEF2FF,stroke:#818CF8,color:#312E81
    classDef output fill:#F0FDF4,stroke:#4ADE80,color:#14532D
    class A,G input
    class B,C,D,E,H,I,J process
    class F store
    class K,L output
```

### The two main pipelines

**1. Ingestion — prepare knowledge**

1. Upload a supported document.
2. Validate its type and size.
3. Store the original file.
4. Create its metadata record.
5. Extract text.
6. Normalize and split the text into chunks.
7. Generate embeddings and index the chunks.

**2. Retrieval and generation — answer a question**

1. Receive a user question.
2. Retrieve candidate passages from the knowledge base.
3. Combine lexical and semantic signals where appropriate.
4. Rerank candidates.
5. Assemble the most relevant context.
6. Generate an answer using the selected model.
7. Return the answer with source references.

The full pipeline is the target architecture. The current implementation covers the initial backend, upload, storage, and extraction steps; later retrieval and generation stages are on the roadmap.

## Architecture

OpenRAG separates the application into layers so that individual components can evolve without tightly coupling the entire system.

```mermaid
flowchart TB
    U["User"]
    subgraph UI["Presentation — planned"]
        N["Next.js · React · TypeScript"]
    end
    subgraph APP["Application"]
        API["FastAPI · Versioned REST API"]
        KB["Knowledge Base Service"]
        DS["Document Service"]
    end
    subgraph RAG["RAG services — planned"]
        EX["Extraction"]
        CH["Chunking"]
        EM["Embedding"]
        RT["Retrieval"]
        RR["Reranking"]
        GE["Generation"]
    end
    subgraph PERSIST["Persistence"]
        FS[("Local file storage")]
        SQL[("SQLite metadata")]
        VDB[("ChromaDB vectors — planned")]
    end
    subgraph MODEL["Model runtime — planned"]
        EMB["BGE embedding model"]
        LLM["Qwen + MLX-LM"]
    end

    U --> N --> API
    API --> KB --> SQL
    API --> DS --> FS
    DS --> EX --> CH --> EM --> VDB
    EM --> EMB
    API --> RT
    RT --> VDB --> RR --> GE --> LLM
```

### Component responsibilities

| Component | Responsibility | Current state |
|---|---|---|
| FastAPI | HTTP API and request handling | Implemented |
| Knowledge Base service | Create and list knowledge bases | Implemented |
| Document service | Upload and manage document records | Implemented |
| Local file storage | Store original uploaded files | Implemented |
| Text extraction | Extract text from PDF and TXT | Implemented |
| Chunking service | Split text into retrievable passages | Planned |
| Embedding service | Convert text into vectors | Planned |
| ChromaDB | Persist and query vector representations | Planned |
| Retriever and reranker | Find and rank relevant passages | Planned |
| Model adapter | Run local language-model inference | Planned |
| Next.js frontend | User-facing application | Planned |

## Technology

The stack is selected to keep the initial development workflow lightweight while preserving room for more advanced retrieval and deployment.

### Current backend

| Technology | Purpose | Why it is here |
|---|---|---|
| Python 3.13 | Backend language | AI ecosystem and developer productivity |
| FastAPI | REST API | Typed interfaces and asynchronous support |
| Pydantic v2 | Data validation | Explicit request and response contracts |
| SQLAlchemy 2 | ORM | Structured relational persistence |
| Alembic | Database migrations | Versioned schema changes |
| SQLite | Metadata database | Simple local persistence |
| pypdf | PDF text extraction | Local document processing |
| Pytest + HTTPX | Automated tests | Repeatable API and service tests |
| Ruff | Linting and formatting | Consistent code quality |

### Planned retrieval and model stack

| Technology | Intended role | Rationale |
|---|---|---|
| `BAAI/bge-small-en-v1.5` | Embeddings | Compact English embedding model |
| ChromaDB | Vector database | Embedded persistent vector storage |
| Cross-encoder | Reranking | Improve ordering of retrieved candidates |
| `Qwen/Qwen3-8B-MLX-4bit` | Language model | Local inference on Apple Silicon |
| MLX-LM | Inference runtime | Apple Silicon model execution |

### Planned frontend

| Technology | Intended role |
|---|---|
| Next.js | Application framework |
| React | UI component model |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| shadcn/ui | Interface components |

### Why these choices?

- **FastAPI over a minimal Flask API:** typed request/response models, dependency injection, and API documentation are useful foundations for a multi-service application.
- **SQLAlchemy over ad hoc SQL throughout:** relationships and persistence logic remain organized as the data model grows.
- **SQLite initially:** no separate database server is required during local development. A server database can be introduced when deployment requirements justify it.
- **ChromaDB rather than building a vector store:** the project can focus on retrieval design and evaluation instead of implementing vector indexing from scratch.
- **MLX-LM for local Apple Silicon inference:** supports the local-first development goal. A separate inference adapter will be needed for Linux or other deployment environments.
- **Next.js rather than a prototype-only UI:** the target is a complete application experience.

**Explicit non-goals for the current development setup:** Docker, Ollama, and mandatory paid inference APIs.

## Development status

The project is being developed incrementally. The status below separates implemented functionality from the intended end state.

| Capability | Status |
|---|---|
| FastAPI application and health endpoint | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| SQLite, SQLAlchemy, Alembic | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| Knowledge Base create/list APIs | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| PDF/TXT upload and local storage | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| PDF/TXT text extraction | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| Ingestion status and error handling | <img src="https://img.shields.io/badge/Implemented-16A34A?style=flat-square" alt="Implemented"> |
| Text chunking | <img src="https://img.shields.io/badge/Next-2563EB?style=flat-square" alt="Next"> |
| Embeddings and vector indexing | <img src="https://img.shields.io/badge/Planned-64748B?style=flat-square" alt="Planned"> |
| Hybrid retrieval and reranking | <img src="https://img.shields.io/badge/Planned-64748B?style=flat-square" alt="Planned"> |
| Local LLM and grounded chat | <img src="https://img.shields.io/badge/Planned-64748B?style=flat-square" alt="Planned"> |
| Frontend, authentication, evaluation | <img src="https://img.shields.io/badge/Planned-64748B?style=flat-square" alt="Planned"> |

### Last recorded verification

- Alembic migration: `0002 (head)`
- Ruff: all checks passed
- Pytest: 11 tests passed
- Real PDF ingestion: completed successfully
- Extracted text: retrieved and inspected through the API

These are development checks from the last recorded run, not a claim of production readiness.

## Roadmap

The roadmap is organized around working milestones. Each phase should deliver a testable increment.

```mermaid
flowchart TD
    P0["0 · Repository foundation"] --> P1["1 · Backend and metadata"]
    P1 --> P2["2 · Document ingestion"]
    P2 --> P3["3 · Text processing and chunking"]
    P3 --> P4["4 · Embedding infrastructure"]
    P4 --> P5["5 · Vector indexing"]
    P5 --> P6["6 · Retrieval engine"]
    P6 --> P7["7 · Hybrid retrieval and reranking"]
    P7 --> P8["8 · Local model inference"]
    P8 --> P9["9 · RAG orchestration and citations"]
    P9 --> P10["10 · Frontend application"]
    P10 --> P11["11 · Security and access control"]
    P11 --> P12["12 · Evaluation and observability"]
    P12 --> P13["13 · Deployment and hardening"]

    classDef done fill:#DCFCE7,stroke:#16A34A,color:#14532D
    classDef next fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A
    classDef future fill:#F1F5F9,stroke:#94A3B8,color:#334155
    class P0,P1,P2 done
    class P3 next
    class P4,P5,P6,P7,P8,P9,P10,P11,P12,P13 future
```

| Phase | Deliverable | Status |
|---|---|---|
| 0 | Repository and engineering foundation | Complete |
| 1 | Backend and metadata foundation | Complete |
| 2 | Document upload and extraction | Complete |
| 3 | Text normalization and chunking | Next |
| 4 | Embedding infrastructure | Planned |
| 5 | Vector indexing | Planned |
| 6 | Retrieval engine | Planned |
| 7 | Hybrid retrieval and reranking | Planned |
| 8 | Local model inference | Planned |
| 9 | RAG orchestration, chat, citations | Planned |
| 10 | Frontend application | Planned |
| 11 | Security and access control | Planned |
| 12 | Evaluation and observability | Planned |
| 13 | Deployment and production hardening | Planned |

## API overview

All versioned endpoints use the `/api/v1` prefix.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | API welcome response |
| `GET` | `/health` | Health check |
| `POST` | `/api/v1/knowledge-bases` | Create a knowledge base |
| `GET` | `/api/v1/knowledge-bases` | List knowledge bases |
| `POST` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload a document |
| `POST` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Extract document text |
| `GET` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

Future API groups are expected for chunks, retrieval, chat, model configuration, and evaluation.

## Getting started

### Requirements

- macOS or a compatible Python environment
- Python 3.13
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
```

### 2. Create a virtual environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### 3. Configure the environment

```bash
cp .env.example .env
```

The root `.env.example` currently contains:

```dotenv
OPENRAG_APP_NAME=OpenRAG
OPENRAG_APP_VERSION=0.1.0
OPENRAG_ENVIRONMENT=development
OPENRAG_DEBUG=true
OPENRAG_API_V1_PREFIX=/api/v1
OPENRAG_DATABASE_URL=sqlite:///./openrag.db
```

### 4. Install the backend

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### 5. Apply database migrations

```bash
python -m alembic -c alembic.ini upgrade head
```

### 6. Start the API

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API is available at:

- API root: `http://127.0.0.1:8000`
- Health: `http://127.0.0.1:8000/health`
- Interactive API docs: `http://127.0.0.1:8000/docs`

### 7. Run quality checks

From the `backend/` directory:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

## Evaluation strategy

A useful RAG system must be evaluated on retrieval quality, answer quality, and operational performance—not fluency alone.

| Area | Metric | What it tells us |
|---|---|---|
| Retrieval | Recall@K | Whether relevant passages are retrieved |
| Retrieval | Precision@K | How many retrieved passages are relevant |
| Retrieval | MRR | How early the first relevant passage appears |
| Retrieval | nDCG@K | How well results are ranked by relevance |
| Generation | Faithfulness | Whether the answer is supported by context |
| Generation | Answer relevance | Whether the answer addresses the question |
| Context | Context precision/recall | Whether the selected evidence is useful and sufficient |
| Operations | Latency and throughput | How efficiently the pipeline runs |

These metrics are planned; no benchmark results are claimed yet.

## Engineering principles

1. **Modularity over coupling** — model providers and storage engines should be replaceable.
2. **Evidence over guesswork** — answers should be grounded in retrieved passages.
3. **Measurement over intuition** — retrieval and generation quality should be tested.
4. **Local control over hidden dependencies** — the development workflow should not require paid AI APIs.
5. **Incremental delivery over premature complexity** — build and verify each phase before adding the next.
6. **Honest project status** — implemented functionality and planned capabilities must remain clearly distinguished.

## Security and data handling

The current implementation validates supported upload types and file sizes, uses server-generated storage filenames, stores original files on the local filesystem, and keeps document metadata in SQLite.

The security roadmap includes authentication, ownership and access control, stronger upload hardening, resource limits, secure configuration, prompt-injection-aware context handling, and privacy-conscious logging.

Local storage is a development architecture choice, not a complete security guarantee.

## Contributing

Issues, bug reports, architectural feedback, and contributions are welcome.

Before submitting a substantial change:

1. Open an issue to discuss the problem or proposed design.
2. Keep changes focused and preserve service boundaries.
3. Add or update tests where behavior changes.
4. Run Pytest and Ruff.
5. Update documentation when interfaces or behavior change.

## Project status and license

OpenRAG is under active development. The backend foundation and initial document ingestion workflow are implemented; chunking, embeddings, retrieval, model inference, and the frontend are planned.

**License: not yet selected.** Until a license is added to the repository, do not assume that the code is available for unrestricted reuse.

---

<div align="center">

**OpenRAG** · Your documents. Your knowledge. Your retrieval pipeline.

Built incrementally, with transparent engineering and evidence-grounded AI as the goal.

[GitHub Repository](https://github.com/Er-Devanshu/openrag) · [Report an Issue](https://github.com/Er-Devanshu/openrag/issues)

</div>
