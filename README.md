 <div align="center">

# ◈ OpenRAG

### The open, local-first foundation for intelligent knowledge retrieval.

**Turn private documents into searchable knowledge. Build grounded AI experiences. Keep control of your data.**

<p>
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=700&lines=Ingest+documents.+Extract+knowledge.;Retrieve+relevant+context.+Generate+grounded+answers.;Local-first+AI.+Transparent+architecture.+Open+source." alt="OpenRAG animated tagline" />
</p>

<p>
  <a href="https://github.com/Er-Devanshu/openrag">
    <img src="https://img.shields.io/badge/Project-OpenRAG-0F172A?style=for-the-badge&logo=github&logoColor=white" alt="OpenRAG" />
  </a>
  <img src="https://img.shields.io/badge/Status-Active%20Development-0EA5E9?style=for-the-badge" alt="Active development" />
  <img src="https://img.shields.io/badge/Architecture-Local--First-14B8A6?style=for-the-badge" alt="Local first" />
  <img src="https://img.shields.io/badge/License-TBD-64748B?style=for-the-badge" alt="License to be selected" />
</p>

<p>
  <a href="#-vision">Vision</a> ·
  <a href="#-architecture">Architecture</a> ·
  <a href="#-technology-decisions">Technology</a> ·
  <a href="#-development-roadmap">Roadmap</a> ·
  <a href="#-getting-started">Get Started</a>
</p>

</div>

---

## 01 / The idea

Most AI assistants are only as useful as the information they can access.

But your knowledge is scattered across PDFs, notes, reports, technical documentation, and internal files. General-purpose language models do not automatically know what is inside those documents—and sending private information to an external service is not always desirable.

**OpenRAG is being built to bridge that gap.**

It is an open-source Retrieval-Augmented Generation platform designed to ingest documents, organize their contents, retrieve relevant evidence, and use that evidence to generate context-aware answers.

The objective is not simply to build another chatbot.

It is to build the knowledge infrastructure behind one.

### The problem → the engineering response

| The problem | OpenRAG's intended response |
|---|---|
| Knowledge is trapped in documents | Document ingestion and text extraction |
| Large documents are difficult to search | Semantic chunking and embeddings |
| Keyword search misses meaning | Semantic and hybrid retrieval |
| Similarity search can return weak results | Reranking and relevance evaluation |
| LLMs can produce unsupported answers | Context-grounded generation and citations |
| External AI services introduce dependencies | Local inference architecture |
| RAG systems are difficult to inspect | Explicit pipelines, metadata, and observability |

> **Core principle:** retrieve evidence first, generate an answer second.

---

## 02 / Product vision

<div align="center">

### From raw files to grounded intelligence

</div>

```mermaid
flowchart LR
    A["📁 Documents"] --> B["⚙️ Ingestion"]
    B --> C["🧩 Processing"]
    C --> D["🔢 Embeddings"]
    D --> E[("🗄️ Knowledge Index")]
    F["💬 User Question"] --> G["🔎 Retrieval"]
    E --> G
    G --> H["🎯 Reranking"]
    H --> I["🧠 Context Assembly"]
    I --> J["🤖 Local LLM"]
    J --> K["📚 Answer + Citations"]

    classDef source fill:#172554,stroke:#3B82F6,color:#DBEAFE
    classDef process fill:#164E63,stroke:#06B6D4,color:#CFFAFE
    classDef storage fill:#312E81,stroke:#818CF8,color:#E0E7FF
    classDef output fill:#14532D,stroke:#22C55E,color:#DCFCE7

    class A,F source
    class B,C,D,G,H,I process
    class E storage
    class J,K output
```

### What the completed platform is intended to provide

- **Knowledge bases:** organize documents into isolated collections.
- **Document ingestion:** upload and process supported file types.
- **Text processing:** extract, clean, and segment document content.
- **Embedding generation:** represent text as vectors.
- **Vector indexing:** persist searchable representations.
- **Hybrid retrieval:** combine lexical and semantic signals.
- **Reranking:** improve the relevance of retrieved passages.
- **Grounded generation:** answer using retrieved context.
- **Source citations:** expose the evidence behind answers.
- **Evaluation:** measure retrieval and answer quality.
- **Local-first execution:** keep the core development workflow independent of paid AI APIs.

