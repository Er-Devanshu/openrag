# OpenRAG

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&pause=1000&color=36BCF7&center=true&vCenter=true&width=900&lines=Building+an+Open-Source+RAG+Platform;Local+AI+%7C+Hybrid+Retrieval+%7C+Grounded+Answers;From+Documents+to+Intelligent+Knowledge" alt="OpenRAG animated introduction" />

<br/>

**An open-source, modular, local-first Retrieval-Augmented Generation platform.**

*Turning unstructured documents into searchable, contextual, and trustworthy knowledge.*

<br/>

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Frontend-Next.js-black?logo=next.js)](https://nextjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-Planned-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Local AI](https://img.shields.io/badge/AI-Local--First-8A2BE2)]()
[![Development](https://img.shields.io/badge/Status-Active%20Development-orange)]()
[![GitHub](https://img.shields.io/github/stars/Er-Devanshu/openrag?style=social)](https://github.com/Er-Devanshu/openrag)

<br/>

[Overview](#-what-is-openrag) ·
[Architecture](#-system-architecture) ·
[Technology](#-technology-stack) ·
[Roadmap](#-development-roadmap) ·
[Getting Started](#-getting-started)

</div>

---

> **Development status:** OpenRAG is under active development. The backend foundation, knowledge-base management, document upload, local storage, and PDF/TXT text extraction are implemented. The remaining RAG capabilities are being developed incrementally.

---

# 1. What Is OpenRAG?

OpenRAG is an engineering project focused on building a complete, modular, open-source Retrieval-Augmented Generation platform.

It is designed to take information trapped inside documents and make that information accessible through intelligent retrieval and context-grounded language-model responses.

Traditional language models generate answers using knowledge learned during training and information supplied in their prompts. However, they do not automatically know the contents of an organization's private documents, internal reports, technical manuals, research papers, or knowledge repositories.

RAG addresses this limitation by connecting a language model to an external knowledge source.

OpenRAG aims to implement that architecture as a complete application rather than just a demonstration of embedding generation and similarity search.

### The core idea

```text
             UNSTRUCTURED KNOWLEDGE
                       |
                       v
             +-------------------+
             |  PDF / TXT / Docs |
             +-------------------+
                       |
                       v
             +-------------------+
             | Document Ingestion|
             +-------------------+
                       |
                       v
             +-------------------+
             | Text Processing   |
             +-------------------+
                       |
                       v
             +-------------------+
             | Chunking          |
             +-------------------+
                       |
                       v
             +-------------------+
             | Embeddings        |
             +-------------------+
                       |
                       v
             +-------------------+
             | Vector Index      |
             +-------------------+
                       |
                       v
                 USER QUERY
                       |
                       v
             +-------------------+
             | Retrieval         |
             +-------------------+
                       |
                       v
             +-------------------+
             | Reranking         |
             +-------------------+
                       |
                       v
             +-------------------+
             | Local LLM         |
             +-------------------+
                       |
                       v
             +-------------------+
             | Grounded Answer   |
             | + Source Citations|
             +-------------------+
```

The intended outcome is simple:

**Ask questions. Retrieve relevant knowledge. Generate answers grounded in actual source material.**

---

# 2. Why Am I Building OpenRAG?

RAG is often presented as a straightforward combination of document loaders, embedding models, vector databases, and LLMs.

But building a useful RAG application requires much more than connecting these components.

A reliable application must address several engineering problems.

### 2.1 The problems with basic RAG implementations

| Problem | Why it matters | OpenRAG's intended approach |
|---|---|---|
| Poor document extraction | Incorrect text leads to poor retrieval | Validated document ingestion and extraction |
| Arbitrary chunking | Relevant context may be fragmented | Configurable, structure-aware chunking |
| Weak retrieval | Similarity alone may miss useful results | Semantic, keyword, and hybrid retrieval |
| Irrelevant results | Retrieved chunks may not answer the query | Dedicated reranking layer |
| Hallucinations | LLMs can generate unsupported claims | Context-grounded generation and citations |
| Poor traceability | Users cannot verify answers | Source and chunk attribution |
| Vendor dependency | Paid APIs can create cost and availability constraints | Local-first inference architecture |
| Weak evaluation | A fluent answer is not necessarily a correct answer | Retrieval and generation evaluation |
| Poor maintainability | Tightly coupled components are difficult to replace | Modular services and adapters |
| Operational complexity | Real applications need monitoring and failure handling | Structured lifecycle and observability |

### 2.2 What OpenRAG aims to demonstrate

The project is intended to demonstrate the engineering behind a complete RAG system:

- Designing a document ingestion pipeline.
- Managing knowledge bases and document lifecycles.
- Building configurable chunking strategies.
- Generating and managing embeddings.
- Implementing dense and sparse retrieval.
- Combining retrieval strategies.
- Applying reranking.
- Integrating locally hosted language models.
- Generating context-grounded responses.
- Providing source citations.
- Evaluating retrieval quality.
- Building APIs and a user-facing application.
- Managing persistence, migrations, testing, and deployment.

### 2.3 Why build instead of using an existing RAG framework?

Frameworks such as LangChain and LlamaIndex are useful, but OpenRAG is intended to provide deeper understanding and control over the underlying engineering.

| Consideration | Framework-first approach | OpenRAG approach |
|---|---|---|
| Abstraction | Many operations are framework-managed | Important pipeline components are implemented as explicit services |
| Retrieval | Often configured through existing abstractions | Retrieval strategies are independently designed |
| Chunking | Existing splitters can be reused | Chunking behavior is explicitly controlled |
| Model integration | Framework-specific integrations | Replaceable inference adapter |
| Persistence | Framework-supported integrations | Explicit metadata and vector-storage responsibilities |
| Evaluation | Framework tools or external services | Dedicated evaluation layer |
| Learning | Faster initial development | Greater understanding of system internals |

This does not mean external libraries will never be used. OpenRAG will use proven libraries where they provide clear value.

The objective is to avoid hiding important architectural decisions behind unnecessary abstractions.

---

# 3. Project Vision

OpenRAG is being developed around six principles.

| Principle | What it means |
|---|---|
| Local-first | Run the AI pipeline locally wherever practical |
| Open-source | Prefer open-source models and infrastructure |
| Modular | Keep ingestion, retrieval, generation, and persistence separate |
| Grounded | Answers should be supported by retrieved information |
| Observable | Make processing, retrieval, and failures inspectable |
| Evaluatable | Measure retrieval and answer quality instead of relying on intuition |

### What success looks like

The intended final application should allow a user to:

1. Create multiple knowledge bases.
2. Upload documents.
3. Monitor document processing.
4. Search information across uploaded documents.
5. Ask questions in natural language.
6. Retrieve relevant passages.
7. Generate answers using local inference.
8. Inspect source citations.
9. Continue conversations with contextual history.
10. Evaluate and improve retrieval quality.

---

# 4. System Architecture

OpenRAG is designed as a layered system.

The frontend communicates with the backend API. The backend coordinates document management, ingestion, retrieval, and generation. Dedicated services handle persistence and model inference.

## 4.1 High-level architecture

```mermaid
flowchart TB
    USER([User])

    subgraph PRESENTATION["Presentation Layer"]
        FE["Next.js Frontend"]
        UI["Knowledge Base UI"]
        CHAT["Chat Interface"]
    end

    subgraph APPLICATION["Application Layer"]
        API["FastAPI REST API"]
        KBS["Knowledge Base Service"]
        DOCS["Document Service"]
        CHATAPI["Conversation Service"]
    end

    subgraph INGESTION["Ingestion Pipeline"]
        UPLOAD["File Validation"]
        EXTRACT["Text Extraction"]
        CLEAN["Text Normalization"]
        CHUNK["Chunking"]
        EMBED["Embedding Generation"]
    end

    subgraph RETRIEVAL["Retrieval Pipeline"]
        QUERY["Query Processing"]
        DENSE["Dense Retrieval"]
        SPARSE["Keyword Retrieval"]
        FUSION["Hybrid Fusion"]
        RERANK["Reranking"]
        CONTEXT["Context Assembly"]
    end

    subgraph INTELLIGENCE["Inference Layer"]
        MODEL["Model Adapter"]
        LLM["Local LLM"]
    end

    subgraph STORAGE["Persistence Layer"]
        SQL[("SQLite / Metadata")]
        FILES[("Local File Storage")]
        VECTOR[("ChromaDB / Vectors")]
    end

    USER --> FE
    FE --> UI
    FE --> CHAT
    UI --> API
    CHAT --> API

    API --> KBS
    API --> DOCS
    API --> CHATAPI

    DOCS --> UPLOAD
    UPLOAD --> EXTRACT
    EXTRACT --> CLEAN
    CLEAN --> CHUNK
    CHUNK --> EMBED
    EMBED --> VECTOR

    DOCS --> FILES
    KBS --> SQL
    DOCS --> SQL

    CHATAPI --> QUERY
    QUERY --> DENSE
    QUERY --> SPARSE
    DENSE --> FUSION
    SPARSE --> FUSION
    FUSION --> RERANK
    RERANK --> CONTEXT
    CONTEXT --> MODEL
    MODEL --> LLM
    LLM --> CHATAPI

    CHATAPI --> SQL
    CHATAPI --> API

    classDef planned fill:#fff3cd,stroke:#c69c26,color:#594400
    classDef implemented fill:#d8f3dc,stroke:#32834b,color:#123c20

    class API,KBS,DOCS,UPLOAD,EXTRACT,SQL,FILES implemented
    class FE,UI,CHAT,CHATAPI,CLEAN,CHUNK,EMBED,QUERY,DENSE,SPARSE,FUSION,RERANK,CONTEXT,MODEL,LLM,VECTOR planned
```

**Diagram status:** Green indicates the current backend foundation. Yellow indicates planned components. The diagram represents the target architecture, not a claim that every component already exists.

## 4.2 Architectural layers

### Presentation layer

Responsible for user interaction.

Planned capabilities:

- Knowledge-base dashboard.
- Document management.
- Upload progress.
- Ingestion status.
- Conversational interface.
- Citation visualization.
- Configuration and evaluation views.

### Application layer

Responsible for coordinating business operations.

Responsibilities:

- API request validation.
- Knowledge-base operations.
- Document lifecycle management.
- Conversation management.
- Retrieval orchestration.
- Generation orchestration.

### Ingestion layer

Responsible for transforming uploaded files into indexable content.

Responsibilities:

- File validation.
- Text extraction.
- Normalization.
- Chunking.
- Embedding generation.
- Indexing.

### Retrieval layer

Responsible for finding the most relevant information.

Responsibilities:

- Query processing.
- Semantic retrieval.
- Keyword retrieval.
- Hybrid fusion.
- Reranking.
- Context assembly.

### Inference layer

Responsible for model execution.

Responsibilities:

- Model configuration.
- Prompt construction.
- Context injection.
- Generation.
- Streaming.
- Inference abstraction.

### Persistence layer

Responsible for durable application data.

Responsibilities:

- Knowledge-base metadata.
- Document metadata.
- Extracted text.
- Conversation metadata.
- Vector representations.
- Source references.

---

# 5. End-to-End RAG Workflow

OpenRAG separates the system into two primary workflows:

1. Offline or background document ingestion.
2. Online query retrieval and generation.

## 5.1 Document ingestion workflow

```mermaid
flowchart TD
    A([Document Upload]) --> B{File Valid?}

    B -->|No| C[Return Validation Error]
    B -->|Yes| D[Generate Unique Filename]

    D --> E[Save Original File]
    E --> F[Create Document Record]
    F --> G[Set Status: Pending]

    G --> H[Start Processing]
    H --> I[Extract Text]

    I --> J{Extraction Successful?}

    J -->|No| K[Record Error]
    K --> L[Set Status: Failed]

    J -->|Yes| M[Normalize Text]
    M --> N[Chunk Document]
    N --> O[Generate Embeddings]
    O --> P[Store Vector Records]
    P --> Q[Set Status: Completed]

    L --> R([End])
    Q --> R
```

### Ingestion design considerations

- Uploaded files must be validated before processing.
- Original filenames must not be trusted as storage paths.
- Each stored file receives a unique server-generated name.
- Database metadata and document bytes have separate responsibilities.
- Processing failures must be visible.
- Reprocessing should be possible without creating inconsistent indexes.
- Each chunk must preserve its source-document relationship.

## 5.2 Query and generation workflow

```mermaid
flowchart TD
    A([User Question]) --> B[Query Validation]
    B --> C[Query Processing]

    C --> D1[Dense Search]
    C --> D2[Keyword Search]

    D1 --> E[Candidate Fusion]
    D2 --> E

    E --> F[Remove Duplicates]
    F --> G[Rerank Results]
    G --> H[Select Relevant Context]

    H --> I[Construct Grounded Prompt]
    I --> J[Local LLM Inference]
    J --> K[Validate Response Metadata]
    K --> L[Attach Citations]
    L --> M([Return Answer])
```

The retrieval pipeline is deliberately separated from generation.

This makes it possible to measure retrieval quality independently of the language model.

## 5.3 Document lifecycle

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Processing
    Processing --> Completed
    Processing --> Failed
    Failed --> Pending: Retry
    Completed --> Pending: Reprocess
```

The current document lifecycle supports `pending`, `processing`, `completed`, and `failed` states. Retry and reprocessing behavior will be expanded as the ingestion pipeline evolves.

---

# 6. Technology Stack

Technology selection is based on the project's hardware, development goals, maintainability, and local-first design.

## 6.1 Backend

| Technology | Role | Why it was selected |
|---|---|---|
| Python 3.13 | Backend language | Strong AI ecosystem and modern Python features |
| FastAPI | API framework | Type-driven APIs, validation, and asynchronous support |
| Pydantic v2 | Validation | Structured request and configuration validation |
| SQLAlchemy 2 | ORM | Explicit and maintainable database access |
| Alembic | Migrations | Version-controlled database evolution |
| Pytest | Testing | Service and API test coverage |
| HTTPX | API testing | Test HTTP endpoints without external servers |
| Ruff | Code quality | Fast linting and formatting |
| pypdf | PDF extraction | Lightweight PDF text extraction |

### Why FastAPI instead of Flask?

FastAPI provides integrated request validation, type-driven API definitions, OpenAPI generation, and strong support for asynchronous application development.

Flask remains a good framework, but FastAPI aligns more directly with the intended API architecture.

### Why SQLAlchemy instead of raw SQL?

SQLAlchemy provides explicit models, relationship management, query composition, and a maintainable persistence abstraction.

It also integrates with Alembic for database migrations.

## 6.2 Frontend — Planned

| Technology | Role | Why it was selected |
|---|---|---|
| Next.js | Application framework | Structured React application and routing |
| React | UI | Component-based interface |
| TypeScript | Type safety | Better maintainability and safer integration |
| Tailwind CSS | Styling | Rapid, consistent UI development |
| shadcn/ui | Components | Customizable component foundation |

The frontend will be built separately from the backend so that the API remains usable independently.

## 6.3 Embeddings — Planned

**Model:** `BAAI/bge-small-en-v1.5`

Purpose:

- Convert document chunks into vectors.
- Convert user queries into compatible vectors.
- Support semantic similarity search.

Why this model:

- Lightweight embedding model.
- Suitable for local experimentation.
- Practical resource requirements.
- Open model availability.

## 6.4 Vector storage — Planned

**Technology:** ChromaDB

Purpose:

- Store document embeddings.
- Maintain persistent vector collections.
- Support similarity search.
- Retain metadata associated with indexed chunks.

Why ChromaDB:

- Embedded deployment model.
- Persistent local storage.
- Simple integration with Python.
- Suitable for a local-first development environment.

## 6.5 Language model — Planned

**Model:** `Qwen/Qwen3-8B-MLX-4bit`

**Inference engine:** MLX-LM

Purpose:

- Generate answers using retrieved context.
- Support local inference.
- Reduce dependence on external paid inference APIs.

Why MLX-LM:

The primary development machine uses Apple Silicon. MLX is designed for Apple Silicon hardware and provides a suitable local inference path.

Why a quantized model:

Quantization reduces memory requirements and makes local inference more practical on available hardware.

## 6.6 Reranking — Planned

**Approach:** Dedicated cross-encoder reranking.

A reranker evaluates the relevance of candidate document chunks against the query.

It is intended to improve the quality of the final context supplied to the language model.

## 6.7 Persistence

| Component | Technology | Responsibility |
|---|---|---|
| Application metadata | SQLite | Knowledge bases, documents, and related records |
| Original documents | Local filesystem | Uploaded source files |
| Vector index | ChromaDB | Embeddings and chunk metadata |

---

# 7. Technology Decisions: Why This and Not That?

The project deliberately favors a local, modular architecture.

| Decision | Selected approach | Alternative considered | Reason |
|---|---|---|---|
| API | FastAPI | Flask | Validation, typing, API documentation |
| ORM | SQLAlchemy | Raw SQL | Maintainable models and queries |
| Metadata DB | SQLite initially | PostgreSQL | Simpler local development and persistence |
| Vector store | ChromaDB | FAISS alone | Persistent collections and metadata support |
| Inference | MLX-LM | Hosted APIs | Local inference and hardware alignment |
| Local LLM | Qwen3 8B quantized | Larger unquantized model | Practical memory requirements |
| Embeddings | BGE small | Larger embedding models | Lightweight local embedding workload |
| Frontend | Next.js | Streamlit | Greater control over a full application UI |
| Testing | Pytest + HTTPX | Manual testing alone | Repeatable automated verification |
| Code quality | Ruff | Manual style checks | Fast and consistent linting |

These choices are not claims that the alternatives are inferior.

They reflect the current development requirements. Some choices may be revisited as retrieval quality, performance, and deployment requirements become clearer.

### Why not Docker?

The current development workflow is designed around a native Python environment on Apple Silicon.

Docker is not required for the current backend implementation or planned local MLX inference workflow.

Containerized deployment can be reconsidered if deployment requirements justify it.

### Why not Ollama?

The project uses MLX-LM as its planned local inference path because the primary development environment is Apple Silicon.

The intention is to understand and integrate the inference layer directly rather than introduce an additional model-serving dependency.

### Why not paid APIs?

The project's central objective is to build a local-first system using open-source models.

External inference providers may be considered later through replaceable adapters, but paid APIs are not required for the planned local development workflow.

---

# 8. Hardware and Development Environment

The primary development environment is:

| Component | Configuration |
|---|---|
| Machine | Apple Silicon Mac |
| Processor | M4 Max |
| Unified memory | 32 GB |
| Storage | 1 TB |
| Operating system | macOS |
| Python | 3.13 |
| Node.js | 22.x |
| Package manager | npm |
| Backend environment | Python virtual environment |

The local inference design takes unified memory and model quantization into consideration.

The selected 8B quantized model is intended to provide a practical starting point rather than maximize model size.

Performance and memory usage will be measured during model integration.

---

# 9. Current Implementation

The project has completed its initial backend and document-ingestion milestones.

## Implemented capabilities

| Feature | Implementation |
|---|---|
| FastAPI application | Complete |
| Centralized configuration | Complete |
| API versioning | Complete |
| Health endpoint | Complete |
| SQLAlchemy setup | Complete |
| Knowledge-base model | Complete |
| Document model | Complete |
| Alembic migrations | Complete |
| Knowledge-base creation | Complete |
| Knowledge-base listing | Complete |
| PDF upload | Complete |
| TXT upload | Complete |
| File validation | Complete |
| Local file storage | Complete |
| PDF text extraction | Complete |
| TXT text extraction | Complete |
| Ingestion status tracking | Complete |
| Extraction error handling | Complete |
| Extracted-text retrieval | Complete |
| Initial automated tests | Complete |

## Document upload constraints

- PDF and TXT formats only.
- Maximum upload size of 10 MB.
- UTF-8 validation for TXT.
- Empty files rejected.
- PDF signature validation.
- Unique server-generated storage filenames.
- File metadata persisted in SQLite.
- Uploaded file bytes stored outside the database.

## Current document processing states

| State | Description |
|---|---|
| `pending` | Uploaded and awaiting extraction |
| `processing` | Extraction currently running |
| `completed` | Text extraction succeeded |
| `failed` | Extraction failed |

## Current verification baseline

- Database migration revision: `0002`
- Automated tests: 11 passing
- Ruff: All checks passed
- PDF ingestion: Verified
- Extracted-text retrieval: Verified

The implementation is still an MVP foundation. It is not yet a complete RAG application or production-ready service.

---

# 10. Development Roadmap

Development is divided into phases so that every layer is implemented and validated before the next major dependency is introduced.

```mermaid
flowchart TD
    P0["Phase 0: Project Foundation"]
    P1["Phase 1: Backend and Data Layer"]
    P2["Phase 2: Document Ingestion"]
    P3["Phase 3: Chunking"]
    P4["Phase 4: Embeddings"]
    P5["Phase 5: Vector Indexing"]
    P6["Phase 6: Retrieval"]
    P7["Phase 7: Reranking"]
    P8["Phase 8: Local LLM"]
    P9["Phase 9: RAG Generation"]
    P10["Phase 10: Frontend"]
    P11["Phase 11: Security"]
    P12["Phase 12: Evaluation"]
    P13["Phase 13: Deployment"]

    P0 --> P1 --> P2 --> P3 --> P4 --> P5
    P5 --> P6 --> P7 --> P8 --> P9
    P9 --> P10 --> P11 --> P12 --> P13
```

## Phase 0 — Project Foundation

**Status: Completed**

Objectives:

- Establish repository structure.
- Initialize GitHub repository.
- Configure Python environment.
- Create backend package structure.
- Configure dependencies.
- Set up environment configuration.
- Establish code-quality rules.
- Create initial documentation.

Deliverables:

- Project repository.
- `.gitignore`.
- `.env.example`.
- Backend `pyproject.toml`.
- Initial project structure.

## Phase 1 — Backend and Data Layer

**Status: Completed**

Objectives:

- Initialize FastAPI.
- Implement health endpoints.
- Configure SQLAlchemy.
- Define database models.
- Configure Alembic.
- Implement knowledge-base APIs.
- Add automated tests.

Deliverables:

- Application foundation.
- Knowledge-base model.
- Document model.
- Database migrations.
- Create/list knowledge-base endpoints.
- Initial API test suite.

## Phase 2 — Document Ingestion

**Status: Completed**

Objectives:

- Implement document upload.
- Validate supported formats.
- Enforce file-size restrictions.
- Store files locally.
- Associate documents with knowledge bases.
- Extract PDF text.
- Extract TXT text.
- Persist extracted text.
- Track ingestion status.
- Handle extraction failures.

Deliverables:

- Document upload API.
- Local storage service.
- Extraction service.
- Document processor.
- Ingestion migration.
- Automated ingestion tests.

## Phase 3 — Text Chunking

**Status: Next**

Objectives:

- Build a dedicated chunking service.
- Implement configurable chunk sizes.
- Implement chunk overlap.
- Preserve paragraph boundaries.
- Handle short documents.
- Handle empty content.
- Preserve document metadata.
- Generate stable chunk identifiers.

Potential chunking approaches:

- Fixed-size chunking.
- Recursive character splitting.
- Paragraph-aware splitting.
- Structure-aware splitting.

Deliverables:

- Chunking service.
- Chunk schema.
- Chunk metadata model.
- Unit tests.
- Configurable chunking settings.

## Phase 4 — Embedding Generation

**Status: Planned**

Objectives:

- Integrate BGE embeddings.
- Download and initialize the model locally.
- Generate document embeddings.
- Generate query embeddings.
- Validate embedding dimensions.
- Handle batch processing.
- Implement embedding configuration.
- Add model-loading and failure handling.

Deliverables:

- Embedding service.
- Embedding adapter.
- Model configuration.
- Batch embedding support.
- Automated tests.

## Phase 5 — Vector Indexing

**Status: Planned**

Objectives:

- Integrate persistent ChromaDB.
- Create collections.
- Store embeddings.
- Store chunk metadata.
- Associate vectors with document IDs.
- Support knowledge-base isolation.
- Handle duplicate indexing.
- Support document deletion and reindexing.

Deliverables:

- Vector-store service.
- Collection management.
- Indexing workflow.
- Metadata filtering.
- Persistence tests.

## Phase 6 — Retrieval Engine

**Status: Planned**

Objectives:

- Implement semantic search.
- Implement keyword search.
- Implement hybrid retrieval.
- Add configurable top-k retrieval.
- Implement metadata filters.
- Handle empty retrieval results.
- Measure retrieval relevance.

Potential retrieval strategies:

- Dense vector similarity.
- BM25 keyword retrieval.
- Hybrid retrieval.
- Reciprocal Rank Fusion.

Deliverables:

- Retrieval service.
- Query processing.
- Dense retriever.
- Sparse retriever.
- Hybrid fusion.
- Retrieval tests.

## Phase 7 — Reranking

**Status: Planned**

Objectives:

- Integrate a cross-encoder reranker.
- Rerank retrieved candidates.
- Compare pre-reranking and post-reranking results.
- Configure candidate count.
- Configure final context count.
- Handle reranking failures.

Deliverables:

- Reranking service.
- Model adapter.
- Ranking configuration.
- Retrieval-quality comparisons.

## Phase 8 — Local LLM Integration

**Status: Planned**

Objectives:

- Integrate MLX-LM.
- Load Qwen3-8B-MLX-4bit.
- Configure inference parameters.
- Implement prompt construction.
- Handle model initialization.
- Measure inference latency.
- Monitor memory consumption.
- Design a replaceable inference interface.

Deliverables:

- LLM service.
- Inference adapter.
- Model configuration.
- Generation interface.
- Local inference tests.

## Phase 9 — RAG Generation

**Status: Planned**

Objectives:

- Combine retrieval and generation.
- Construct context-grounded prompts.
- Control context length.
- Include source metadata.
- Implement citation references.
- Handle no-context situations.
- Reduce unsupported answers.
- Add response validation.

Deliverables:

- RAG orchestration service.
- Prompt templates.
- Citation generation.
- Grounded response schema.
- End-to-end RAG tests.

## Phase 10 — Conversational Experience and Frontend

**Status: Planned**

Objectives:

- Build the Next.js application.
- Create a knowledge-base dashboard.
- Implement document uploads.
- Display processing status.
- Build chat interface.
- Display source citations.
- Support conversation history.
- Implement streaming responses.
- Add user-facing error states.

Deliverables:

- Next.js application.
- TypeScript API client.
- Knowledge-base UI.
- Document management UI.
- Chat interface.
- Citation display.
- Responsive layouts.

## Phase 11 — Security and Access Control

**Status: Planned**

Objectives:

- Implement authentication.
- Implement authorization.
- Isolate knowledge bases by ownership.
- Protect document endpoints.
- Validate uploaded content.
- Add rate limiting.
- Review file access.
- Secure configuration.
- Define retention and deletion behavior.

Deliverables:

- Authentication layer.
- Authorization policies.
- Access-control tests.
- Security documentation.

## Phase 12 — Evaluation and Observability

**Status: Planned**

Objectives:

- Build an evaluation dataset.
- Measure retrieval quality.
- Evaluate answer relevance.
- Evaluate faithfulness to retrieved context.
- Measure latency.
- Monitor failure rates.
- Track ingestion performance.
- Compare chunking strategies.
- Compare retrieval configurations.
- Evaluate reranking effectiveness.

Potential evaluation metrics:

| Metric | Purpose |
|---|---|
| Recall@K | Measures whether relevant documents are retrieved |
| Precision@K | Measures the relevance of retrieved results |
| MRR | Measures ranking quality |
| nDCG@K | Measures relevance-weighted ranking quality |
| Faithfulness | Measures support from retrieved context |
| Answer Relevance | Measures alignment with the query |
| Context Precision | Measures usefulness of retrieved context |
| Context Recall | Measures coverage of relevant information |
| Latency | Measures response time |
| Throughput | Measures processing capacity |

Deliverables:

- Evaluation datasets.
- Retrieval evaluation scripts.
- Generation evaluation.
- Benchmark reports.
- Structured logging.
- Monitoring dashboards.

## Phase 13 — Deployment and Production Hardening

**Status: Planned**

Objectives:

- Prepare Linux-compatible deployment.
- Integrate an alternative inference backend.
- Configure production settings.
- Establish database backup policies.
- Add observability.
- Add CI/CD.
- Improve failure recovery.
- Document deployment.
- Perform performance testing.
- Establish operational procedures.

Deliverables:

- Deployment documentation.
- CI workflows.
- Production configuration.
- Monitoring.
- Backup and recovery guidance.
- Deployment-ready application.

---

# 11. Planned Data Model

The current data layer contains knowledge-base and document records.

The data model will evolve as chunking, indexing, conversations, and access management are implemented.

### Current entities

**KnowledgeBase**

Represents a logical collection of related documents.

Current responsibilities:

- Store knowledge-base identity.
- Store name and description.
- Track timestamps.
- Maintain document relationships.

**Document**

Represents an uploaded source file.

Current responsibilities:

- Store document identity.
- Associate with a knowledge base.
- Track original filename.
- Track storage path.
- Track MIME type and file size.
- Track processing status.
- Store extracted text.
- Store processing errors.
- Track timestamps.

### Planned entities

| Entity | Purpose |
|---|---|
| DocumentChunk | Individual text segments |
| EmbeddingRecord | Embedding metadata and associations |
| Conversation | Conversation-level information |
| ChatMessage | User and assistant messages |
| Citation | Source attribution |
| User | Application identity |
| KnowledgeBaseAccess | Access-control relationships |
| EvaluationRun | Retrieval and generation evaluation results |

The exact database schema will be finalized as each phase is implemented.

---

# 12. API Design

The backend uses a versioned REST API.

Base path:

`/api/v1`

## Current endpoints

### Health

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome response |
| GET | `/api/v1/health` | Health status |

### Knowledge bases

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/knowledge-bases` | Create knowledge base |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |

### Documents

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload document |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Trigger ingestion |
| GET | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

## Planned API groups

Future API groups are expected to include:

- Document management.
- Chunk management.
- Retrieval and search.
- Chat and conversations.
- Model configuration.
- Evaluation.
- User and access management.

These endpoints will be documented after their implementation.

---

# 13. Getting Started

## Prerequisites

For the current backend:

- Python 3.13.
- Git.
- pip.
- macOS or another supported Python environment.

For local AI inference:

- Apple Silicon for the planned MLX-LM environment.
- Sufficient unified memory for the selected model and workload.

The current backend does not require an LLM download.

Docker and Ollama are not required.

## 13.1 Clone the repository

```bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
```

## 13.2 Create a virtual environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

## 13.3 Configure environment variables

```bash
cp .env.example .env
```

## 13.4 Install backend dependencies

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## 13.5 Apply migrations

```bash
python -m alembic -c alembic.ini upgrade head
```

## 13.6 Start the backend

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API will be available at:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

---

# 14. Environment Configuration

The root `.env.example` contains the initial application settings.

```dotenv
OPENRAG_APP_NAME=OpenRAG
OPENRAG_APP_VERSION=0.1.0
OPENRAG_ENVIRONMENT=development
OPENRAG_DEBUG=true
OPENRAG_API_V1_PREFIX=/api/v1
OPENRAG_DATABASE_URL=sqlite:///./openrag.db
```

Configuration is managed using Pydantic Settings.

Never commit `.env` files containing local configuration or secrets.

---

# 15. Testing and Code Quality

Testing is a core part of the development workflow.

Run all backend tests from the `backend/` directory:

```bash
python -m pytest
```

Run lint checks:

```bash
python -m ruff check .
```

Check the migration revision:

```bash
python -m alembic -c alembic.ini current
```

Apply migrations:

```bash
python -m alembic -c alembic.ini upgrade head
```

### Testing philosophy

Each major service should have independent tests wherever practical.

The test strategy will cover:

- Input validation.
- API behavior.
- Database operations.
- File upload handling.
- Document extraction.
- Chunking behavior.
- Embedding generation.
- Vector indexing.
- Retrieval quality.
- Reranking.
- Generation behavior.
- End-to-end RAG workflows.

The current verified baseline is 11 passing backend tests.

---

# 16. Security and Data Handling

The current implementation is designed for local development and experimentation.

Current protections include:

- File-type restrictions.
- Maximum upload-size validation.
- Empty-file validation.
- PDF signature validation.
- UTF-8 validation for TXT files.
- Server-generated filenames.
- Local file storage.
- Environment-file exclusions in Git.

The current implementation does not yet provide production authentication, authorization, tenant isolation, or comprehensive security controls.

Before production deployment, additional measures will be required:

- Authentication and authorization.
- Knowledge-base access policies.
- Secure file access.
- Upload abuse protection.
- Rate limiting.
- Secrets management.
- Data-retention policies.
- Database backup and recovery.
- Monitoring and alerting.
- Security testing.

---

# 17. Performance and Evaluation Strategy

A RAG system should not be evaluated only by whether it produces fluent answers.

OpenRAG intends to evaluate each stage independently.

| Layer | What should be measured |
|---|---|
| Ingestion | Processing time, extraction failures |
| Chunking | Chunk count, size distribution, boundary quality |
| Embeddings | Generation latency, throughput |
| Indexing | Indexing time, storage consumption |
| Retrieval | Recall@K, Precision@K, MRR |
| Hybrid search | Improvement over individual retrievers |
| Reranking | Ranking improvement, latency |
| Generation | Faithfulness, relevance, response latency |
| Full pipeline | End-to-end quality and latency |

The objective is to make performance and retrieval-quality trade-offs measurable.

---

# 18. Deployment Strategy

The initial development environment prioritizes native execution on Apple Silicon.

### Local development architecture

```text
macOS / Apple Silicon
        |
        +-- Python Backend
        |
        +-- SQLite
        |
        +-- Local Document Storage
        |
        +-- ChromaDB
        |
        +-- MLX-LM
        |
        +-- Local Qwen Model
        |
        +-- Next.js Frontend
```

### Future cloud deployment

MLX is Apple Silicon-specific.

For Linux or cloud deployment, the inference layer will use an alternative compatible backend behind the same application-level interface.

The rest of the application should remain independent of the inference implementation.

The project does not currently require Docker. Containerization can be evaluated separately if future deployment requirements make it useful.

---

# 19. Development Principles

OpenRAG follows these engineering principles:

1. **Separation of concerns:** Keep API, business logic, persistence, and AI services independent.
2. **Explicit abstractions:** Avoid hiding important RAG behavior behind excessive framework abstractions.
3. **Configuration-driven design:** Keep environment-specific behavior configurable.
4. **Failure visibility:** Processing and retrieval failures must be observable.
5. **Testability:** Services should be independently testable.
6. **Traceability:** Every retrieved chunk should retain its source identity.
7. **Reproducibility:** Model and retrieval configurations should be identifiable.
8. **Incremental delivery:** Implement, test, and validate each milestone before proceeding.
9. **Local-first development:** Avoid unnecessary cloud dependencies.
10. **Measured improvement:** Evaluate retrieval and generation changes using repeatable tests.

---

# 20. Future Enhancements

Once the core RAG system is stable, possible extensions include:

- Multiple document formats.
- OCR for scanned PDFs.
- Table extraction.
- Image-aware retrieval.
- Multimodal RAG.
- Advanced metadata filtering.
- Query rewriting.
- Multi-query retrieval.
- Parent-child chunk retrieval.
- Context compression.
- Conversation memory.
- Multiple embedding models.
- Multiple inference providers.
- Document versioning.
- Incremental reindexing.
- Background ingestion workers.
- Multi-user knowledge bases.
- Advanced evaluation dashboards.

These are potential extensions, not current implementation commitments.

---

# 21. Contributing

Contributions, suggestions, and technical discussions are welcome.

Before submitting changes:

1. Keep changes focused.
2. Follow the existing project structure.
3. Add automated tests.
4. Run Ruff.
5. Update documentation when behavior changes.
6. Avoid committing secrets, local databases, uploaded documents, or model files.

For major architectural changes, open an issue or discussion first.

---

# 22. License

The project license has not yet been formally selected.

Licensing information will be added after the repository license is established.

---

# 23. Project Information

<div align="center">

**OpenRAG**

*From unstructured documents to grounded intelligence.*

Built with a focus on:

**Open Source · Local AI · Retrieval Engineering · Responsible Generation**

[GitHub Repository](https://github.com/Er-Devanshu/openrag)

</div>

---

<div align="center">

*OpenRAG is an actively developed project. The architecture and roadmap describe the intended direction; implementation status is updated as milestones are completed.*

</div>