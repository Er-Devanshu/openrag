
# OpenRAG

**An open-source, locally deployable Retrieval-Augmented Generation (RAG) platform.**

OpenRAG is a project to build a modular, extensible, and production-oriented Retrieval-Augmented Generation platform. It aims to simplify document ingestion, knowledge management, information retrieval, and context-grounded answer generation using open-source technologies and locally hosted language models.

> **Project Status:** Active Development — Backend foundation and document ingestion implemented. Chunking, embeddings, vector retrieval, reranking, and conversational RAG are planned.

---

## Table of Contents

- [Overview](#overview)
- [Why OpenRAG?](#why-openrag)
- [Project Objectives](#project-objectives)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Current Implementation](#current-implementation)
- [Planned RAG Pipeline](#planned-rag-pipeline)
- [Getting Started](#getting-started)
- [Environment Configuration](#environment-configuration)
- [Running the Backend](#running-the-backend)
- [API Reference](#api-reference)
- [Testing and Code Quality](#testing-and-code-quality)
- [Security and Data Handling](#security-and-data-handling)
- [Deployment Strategy](#deployment-strategy)
- [Development Roadmap](#development-roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Retrieval-Augmented Generation (RAG) combines information retrieval with large language models (LLMs).

Instead of relying exclusively on a model's pretrained knowledge, a RAG application retrieves relevant information from an external knowledge source and supplies that information as context when generating a response.

OpenRAG aims to provide an end-to-end implementation of this architecture.

The intended workflow is:

1. Create a knowledge base.
2. Upload documents into the knowledge base.
3. Extract and process document content.
4. Split documents into meaningful text chunks.
5. Generate vector embeddings.
6. Store and index document chunks.
7. Retrieve relevant context for user queries.
8. Rerank retrieved results.
9. Generate answers using a locally hosted language model.
10. Return answers with relevant source citations.

The architecture is designed to remain modular so individual components can be replaced or extended independently.

## Why OpenRAG?

Many introductory RAG implementations demonstrate a simple workflow:

- Load a document.
- Split it into chunks.
- Generate embeddings.
- Perform similarity search.
- Pass retrieved content to an LLM.

OpenRAG aims to explore the engineering requirements of a complete RAG application.

These include:

- Document lifecycle management.
- Persistent metadata and vector storage.
- Configurable chunking strategies.
- Hybrid information retrieval.
- Retrieval reranking.
- Source attribution and citations.
- Streaming responses.
- Knowledge-base isolation.
- Metadata-based filtering.
- Retrieval-quality evaluation.
- Automated testing and maintainable architecture.

The objective is to build a practical system demonstrating both RAG fundamentals and the engineering considerations involved in developing a reliable application.

## Project Objectives

### 1. Local-first architecture

Support local model inference and local document processing to reduce dependence on paid external APIs.

### 2. Open-source technology

Prefer open-source frameworks, libraries, embedding models, and language models.

### 3. Modular architecture

Keep ingestion, processing, retrieval, reranking, generation, and API layers independently maintainable.

### 4. Retrieval quality

Focus on the quality of retrieved information, not just the fluency of generated answers.

### 5. Traceability

Provide source references so users can understand where generated answers originate.

### 6. Engineering quality

Include validation, error handling, automated testing, database migrations, configuration management, and documentation.

---

## Key Features

The following table distinguishes implemented functionality from planned functionality.

| Capability | Status |
|---|---|
| FastAPI backend | Implemented |
| Health-check endpoint | Implemented |
| Knowledge-base creation | Implemented |
| Knowledge-base listing | Implemented |
| PDF document upload | Implemented |
| TXT document upload | Implemented |
| Local document storage | Implemented |
| PDF text extraction | Implemented |
| TXT text extraction | Implemented |
| Ingestion status tracking | Implemented |
| Extraction error handling | Implemented |
| Extracted-text retrieval | Implemented |
| Configurable text chunking | Planned |
| Embedding generation | Planned |
| Persistent vector indexing | Planned |
| Hybrid retrieval | Planned |
| Reranking | Planned |
| RAG chat interface | Planned |
| Source citations | Planned |
| Streaming responses | Planned |
| Metadata filtering | Planned |
| Authentication and authorization | Planned |
| RAG evaluation framework | Planned |
| Frontend application | Planned |
| CI/CD and deployment automation | Planned |

---

## System Architecture

OpenRAG is being designed as a modular application consisting of a frontend, backend API, ingestion pipeline, retrieval system, model-inference layer, and persistence layer.

### High-Level Architecture

```mermaid
flowchart TD
    U[User] --> FE[Next.js Frontend]
    FE --> API[FastAPI Backend]

    API --> KB[Knowledge Base Management]
    API --> ING[Document Ingestion]

    ING --> EXT[Text Extraction]
    EXT --> CH[Text Chunking]
    CH --> EMB[Embedding Generation]
    EMB --> VDB[(Vector Database)]

    API --> RET[Retrieval Pipeline]
    RET --> VDB
    RET --> RR[Reranking]
    RR --> LLM[Local LLM Inference]

    LLM --> RESP[Grounded Response]
    RESP --> FE

    API --> META[(Metadata Database)]
    ING --> FS[(Local File Storage)]
```

*Note: This represents the intended architecture. Components marked as planned have not yet been implemented.*

### Architectural Components

**Frontend**

The planned frontend will provide:

- Knowledge-base management.
- Document uploads and status visibility.
- Conversational interface.
- Source citation display.
- Retrieval and configuration controls.

**Backend API**

FastAPI provides the application interface and coordinates the different services.

Responsibilities include:

- Request validation.
- Knowledge-base management.
- Document lifecycle management.
- Ingestion orchestration.
- Retrieval and generation orchestration.

**Ingestion Pipeline**

The ingestion pipeline converts uploaded documents into content suitable for indexing.

The current implementation supports local PDF and TXT storage and text extraction.

**Metadata Database**

SQLite currently persists application metadata, including knowledge bases and documents.

SQLAlchemy 2 provides database access, while Alembic manages schema migrations.

**Vector Database**

The planned vector-storage layer uses persistent ChromaDB for storing document embeddings and supporting vector retrieval.

**Model Inference**

The planned local inference layer uses MLX-LM on Apple Silicon.

The model adapter is intended to be replaceable so alternative inference backends can be used in Linux or cloud deployments.

---

## Technology Stack

OpenRAG uses open-source technologies selected for modularity, local development, and extensibility.

### Backend

| Technology | Purpose |
|---|---|
| Python 3.13 | Primary backend language |
| FastAPI | REST API framework |
| Pydantic v2 | Data validation and settings |
| SQLAlchemy 2 | ORM and database access |
| Alembic | Database migrations |
| Pytest | Automated testing |
| HTTPX | API testing |
| Ruff | Linting and code quality |
| pypdf | PDF text extraction |

### Frontend — Planned

| Technology | Purpose |
|---|---|
| Next.js | React application framework |
| React | User interface |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| shadcn/ui | UI component system |

### AI and Retrieval — Planned

| Technology / Model | Purpose |
|---|---|
| MLX-LM | Local LLM inference on Apple Silicon |
| Qwen/Qwen3-8B-MLX-4bit | Planned local language model |
| BAAI/bge-small-en-v1.5 | Planned text embedding model |
| ChromaDB | Persistent vector storage |
| BGE Reranker Base | Planned retrieval reranking |

### Persistence

| Technology | Purpose |
|---|---|
| SQLite | Application metadata |
| Local filesystem | Uploaded document storage |
| ChromaDB | Planned vector persistence |

---

## Repository Structure

The repository is organized to keep the backend, frontend, infrastructure, documentation, and development scripts separate.

```text
openrag/
│
├── .github/
│   └── workflows/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── documents.py
│   │   │       ├── health.py
│   │   │       ├── knowledge_bases.py
│   │   │       └── router.py
│   │   │
│   │   ├── core/
│   │   │   └── config.py
│   │   │
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   └── session.py
│   │   │
│   │   ├── models/
│   │   │   ├── document.py
│   │   │   └── knowledge_base.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── document.py
│   │   │   └── knowledge_base.py
│   │   │
│   │   ├── services/
│   │   │   ├── document_ingestion.py
│   │   │   ├── document_processor.py
│   │   │   └── document_storage.py
│   │   │
│   │   ├── rag/
│   │   └── workers/
│   │
│   ├── migrations/
│   │   └── versions/
│   │
│   ├── storage/
│   │   └── uploads/
│   │
│   ├── tests/
│   │
│   ├── alembic.ini
│   └── pyproject.toml
│
├── docs/
│   └── architecture/
│
├── frontend/
│
├── infrastructure/
│   ├── docker/
│   └── monitoring/
│
├── scripts/
│
├── .env.example
├── .gitignore
└── README.md
```

Some directories are reserved for planned functionality and may currently be empty.

---

## Current Implementation

The initial backend milestones establish the foundation for document management and ingestion.

### 1. Application Foundation

- FastAPI application initialization.
- Centralized application configuration.
- Versioned API routing.
- Health-check endpoint.
- SQLAlchemy database configuration.

### 2. Knowledge-Base Management

Knowledge bases provide logical containers for documents.

The current API supports:

- Creating a knowledge base.
- Listing existing knowledge bases.
- Persisting knowledge-base metadata.
- Associating documents with a knowledge base.

### 3. Document Upload

Supported formats:

- PDF
- TXT

Upload constraints:

- Maximum file size: 10 MB.
- TXT files must use UTF-8 encoding.
- Empty files are rejected.
- Invalid PDF files are rejected.
- Server-generated filenames are used for storage.
- Documents are stored locally rather than as database blobs.

### 4. Document Processing

The ingestion workflow currently supports:

- Reading uploaded PDF files.
- Extracting text from PDF pages using pypdf.
- Reading UTF-8 TXT files.
- Recording extracted text in the metadata database.
- Tracking document processing status.
- Recording extraction errors.

Document processing statuses:

| Status | Meaning |
|---|---|
| `pending` | Uploaded and awaiting processing |
| `processing` | Extraction is in progress |
| `completed` | Text extraction succeeded |
| `failed` | Processing failed |

### 5. Database Migrations

Alembic manages database schema changes.

The initial migration creates the knowledge-base and document tables.

The second migration adds:

- `extracted_text`
- `error_message`

### 6. Automated Tests

The backend includes automated tests for:

- Health endpoints.
- Knowledge-base creation.
- Knowledge-base listing.
- Request validation.
- Document upload.
- Document ingestion.
- Text extraction.
- Error and missing-document scenarios.

The current verified baseline is **11 passing tests**.

---

## Planned RAG Pipeline

The next stages will extend the existing ingestion workflow into a complete retrieval pipeline.

### Stage 1: Document Chunking

Extracted text will be divided into smaller, manageable segments.

Planned capabilities:

- Configurable chunk size.
- Configurable overlap.
- Paragraph-aware splitting.
- Metadata preservation.
- Stable chunk identifiers.

### Stage 2: Embedding Generation

The embedding service will convert chunks into numerical vector representations.

Planned embedding model:

`BAAI/bge-small-en-v1.5`

The embedding layer will be designed independently of ingestion and retrieval services.

### Stage 3: Vector Indexing

ChromaDB will provide persistent vector storage.

Each indexed chunk will retain metadata such as:

- Knowledge-base ID.
- Document ID.
- Chunk index.
- Source filename.
- Relevant document attributes.

### Stage 4: Retrieval

The retrieval layer will identify relevant content for incoming queries.

Planned retrieval strategies include:

- Semantic similarity search.
- Keyword-based retrieval.
- Hybrid retrieval.
- Metadata filtering.

### Stage 5: Reranking

A reranking model will improve the ordering of retrieved chunks by evaluating their relevance to the query.

The planned reranker is BGE Reranker Base.

### Stage 6: Generation

The generation service will construct a context-grounded prompt and send it to the local language model.

Initial planned model:

`Qwen/Qwen3-8B-MLX-4bit`

MLX-LM will provide local inference on Apple Silicon.

### Stage 7: Citations and Conversational Experience

The final application will aim to:

- Return grounded answers.
- Include source-document references.
- Support multi-turn conversations.
- Stream generated responses.
- Avoid presenting unsupported information as established fact.

---

## Getting Started

### Prerequisites

The current backend development environment requires:

- Python 3.13.
- Git.
- pip.
- A virtual environment.

For the primary local AI development environment, the project targets Apple Silicon.

The backend foundation currently runs without downloading or running an LLM.

Docker and Ollama are not required for the current implementation.

### 1. Clone the Repository

```bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
```

### 2. Create and Activate a Virtual Environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### 3. Create the Environment Configuration

```bash
cp .env.example .env
```

### 4. Install Backend Dependencies

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### 5. Apply Database Migrations

```bash
python -m alembic -c alembic.ini upgrade head
```

### 6. Start the Backend

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

---

## Environment Configuration

The root `.env.example` provides the initial configuration.

```dotenv
OPENRAG_APP_NAME=OpenRAG
OPENRAG_APP_VERSION=0.1.0
OPENRAG_ENVIRONMENT=development
OPENRAG_DEBUG=true
OPENRAG_API_V1_PREFIX=/api/v1
OPENRAG_DATABASE_URL=sqlite:///./openrag.db
```

Configuration is managed through Pydantic Settings.

Do not commit `.env` files containing local configuration or secrets.

---

## Running the Backend

From the `backend/` directory, activate the virtual environment and run:

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

For local development, the `--reload` option automatically restarts the server when source files change.

---

## API Reference

The current API is versioned under:

`/api/v1`

### Health

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome response |
| GET | `/api/v1/health` | Health status |

### Knowledge Bases

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/knowledge-bases` | Create a knowledge base |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |

### Documents

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload a document |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Process an uploaded document |
| GET | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

### Example: Create a Knowledge Base

```bash
curl -X POST \
  http://127.0.0.1:8000/api/v1/knowledge-bases \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Engineering Documentation",
    "description": "Technical documents and guides."
  }'
```

### Example: Upload a Document

```bash
curl -X POST \
  "http://127.0.0.1:8000/api/v1/knowledge-bases/KNOWLEDGE_BASE_ID/documents" \
  -F "file=@document.pdf"
```

### Example: Trigger Ingestion

```bash
curl -X POST \
  "http://127.0.0.1:8000/api/v1/knowledge-bases/KNOWLEDGE_BASE_ID/documents/DOCUMENT_ID/ingest"
```

### Example: Retrieve Extracted Text

```bash
curl \
  "http://127.0.0.1:8000/api/v1/knowledge-bases/KNOWLEDGE_BASE_ID/documents/DOCUMENT_ID/text"
```

Replace placeholder IDs with the IDs returned by the API.

---

## Testing and Code Quality

Run all tests from the `backend/` directory:

```bash
python -m pytest
```

Run lint checks:

```bash
python -m ruff check .
```

Check database migration status:

```bash
python -m alembic -c alembic.ini current
```

Apply pending migrations:

```bash
python -m alembic -c alembic.ini upgrade head
```

The project aims to maintain automated coverage across API endpoints, ingestion services, validation, and retrieval functionality as development progresses.

---

## Security and Data Handling

The current implementation is intended for local development and experimentation.

Important considerations:

- Uploaded documents are stored on the local filesystem.
- Document metadata and extracted text are stored in SQLite.
- File uploads are restricted to PDF and TXT.
- Upload size is limited to 10 MB.
- Server-generated filenames are used for stored files.
- Environment files and local data are excluded from Git.

The current application does not yet implement production authentication, authorization, tenant isolation, or comprehensive security controls.

Before production deployment, additional controls will be required, including access management, secure file handling, operational monitoring, rate limiting, backup policies, and deployment hardening.

---

## Deployment Strategy

The initial development environment prioritizes local execution on Apple Silicon.

MLX-LM is the planned local inference engine because it is designed for Apple Silicon hardware.

For cloud or Linux deployment, the inference layer will be abstracted so that an alternative compatible inference backend can be integrated.

The objective is to avoid making the entire application dependent on one model-serving technology.

The backend, retrieval services, metadata layer, and frontend should remain portable across supported deployment environments.

Docker-based deployment is not part of the current development workflow.

---

## Development Roadmap

The development roadmap is organized into incremental milestones.

| Milestone | Scope | Status |
|---|---|---|
| 1 | Repository and backend foundation | Completed |
| 2 | Database models, migrations, and knowledge-base APIs | Completed |
| 3 | Document upload and storage | Completed |
| 4 | PDF/TXT text extraction and ingestion | Completed |
| 5 | Text chunking and metadata preservation | Next |
| 6 | Embedding generation | Planned |
| 7 | Persistent vector indexing | Planned |
| 8 | Semantic and hybrid retrieval | Planned |
| 9 | Retrieval reranking | Planned |
| 10 | Local LLM inference integration | Planned |
| 11 | RAG generation and citations | Planned |
| 12 | Conversational API and streaming | Planned |
| 13 | Next.js frontend | Planned |
| 14 | Authentication and access control | Planned |
| 15 | Evaluation framework and retrieval metrics | Planned |
| 16 | CI/CD, monitoring, and deployment | Planned |

The roadmap may evolve as the architecture and implementation are validated.

---

## Contributing

Contributions, suggestions, and technical discussions are welcome.

When contributing:

1. Keep changes modular and focused.
2. Follow the existing project structure.
3. Add tests for new functionality.
4. Run Ruff before submitting changes.
5. Update documentation when behavior or APIs change.
6. Avoid committing secrets, local databases, uploaded documents, or generated model files.

For significant architectural changes, open an issue or discussion before implementation.

---

## License

The project license has not yet been formally selected. Licensing information will be added once the repository's license is established.

---

## Project Repository

**GitHub:** https://github.com/Er-Devanshu/openrag

**Project:** OpenRAG

**Focus:** Open-source RAG engineering, local AI inference, document intelligence, and grounded question answering.

---

*OpenRAG is an actively developed project. Features, architecture, and documentation will evolve as new milestones are implemented and validated.*