These are product goals, not a claim that every feature is already implemented.

---

## 03 / Architecture

OpenRAG is being developed as a modular application. Each subsystem has a defined responsibility so that ingestion, retrieval, model inference, persistence, and the user interface can evolve independently.

### System architecture

```mermaid
flowchart TB
    USER["👤 User"]

    subgraph FRONTEND["Presentation Layer"]
        WEB["Next.js Application"]
        UI["Knowledge Bases · Documents · Chat"]
    end

    subgraph API["Application Layer"]
        FASTAPI["FastAPI"]
        ROUTES["Versioned REST API"]
        AUTH["Authentication (planned)"]
        KB["Knowledge Base Service"]
        DOC["Document Service"]
    end

    subgraph PIPELINE["RAG Pipeline"]
        EXTRACT["Text Extraction"]
        CLEAN["Text Normalization"]
        CHUNK["Chunking"]
        EMBED["Embedding Service"]
        INDEX["Indexing"]
        RETRIEVE["Retriever"]
        RERANK["Reranker"]
        PROMPT["Context & Prompt Assembly"]
        GENERATE["Generation"]
    end

    subgraph DATA["Persistence Layer"]
        SQL[("SQLite / Metadata")]
        FILES[("Local File Storage")]
        VECTOR[("ChromaDB / Vector Store")]
    end

    subgraph MODELS["Model Layer"]
        EMB["Embedding Model"]
        LLM["Local Language Model"]
    end

    USER --> WEB
    WEB --> UI
    UI --> FASTAPI
    FASTAPI --> ROUTES
    ROUTES --> KB
    ROUTES --> DOC
    KB --> SQL
    DOC --> FILES
    DOC --> EXTRACT
    EXTRACT --> CLEAN --> CHUNK --> EMBED --> INDEX
    EMBED --> EMB
    INDEX --> VECTOR
    ROUTES --> RETRIEVE
    RETRIEVE --> VECTOR
    RETRIEVE --> RERANK --> PROMPT --> GENERATE
    GENERATE --> LLM
    GENERATE --> ROUTES
```

### Architectural boundaries

| Layer | Responsibility |
|---|---|
| Frontend | User interaction, knowledge-base management, document workflows, chat |
| API | Request validation, routing, application orchestration |
| Services | Business logic and document lifecycle management |
| RAG pipeline | Extraction, chunking, embeddings, retrieval, reranking, generation |
| Metadata storage | Document records, knowledge-base metadata, processing state |
| File storage | Original uploaded files |
| Vector storage | Embeddings and searchable chunk metadata |
| Model adapters | Embedding and language-model integration |

### Document ingestion lifecycle

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Processing: Start ingestion
    Processing --> Completed: Extraction successful
    Processing --> Failed: Processing error
    Failed --> Processing: Retry
    Completed --> [*]
```

### Ingestion pipeline

```mermaid
flowchart TD
    A["Upload PDF / TXT"] --> B["Validate file"]
    B --> C["Persist original file"]
    C --> D["Create document record"]
    D --> E["Extract text"]
    E --> F{"Text available?"}
    F -->|No| G["Mark failed"]
    F -->|Yes| H["Normalize text"]
    H --> I["Split into chunks"]
    I --> J["Generate embeddings"]
    J --> K["Persist vector index"]
    K --> L["Mark completed"]
```

### Query and retrieval pipeline

```mermaid
flowchart TD
    A["User question"] --> B["Query preprocessing"]
    B --> C["Retrieve candidate chunks"]
    C --> D["Lexical + semantic signals"]
    D --> E["Candidate fusion"]
    E --> F["Reranking"]
    F --> G["Select relevant context"]
    G --> H["Build grounded prompt"]
    H --> I["Generate response"]
    I --> J["Attach source references"]
    J --> K["Return answer"]
