
<div align="center">

# OpenRAG

### Knowledge Intelligence Infrastructure

**Beyond retrieval. Towards evidence-driven intelligence.**

An open-source-first platform designed to transform heterogeneous information into traceable knowledge, coordinate specialist intelligence, and produce evidence-grounded responses.

[Explore the system](#the-openrag-experience) · [Knowledge journey](#the-knowledge-journey) · [Engineering](#engineering-the-platform) · [Roadmap](#engineering-roadmap)

**Python 3.13** · **FastAPI** · **SQLAlchemy** · **Open-source-first**

</div>

---

# The idea

Information is everywhere. Reliable answers are not.

Most RAG implementations connect documents to a vector database, retrieve a few chunks, and ask a language model to generate an answer.

OpenRAG is being engineered around a broader question:

> How do we build a system that can acquire knowledge from different sources, understand relationships within it, retrieve the right evidence, coordinate specialised capabilities, and independently evaluate the result?

The answer is not a single model, vector database, or agent. It is an engineered system in which ingestion, knowledge representation, retrieval, reasoning, orchestration and evaluation work together.

# The OpenRAG experience

The following animations illustrate the intended system behaviour. They are explanatory simulations, not live execution traces.

<div align="center">

### The system journey

<img src="project-visuals/output/openrag-system-flow.gif" width="100%" alt="Animated OpenRAG system journey"/>

### Retrieval-augmented generation

<img src="project-visuals/output/openrag-rag-workflow.gif" width="100%" alt="Animated RAG workflow"/>

</div>

OpenRAG is designed to:

1. Acquire information from knowledge sources.
2. Extract and preserve source content.
3. Transform content into reusable knowledge.
4. Index information for multiple retrieval strategies.
5. Retrieve and rank supporting evidence.
6. Coordinate specialist capabilities.
7. Generate evidence-grounded responses.
8. Independently evaluate the result.
9. Return, retry, request more evidence, or abstain.

The current codebase implements the initial platform and document-ingestion foundation. The subsequent intelligence stages are part of the target architecture.

# What makes OpenRAG different?

| Conventional RAG | OpenRAG direction |
|---|---|
| Document-centric | Heterogeneous knowledge sources |
| Vector search as primary retrieval | Hybrid, structured and graph-aware retrieval |
| One general-purpose generation step | Specialist execution |
| Model output treated as final | Independent evaluation |
| Chunks separated from source context | Provenance-aware knowledge |
| Fixed model integration | Replaceable model infrastructure |
| Limited failure handling | Retry, additional retrieval and abstention |

## Engineering principles

- Evidence before generation.
- Preserve source provenance.
- Use the right retrieval strategy.
- Separate ingestion, retrieval, reasoning and evaluation.
- Use deterministic computation where appropriate.
- Keep models replaceable.
- Respect hardware and memory constraints.
- Prefer open ecosystems and compatible licences.
- Measure quality instead of assuming it.

# System architecture

OpenRAG is organised around independently evolving engineering layers.

| Layer | Responsibility | Status |
|---|---|---|
| Experience | User workspace and research interface | Planned |
| API and access | Application endpoints and validation | Implemented foundation |
| Persistence | Database models and migrations | Implemented foundation |
| Source ingestion | PDF/TXT upload and extraction | Implemented |
| Knowledge processing | Normalisation, chunking and enrichment | Planned |
| Retrieval intelligence | Hybrid retrieval and reranking | Planned |
| Model infrastructure | Model registry and inference | Planned |
| Agent orchestration | Specialist workflows | Planned |
| Independent evaluation | Grounding and citation verification | Planned |
| Observability | Tracing and operational monitoring | Planned |

## Target component architecture

```mermaid
flowchart TB
    USER["User / Client"]
    API["FastAPI Application"]

    subgraph APP["Application Layer"]
        KB["Knowledge Base Management"]
        DOC["Document Management"]
        QUERY["Query Orchestration"]
    end

    subgraph ENGINE["Knowledge Intelligence"]
        INGEST["Source Ingestion"]
        PROCESS["Knowledge Processing"]
        RETRIEVE["Retrieval Engine"]
        AGENTS["Specialist Execution"]
        EVALUATE["Independent Evaluation"]
    end

    subgraph INFRA["Infrastructure"]
        DB[("Relational Database")]
        STORAGE[("Object Storage")]
        VECTOR[("Vector Index")]
        LEXICAL[("Lexical Index")]
        GRAPH[("Knowledge Graph")]
        MODELS["Model Runtime"]
    end

    USER --> API
    API --> KB
    API --> DOC
    API --> QUERY
    DOC --> INGEST
    INGEST --> STORAGE
    INGEST --> DB
    INGEST --> PROCESS
    PROCESS --> VECTOR
    PROCESS --> LEXICAL
    PROCESS --> GRAPH
    QUERY --> RETRIEVE
    RETRIEVE --> VECTOR
    RETRIEVE --> LEXICAL
    RETRIEVE --> GRAPH
    RETRIEVE --> AGENTS
    AGENTS --> MODELS
    AGENTS --> EVALUATE
    EVALUATE --> QUERY
```

This represents the target architecture. Not all components are implemented.
 
## Interactive 3D architecture explorer

The repository also includes a desktop 3D explorer for inspecting the target architecture layer by layer. It is a local visualization tool, not a browser-embedded experience or a live view of running services.

**Source:** [`project-visuals/live-3d/main.py`](project-visuals/live-3d/main.py) · **Architecture data:** [`live-architecture.json`](project-visuals/config/live-architecture.json) · **Run instructions:** [Project visuals guide](project-visuals/README.md#interactive-3d-explorer)

The explorer reads layer and component definitions from JSON, renders the stack with Pygame and ModernGL, and supports camera movement, layer isolation, component inspection, and exploded/assembled views. Layer statuses describe the documented target architecture; they are not inferred from runtime telemetry.

| Interaction | Control |
|---|---|
| Rotate the architecture | Click and drag |
| Zoom | Mouse wheel |
| Inspect a component | Click a component |
| Explode / assemble layers | Space |
| Isolate a layer | 1–8 |
| Show all layers | 0 |
| Toggle auto-rotation | A |
| Reset camera | R |
| Exit | Esc |

The renderer requires a desktop environment with an OpenGL 3.3-capable context. GitHub's README renderer cannot execute the interactive OpenGL application, so the source and run instructions are provided rather than presenting a non-interactive image as a live demo.



# The knowledge journey

## 01 — Source acquisition

**Implemented foundation: PDF and TXT.**

The initial ingestion layer accepts documents and associates them with a knowledge base.

Planned source connectors:

| Source | Intended processing |
|---|---|
| PDF and text | Text extraction and metadata |
| Office documents | Content and table extraction |
| Websites | Crawling and refresh |
| Images | OCR and visual understanding |
| CSV and spreadsheets | Schema discovery |
| Databases | Schema-aware querying |
| Audio | Transcription |
| Video | Frame extraction and timestamped evidence |

## 02 — Extraction and validation

**Implemented foundation: PDF and TXT.**

The current backend supports:

- PDF and TXT uploads.
- File-extension validation.
- PDF signature validation.
- UTF-8 validation for text files.
- 10 MB upload limit.
- UUID-based stored filenames.
- PDF extraction through `pypdf`.
- Document processing status.
- Extraction error tracking.

### Current document lifecycle

```mermaid
stateDiagram-v2
    [*] --> PENDING
    PENDING --> PROCESSING
    PROCESSING --> COMPLETED
    PROCESSING --> FAILED
    FAILED --> [*]
    COMPLETED --> [*]
```

## 03 — Knowledge transformation

**Planned**

```mermaid
flowchart LR
    A["Extracted content"]
    B["Normalisation"]
    C["Classification"]
    D["Chunking"]
    E["Metadata enrichment"]
    F["Embedding"]
    G["Indexing"]

    A --> B --> C --> D --> E --> F --> G
```

### Chunking strategies

| Strategy | Intended application |
|---|---|
| Fixed-size | General-purpose text |
| Recursive | Structured text |
| Semantic | Conceptually related passages |
| Section-aware | Reports and technical documentation |
| Table-aware | Tabular content |
| Hierarchical | Long documents |

A chunk should retain source identity, section information and location metadata.

## 04 — Knowledge provenance

**Planned**

OpenRAG distinguishes:

- Original source material.
- Extracted content.
- Normalised content.
- Derived knowledge.
- Curated knowledge.
- Independently verified knowledge.

Illustrative target record:

```json
{
  "knowledge_id": "knowledge-identifier",
  "source_id": "source-identifier",
  "source_type": "document",
  "source_location": {
    "page": 12,
    "section": "Architecture"
  },
  "content_version": "1",
  "verification_status": "unverified"
}
```

OpenRAG also plans to explore interoperability with [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format).

# Retrieval intelligence

**Planned**

Retrieval should be selected according to the query and the evidence required.

```mermaid
flowchart TB
    Q["User Query"]
    PLAN["Query Analysis"]

    Q --> PLAN

    PLAN --> VECTOR["Semantic Retrieval"]
    PLAN --> LEXICAL["Lexical Retrieval"]
    PLAN --> STRUCTURED["Structured Query"]
    PLAN --> GRAPH["Graph Retrieval"]

    VECTOR --> FUSION["Candidate Fusion"]
    LEXICAL --> FUSION
    STRUCTURED --> FUSION
    GRAPH --> FUSION

    FUSION --> RERANK["Reranking"]
    RERANK --> CONTEXT["Evidence Selection"]
```

| Method | Strength | Trade-off |
|---|---|---|
| Vector search | Semantic similarity | Can miss exact identifiers |
| Lexical search | Exact terminology | Limited semantic understanding |
| Hybrid retrieval | Multiple matching strategies | Fusion and tuning required |
| Graph retrieval | Entity relationships | Graph construction required |
| Structured querying | Exact filtering and calculations | Requires schemas and controls |

### Candidate retrieval technologies

| Technology | Potential role |
|---|---|
| ChromaDB | Initial vector-store candidate |
| Qdrant | Dedicated vector database |
| pgvector | PostgreSQL vector integration |
| FAISS | Similarity-search library |
| OpenSearch | Lexical and broader search |

Technology selection requires representative workload benchmarks.

## Reranking

```mermaid
flowchart LR
    A["Query"] --> B["Initial retrieval"]
    B --> C["Candidate evidence"]
    C --> D["Reranker"]
    D --> E["Ranked evidence"]
    E --> F["Context selection"]
```

Candidate models include BGE rerankers and compatible open-weight cross-encoders.

## GraphRAG

Graph-based retrieval complements vector and lexical search. It is intended for questions involving relationships between entities, documents, processes and concepts.

# Specialist intelligence and orchestration

**Planned**

| Team | Responsibility |
|---|---|
| Document intelligence | Understand document content and structure |
| Retrieval intelligence | Find and rank supporting knowledge |
| Research intelligence | Investigate sources and information gaps |
| Analytics intelligence | Execute structured queries and calculations |
| Reasoning intelligence | Decompose problems and coordinate tasks |
| Generation intelligence | Synthesize the response |
| Evaluation intelligence | Independently verify the result |

## Orchestration workflow

```mermaid
flowchart TD
    USER["Incoming question"]
    CLASSIFY["Classify intent and complexity"]
    PLAN["Build execution plan"]

    USER --> CLASSIFY --> PLAN

    PLAN --> DOC["Document intelligence"]
    PLAN --> RET["Retrieval intelligence"]
    PLAN --> RESEARCH["Research intelligence"]
    PLAN --> ANALYTICS["Analytics intelligence"]

    DOC --> SYNTH["Evidence synthesis"]
    RET --> SYNTH
    RESEARCH --> SYNTH
    ANALYTICS --> SYNTH

    SYNTH --> REASON["Reasoning and generation"]
    REASON --> EVAL["Independent evaluation"]

    EVAL -->|Accepted| RESPONSE["Final response"]
    EVAL -->|More evidence| RET
    EVAL -->|Rejected| ABSTAIN["Retry or abstain"]
```

Frameworks under consideration:

| Framework | Potential role |
|---|---|
| LangChain | Model and retrieval integrations |
| LangGraph | Stateful workflow orchestration |
| Deep Agents | Advanced planning and delegation |
| MCP | Tool and context interoperability |

These are candidates, not currently integrated backend dependencies.

# Independent evaluation engine

**Planned — Core architectural principle**

Generation and evaluation should be separate responsibilities.

| Dimension | Evaluation question |
|---|---|
| Retrieval relevance | Did retrieval find useful evidence? |
| Evidence coverage | Is the question sufficiently supported? |
| Grounding | Are claims supported by context? |
| Citation validity | Do references point to the correct evidence? |
| Completeness | Does the response address the question? |
| Consistency | Does the response contradict evidence? |
| Safety | Does it comply with relevant constraints? |
| Answer quality | Is the result useful and clear? |

## Evaluation loop

```mermaid
flowchart TD
    EVIDENCE["Retrieved evidence"]
    GENERATE["Generate candidate response"]
    VERIFY["Independent evaluation"]

    EVIDENCE --> GENERATE --> VERIFY

    VERIFY --> DECISION{"Quality decision"}

    DECISION -->|Accepted| FINAL["Return response"]
    DECISION -->|Insufficient evidence| MORE["Retrieve additional evidence"]
    DECISION -->|Correctable issue| REVISE["Regenerate response"]
    DECISION -->|Unresolvable| ABSTAIN["Abstain with explanation"]

    MORE --> GENERATE
    REVISE --> VERIFY
```

The evaluator should not simply ask the generator whether its own answer is correct.

# Model and inference infrastructure

**Planned**

OpenRAG follows an open-source-first model strategy.

| Task | Candidate model families |
|---|---|
| Embeddings | BGE, E5 |
| Reranking | BGE reranker and compatible cross-encoders |
| Language tasks | Qwen, Llama, Mistral and other compatible models |
| Vision | Open-weight vision-language models |
| Speech | Whisper-family models |
| OCR | PaddleOCR and alternatives |

### Inference runtime evaluation

| Runtime | Primary consideration |
|---|---|
| MLX / MLX-LM | Apple Silicon optimisation |
| llama.cpp | Local inference and quantisation |
| Ollama | Local model management |
| vLLM | High-throughput serving on supported hardware |

Model selection must consider licence, performance, context window, quantisation, memory and hardware compatibility.

The development environment includes Apple Silicon with 32 GB unified memory. Model lifecycle management and resource-aware scheduling are therefore important.

# Engineering the platform

## Current backend foundation

| Component | Technology | Purpose |
|---|---|---|
| API | FastAPI | REST API |
| Language | Python 3.13 | Backend |
| Validation | Pydantic | Data validation |
| ORM | SQLAlchemy 2 | Database interaction |
| Migrations | Alembic | Schema versioning |
| Development database | SQLite | Local persistence |
| PDF extraction | pypdf | PDF text extraction |
| File upload | python-multipart | Multipart handling |
| Testing | pytest and httpx | API and service tests |
| Linting | Ruff | Static checks and formatting |

## Current capabilities

- FastAPI application.
- Environment-based configuration.
- Health endpoint.
- Knowledge-base creation and listing.
- PDF and TXT document upload.
- File validation and storage.
- Document ingestion and extraction.
- Extracted-text retrieval.
- Processing status and error tracking.
- SQLAlchemy models and Alembic migrations.
- Automated backend tests.

## API surface

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/knowledge-bases` | Create knowledge base |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload document |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Extract document text |
| GET | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

Interactive API documentation is available at `/docs` when the backend is running.

## Implemented ingestion sequence

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Storage
    participant Database
    participant Extractor

    Client->>API: Upload PDF or TXT
    API->>API: Validate file
    API->>Storage: Save source file
    API->>Database: Create pending document
    API-->>Client: Document metadata

    Client->>API: Request ingestion
    API->>Database: Mark processing
    API->>Extractor: Extract text
    Extractor-->>API: Extracted content

    alt Extraction succeeds
        API->>Database: Save text and completed status
    else Extraction fails
        API->>Database: Save error and failed status
    end

    API-->>Client: Processing result
```

This describes the current synchronous ingestion flow. Background workers are future work.

# Technology decisions

Technology choices should be based on component responsibilities, not popularity.

## API framework

| Option | Strength | Trade-off |
|---|---|---|
| FastAPI | Typed APIs, async support and OpenAPI | Requires deliberate service organisation |
| Django | Mature integrated framework | Broader framework surface |
| Flask | Lightweight | More infrastructure must be assembled |

**Current direction:** FastAPI.

## Persistence

| Option | Strength | Trade-off |
|---|---|---|
| SQLite | Simple local development | Limited concurrency for some workloads |
| PostgreSQL | Mature relational database | Operational requirements |
| PostgreSQL + pgvector | Relational and vector integration | Index and query tuning |

**Current direction:** SQLite for development; PostgreSQL is a production candidate.

## Workflow orchestration

| Option | Intended use |
|---|---|
| LangChain | Reusable integrations |
| LangGraph | Stateful controlled execution |
| Deep Agents | Advanced planning |
| Custom Python services | Deterministic business logic |

Use abstractions where they protect replaceability. Avoid abstractions that add complexity without measurable benefit.

# Data architecture

The target architecture separates source files, metadata, extracted content, indexes and derived knowledge.

| Data category | Intended storage |
|---|---|
| Original files | Object or filesystem storage |
| Knowledge-base metadata | Relational database |
| Document metadata | Relational database |
| Extracted content | Relational or document storage |
| Embeddings | Vector index |
| Exact-term indexes | Lexical search engine |
| Entity relationships | Graph store |
| Execution traces | Observability store |

The initial implementation uses local file storage and a relational database.

# Security and reliability

Planned controls:

- File type and size validation.
- Safe file naming and storage.
- Authentication and authorisation.
- Knowledge-base access boundaries.
- Permission-aware retrieval.
- Input validation.
- Prompt-injection-aware source handling.
- Tool execution controls.
- Secret management.
- Audit logging.
- Rate limiting.
- Resource and timeout limits.
- Data retention and deletion policies.

A failed operation must not silently become a successful result.

Each stage should have defined inputs and outputs, explicit status, bounded execution, useful errors and traceable execution identity.

# Testing and quality engineering

| Test category | Validation objective |
|---|---|
| Unit tests | Service correctness |
| API tests | Endpoint contracts |
| Integration tests | Database and storage |
| Ingestion tests | Extraction and lifecycle |
| Retrieval tests | Recall and ranking |
| Evaluation tests | Grounding and citations |
| Security tests | Access and malicious inputs |
| Performance tests | Latency and resources |
| Regression tests | Prevent recurring failures |

Metrics under consideration:

- Retrieval Recall@K.
- Precision@K.
- Mean Reciprocal Rank.
- nDCG.
- Context relevance.
- Faithfulness and groundedness.
- Citation correctness.
- Answer completeness.
- End-to-end latency.
- Resource consumption.

No benchmark results are claimed yet.

# Engineering roadmap

```mermaid
flowchart LR
    A["01<br/>Platform foundation"]
    B["02<br/>Knowledge intelligence"]
    C["03<br/>Connected knowledge"]
    D["04<br/>Multimodal intelligence"]
    E["05<br/>Agentic intelligence"]
    F["06<br/>Production intelligence"]

    A --> B --> C --> D --> E --> F
```

| Phase | Scope | Status |
|---|---|---|
| 01. Platform foundation | API, database, knowledge bases, PDF/TXT ingestion | Implemented foundation |
| 02. Knowledge intelligence | Chunking, embeddings, retrieval and reranking | Planned |
| 03. Connected knowledge | Web research and persistent website ingestion | Planned |
| 04. Multimodal intelligence | Images, OCR, tables, audio and video | Planned |
| 05. Agentic intelligence | Model routing, specialist teams and evaluation | Planned |
| 06. Production intelligence | Security, observability and deployment | Planned |

## Immediate engineering priorities

1. Define document and knowledge processing contracts.
2. Implement chunking and metadata preservation.
3. Introduce an embedding interface.
4. Integrate a vector-store adapter.
5. Build retrieval evaluation datasets.
6. Add query orchestration.
7. Establish measurable retrieval and generation baselines.

# Repository structure

```text
openrag/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── migrations/
│   ├── tests/
│   └── pyproject.toml
├── frontend/
├── docs/
│   └── architecture/
├── project-visuals/
│   ├── config/
│   ├── generator/
│   ├── templates/
│   ├── tests/
│   └── output/
├── infrastructure/
├── scripts/
├── .github/
│   └── workflows/
├── .env.example
├── .gitignore
└── README.md
```

# Getting started

## Prerequisites

- Python 3.13
- Git
- macOS, Linux or compatible Python environment

## Clone

```bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
```

## Create virtual environment

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

## Install backend

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```


## Configure environment

Return to the repository root and create the local environment file:

```bash
cd ..
cp .env.example .env
```

Review the environment configuration before starting the application.

Return to the backend directory:

```bash
cd backend
```


## Explore

- API root: `http://127.0.0.1:8000/`
- Health: `http://127.0.0.1:8000/api/v1/health`
- Swagger: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Run tests

From backend:

```bash
python -m pytest
```

## Run lint checks

```bash
python -m ruff check .
python -m ruff format --check .
```

# Project visuals

OpenRAG keeps generated diagrams and interactive architecture tooling separate from application runtime code. See the [visuals guide](project-visuals/README.md) for generation, validation and desktop explorer instructions.

Current assets:

- Architecture overview.
- Knowledge flow.
- Roadmap.
- Animated system flow.
- Animated RAG workflow.

The animations are explanatory renderings, not live runtime telemetry.

The next evolution is a reusable animation engine supporting:

- Data movement.
- Parallel operations.
- Service handoffs.
- Conditional branches.
- Failures and retries.
- Evaluation decisions.
- Provenance paths.
- Model and tool execution.

# Contributing

Contributions should include:

- A clearly defined problem.
- A proposed technical approach.
- Tests for new behaviour.
- Documentation updates.
- Licence compatibility checks.
- Evidence supporting performance or quality claims.

# Current implementation status

| Capability | Status |
|---|---|
| FastAPI application | Implemented |
| Health endpoint | Implemented |
| Knowledge-base management | Implemented |
| SQLAlchemy persistence foundation | Implemented |
| Alembic migrations | Implemented |
| PDF upload and validation | Implemented |
| TXT upload and validation | Implemented |
| Document text extraction | Implemented |
| Document processing status | Implemented |
| Chunking and embeddings | Planned |
| Vector and lexical retrieval | Planned |
| Reranking | Planned |
| Website ingestion | Planned |
| Structured-data querying | Planned |
| GraphRAG | Planned |
| Specialist orchestration | Planned |
| Independent evaluation | Planned |
| Multimodal processing | Planned |
| Production observability | Planned |

---

<div align="center">

# OpenRAG

**Building the infrastructure between information and intelligence.**

[GitHub Repository](https://github.com/Er-Devanshu/openrag) · [Issues](https://github.com/Er-Devanshu/openrag/issues)

</div>