```

---

## 04 / Technology decisions

The technology stack is selected around maintainability, modularity, local development, and the ability to replace individual components without redesigning the entire platform.

### Backend

| Technology | Role | Why it is used |
|---|---|---|
| Python 3.13 | Core language | Strong AI/ML ecosystem |
| FastAPI | API framework | Typed interfaces and asynchronous support |
| Pydantic v2 | Validation | Explicit request and response contracts |
| SQLAlchemy 2 | ORM | Structured persistence and relationships |
| Alembic | Migrations | Version-controlled database schema |
| SQLite | Initial metadata database | Simple local persistence |
| Pytest | Testing | Repeatable automated verification |
| Ruff | Linting and formatting | Consistent code quality |
| pypdf | PDF extraction | Local PDF text extraction |

### Frontend — planned

| Technology | Role |
|---|---|
| Next.js | Application framework |
| React | Component architecture |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| shadcn/ui | Interface components |

### Retrieval and model stack — planned

| Technology | Role | Selection rationale |
|---|---|---|
| `BAAI/bge-small-en-v1.5` | Embeddings | Compact English embedding model |
| ChromaDB | Vector storage | Embedded persistent vector database |
| Cross-encoder | Reranking | More precise relevance scoring |
| `Qwen/Qwen3-8B-MLX-4bit` | Language model | Local model execution on Apple Silicon |
| MLX-LM | Inference runtime | Apple Silicon-oriented model execution |

### Why these choices?

**FastAPI instead of Flask**

OpenRAG needs typed request contracts, API documentation, dependency injection, and a clear service interface. FastAPI provides these capabilities directly.

**SQLAlchemy instead of handwritten SQL everywhere**

The project needs relationships between knowledge bases, documents, and future processing entities. An ORM provides a consistent persistence abstraction while still allowing explicit SQL when needed.

**SQLite initially instead of PostgreSQL**

The first objective is to build and verify the complete local workflow. SQLite removes infrastructure overhead during early development. A future deployment can introduce a server database where the operational requirements justify it.

**ChromaDB instead of building a vector database**

The project should focus on retrieval architecture and evaluation rather than reinventing vector indexing and persistence.

**Local inference instead of depending on hosted APIs**

The goal is to make private, local-first workflows possible, reduce external service dependencies, and understand the model execution layer directly.

**Next.js instead of a prototype-only interface**

The intended result is a complete application experience, not just a demonstration interface.

### What OpenRAG deliberately avoids

- No Docker requirement in the current development workflow.
- No Ollama dependency.
- No mandatory paid model API.
- No storing uploaded document binaries in the metadata database.
- No treating similarity search alone as a complete RAG solution.
- No claiming that planned components are already operational.

---

## 05 / Development roadmap

The project is being built in phases. Each phase should leave behind a testable, working increment rather than a collection of disconnected components.

<details open>
<summary><strong>Phase 0 — Repository and engineering foundation</strong> · Completed</summary>

- [x] Repository structure
- [x] Python virtual environment
- [x] Backend package configuration
- [x] Environment configuration
- [x] Git ignore rules
- [x] FastAPI application foundation
- [x] Health endpoint
- [x] Ruff and Pytest configuration

</details>

<details open>
<summary><strong>Phase 1 — Backend and metadata foundation</strong> · Completed</summary>

- [x] SQLAlchemy setup
- [x] SQLite configuration
- [x] Knowledge Base model
- [x] Document model
- [x] Database session management
- [x] Alembic configuration
- [x] Initial database migration
- [x] Knowledge Base create and list APIs
- [x] API tests

</details>

<details open>
<summary><strong>Phase 2 — Document upload and extraction</strong> · Completed</summary>

- [x] PDF and TXT upload
- [x] File type validation
- [x] 10 MB upload limit
- [x] Unique stored filenames
- [x] Local filesystem storage
- [x] Document-to-Knowledge-Base association
- [x] PDF text extraction
- [x] TXT text extraction
- [x] Processing status tracking
- [x] Extraction error handling
- [x] Extracted-text endpoint
- [x] Database migration for extracted content
- [x] Automated tests
- [x] Real PDF ingestion verified

</details>

<details>
<summary><strong>Phase 3 — Text processing and chunking</strong> · Planned</summary>

- [ ] Text normalization
- [ ] Header and paragraph-aware splitting
- [ ] Configurable chunk size
- [ ] Configurable chunk overlap
- [ ] Chunk metadata
- [ ] Page and source tracking
- [ ] Chunk persistence
- [ ] Chunking unit tests

</details>

<details>
<summary><strong>Phase 4 — Embedding infrastructure</strong> · Planned</summary>

- [ ] Embedding service interface
- [ ] BGE model integration
- [ ] Batch embedding
- [ ] Embedding dimension validation
- [ ] Model configuration
- [ ] Embedding tests

</details>

<details>
<summary><strong>Phase 5 — Vector indexing</strong> · Planned</summary>

- [ ] ChromaDB integration
- [ ] Persistent collections
- [ ] Knowledge-base isolation
- [ ] Chunk-to-vector mapping
- [ ] Index creation and updates
- [ ] Document deletion and re-indexing
- [ ] Index consistency tests

</details>

<details>
<summary><strong>Phase 6 — Retrieval engine</strong> · Planned</summary>

- [ ] Semantic search
- [ ] Metadata filtering
- [ ] Top-K configuration
- [ ] Similarity score handling
- [ ] Retrieval result schema
- [ ] Retrieval evaluation dataset

</details>

<details>
<summary><strong>Phase 7 — Hybrid retrieval and reranking</strong> · Planned</summary>

- [ ] Lexical retrieval
- [ ] Semantic retrieval
- [ ] Candidate fusion
- [ ] Cross-encoder reranking
- [ ] Context selection
- [ ] Retrieval quality comparison

</details>

<details>
<summary><strong>Phase 8 — Local model inference</strong> · Planned</summary>

- [ ] MLX-LM integration
- [ ] Model loading configuration
- [ ] Inference adapter
- [ ] Prompt construction
- [ ] Generation parameters
- [ ] Error and timeout handling
- [ ] Model response tests

</details>

<details>
<summary><strong>Phase 9 — RAG orchestration and chat</strong> · Planned</summary>

- [ ] End-to-end RAG service
- [ ] Context assembly
- [ ] Citation mapping
- [ ] Conversation management
- [ ] Streaming responses
- [ ] Grounding and refusal behavior
- [ ] End-to-end tests

</details>

<details>
<summary><strong>Phase 10 — Frontend application</strong> · Planned</summary>

- [ ] Next.js application setup
- [ ] Application layout and navigation
- [ ] Knowledge-base dashboard
- [ ] Document upload interface
- [ ] Document processing status
- [ ] Chat interface
- [ ] Streaming answer display
- [ ] Source citation viewer
- [ ] Error and empty states
- [ ] Responsive design

</details>

<details>
<summary><strong>Phase 11 — Security and access control</strong> · Planned</summary>

- [ ] Authentication
- [ ] User-level ownership
- [ ] Knowledge-base access control
- [ ] Upload hardening
- [ ] Input validation
- [ ] Resource limits
- [ ] Secure configuration handling

</details>

<details>
<summary><strong>Phase 12 — Evaluation and observability</strong> · Planned</summary>

- [ ] Retrieval evaluation dataset
- [ ] Recall@K
- [ ] Precision@K
- [ ] Mean Reciprocal Rank
- [ ] nDCG@K
- [ ] Answer relevance
- [ ] Faithfulness
- [ ] Context precision and recall
- [ ] Latency tracking
- [ ] Structured logging
- [ ] Pipeline diagnostics

</details>

<details>
<summary><strong>Phase 13 — Deployment and production hardening</strong> · Planned</summary>

- [ ] Deployment architecture
- [ ] Linux-compatible inference adapter
- [ ] Production database configuration
- [ ] Background ingestion workers
- [ ] CI pipeline
- [ ] Deployment documentation
- [ ] Monitoring and operational health
- [ ] Backup and recovery strategy
- [ ] Performance testing
- [ ] Security review

</details>

---

## 06 / Current implementation status

This section distinguishes working functionality from future architecture.

### Implemented today

| Capability | Status |
|---|---|
| FastAPI application | Implemented |
| Health endpoint | Implemented |
| SQLite database | Implemented |
| SQLAlchemy models | Implemented |
| Alembic migrations | Implemented |
| Knowledge Base APIs | Implemented |
| PDF/TXT upload | Implemented |
| Local file storage | Implemented |
| PDF/TXT text extraction | Implemented |
| Ingestion status management | Implemented |
| Extracted-text retrieval endpoint | Implemented |
| Automated backend tests | Implemented |

### Not yet implemented

| Capability | Status |
|---|---|
| Chunking | Planned |
| Embedding generation | Planned |
| ChromaDB indexing | Planned |
| Hybrid retrieval | Planned |
| Reranking | Planned |
| Local LLM integration | Planned |
| Grounded chat and citations | Planned |
| Frontend | Planned |
| Authentication | Planned |
| Evaluation dashboard | Planned |

### Current verification

- Database migration reached `0002 (head)`.
- Ruff check passed.
- Pytest: **11 tests passed** at the last recorded verification.
- Real PDF ingestion completed successfully.
- Extracted text was retrieved through the API and inspected.

These are development verification results, not a claim of production readiness.

---

## 07 / API overview

The backend exposes a versioned API under `/api/v1`.

### Currently implemented endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome response |
| GET | `/health` | Health check |
| POST | `/api/v1/knowledge-bases` | Create a knowledge base |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload a document |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Extract document text |
| GET | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

### Planned API groups

| API group | Intended responsibility |
|---|---|
| `/knowledge-bases` | Knowledge-base lifecycle |
| `/documents` | Document management |
| `/chunks` | Chunk inspection and management |
| `/retrieval` | Search and retrieval |
| `/chat` | RAG conversations |
| `/models` | Model configuration |
| `/evaluations` | Evaluation runs and metrics |

---

## 08 / Data model direction

The metadata model will evolve with the pipeline.

```mermaid
erDiagram
    KNOWLEDGE_BASE ||--o{ DOCUMENT : contains
    DOCUMENT ||--o{ CHUNK : produces
    CHUNK ||--o| VECTOR_RECORD : indexed_as
    KNOWLEDGE_BASE ||--o{ CONVERSATION : owns
    CONVERSATION ||--o{ MESSAGE : contains
    MESSAGE ||--o{ CITATION : references
    DOCUMENT ||--o{ CITATION : cited_by

    KNOWLEDGE_BASE {
        string id PK
        string name
        string description
        datetime created_at
    }

    DOCUMENT {
        string id PK
        string knowledge_base_id FK
        string filename
        string stored_filename
        string status
        text extracted_text
        text error_message
    }

    CHUNK {
        string id PK
        string document_id FK
        integer chunk_index
        text content
        json metadata
    }

    VECTOR_RECORD {
        string id PK
        string chunk_id FK
        string collection_name
    }

    CONVERSATION {
        string id PK
        string knowledge_base_id FK
        datetime created_at
    }

    MESSAGE {
        string id PK
        string conversation_id FK
        string role
        text content
    }

    CITATION {
        string id PK
        string message_id FK
        string document_id FK
        string chunk_id
    }
```

The diagram represents the intended data model. Only the Knowledge Base and Document foundations are currently implemented.

---

## 09 / Evaluation philosophy

A RAG system should not be judged only by whether it produces fluent answers.

It should be measured on whether it retrieves the right evidence and uses that evidence correctly.

### Retrieval quality

| Metric | What it measures |
|---|---|
| Recall@K | Whether relevant passages appear in the top K results |
| Precision@K | How many retrieved passages are relevant |
| MRR | How highly the first relevant result is ranked |
| nDCG@K | Quality of ranking with graded relevance |

### Generation quality

| Metric | What it measures |
|---|---|
| Faithfulness | Whether the answer is supported by its context |
| Answer relevance | Whether the response addresses the question |
| Context precision | Whether retrieved context is useful |
| Context recall | Whether the required evidence was retrieved |

### Operational performance

- Ingestion duration
- Embedding throughput
- Retrieval latency
- Reranking latency
- Time to first generated token
- End-to-end response latency
- Memory consumption

Evaluation will be introduced alongside the retrieval and generation pipeline, rather than treating quality as an afterthought.

---

## 10 / Local-first development environment

OpenRAG is being developed on Apple Silicon.

| Resource | Development environment |
|---|---|
| Machine | Apple Silicon M4 Max |
| Memory | 32 GB |
| Storage | 1 TB |
| Operating system | macOS |
| Python | 3.13 |
| JavaScript runtime | Node.js 22 |
| Package manager | npm |

The selected MLX model runtime is intended for Apple Silicon development. A future deployment architecture will require a separate inference adapter for compatible Linux or GPU environments.

### Design goals

1. Run the core development workflow locally.
2. Avoid mandatory paid inference APIs.
3. Keep original files outside the metadata database.
4. Keep model integration behind replaceable interfaces.
5. Separate metadata persistence from vector indexing.
6. Make the pipeline testable at each stage.

---

## 11 / Getting started

### Prerequisites

- macOS or another supported Python environment
- Python 3.13
- Git
- A terminal

### Clone the repository

```bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
```

### Create and activate the virtual environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### Install the backend

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Configure environment variables

From the repository root:

```bash
cp .env.example .env
```

The current example configuration:

```dotenv
OPENRAG_APP_NAME=OpenRAG
OPENRAG_APP_VERSION=0.1.0
OPENRAG_ENVIRONMENT=development
OPENRAG_DEBUG=true
OPENRAG_API_V1_PREFIX=/api/v1
OPENRAG_DATABASE_URL=sqlite:///./openrag.db
```

### Apply database migrations

From `backend/`:

```bash
python -m alembic -c alembic.ini upgrade head
```

### Run the backend

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API is available at:

- API: `http://127.0.0.1:8000`
- Health: `http://127.0.0.1:8000/health`
- API documentation: `http://127.0.0.1:8000/docs`

### Run tests and linting

From `backend/`:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

---

## 12 / Engineering principles

OpenRAG is guided by a few engineering principles.

**Modularity over coupling**

The embedding provider, vector store, and LLM should be replaceable without rewriting the application.

**Evidence over confident guessing**

Answers should be grounded in retrieved context, with source references where possible.

**Measurability over intuition**

Retrieval and generation quality should be evaluated using explicit metrics and repeatable datasets.

**Local control over hidden dependencies**

The core development experience should not require a paid external AI service.

**Incremental delivery over premature complexity**

Each phase should produce a working, testable component.

**Transparent status over marketing claims**

The README and documentation should distinguish implemented capabilities from planned capabilities.

---

## 13 / Security and data handling

The current development implementation uses local file storage and SQLite metadata persistence.

The intended security work includes:

- File type and size validation.
- Server-generated storage filenames.
- Knowledge-base ownership and isolation.
- Authentication and authorization.
- Safe handling of untrusted document contents.
- Resource limits for ingestion and inference.
- Secure management of environment configuration.
- Protection against prompt injection in retrieved document content.
- Logging that avoids exposing sensitive document contents.

Security hardening remains part of the roadmap. Local storage alone should not be interpreted as a complete security model.

---

## 14 / Future direction

The longer-term goal is to evolve OpenRAG from a local RAG implementation into a modular knowledge platform.

Potential future capabilities include:

- Multiple document formats.
- Advanced parsing and layout-aware extraction.
- Configurable chunking strategies.
- Hybrid search and query expansion.
- Multiple embedding providers.
- Replaceable local and remote inference adapters.
- Streaming chat with citations.
- Conversation memory.
- Evaluation and observability dashboards.
- Multi-user access control.
- Background ingestion workers.
- Deployment profiles for local and cloud environments.

These enhancements will be prioritized based on engineering value and measured system performance.

---

## 15 / Contributing

Contributions, bug reports, design discussions, and architectural feedback are welcome.

A useful contribution should:

1. Address a clearly defined problem.
2. Preserve the modular architecture.
3. Include tests where appropriate.
4. Pass Ruff checks.
5. Include documentation for new behavior.
6. Avoid introducing unnecessary infrastructure dependencies.

Please open an issue before making substantial architectural changes.

---

## 16 / Project status and license

OpenRAG is under active development.

The project is being developed incrementally, with the backend foundation and initial document ingestion workflow implemented. The retrieval, embedding, model inference, and frontend components remain on the roadmap.

**License:** To be selected before the first formal public release. Until then, do not assume that the repository is licensed for unrestricted reuse.

---

<div align="center">

### ◈ OpenRAG

**Your documents. Your knowledge. Your retrieval pipeline.**

Built in the open, one engineering milestone at a time.

[Repository](https://github.com/Er-Devanshu/openrag) · [Issues](https://github.com/Er-Devanshu/openrag/issues)

<sub>Designed for transparency, modularity, and locally controlled AI workflows.</sub>

</div>