
<div align="center">

<img src="docs/assets/openrag-hero.svg" alt="OpenRAG — Your knowledge, connected" width="100%">

<p>
  <img src="https://img.shields.io/badge/Status-Active%20Development-0F766E?style=flat-square" alt="Active development">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.13">
  <img src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/AI-LangChain%20%2B%20LangGraph-1C3C3C?style=flat-square" alt="LangChain and LangGraph">
  <img src="https://img.shields.io/badge/Models-Open%20Source-16A34A?style=flat-square" alt="Open source models">
  <img src="https://img.shields.io/badge/Deployment-Local--First-4F46E5?style=flat-square" alt="Local first">
</p>

# OpenRAG

### An open-source, multimodal knowledge intelligence platform.

Connect documents, websites, images, structured data and other knowledge sources. Coordinate specialist models and agents. Retrieve evidence, evaluate answers and produce traceable intelligence.

**Not just a chatbot. A modular AI knowledge system.**

[Architecture](#-architecture) · [Capabilities](#-capabilities) · [Technology](#-technology-stack) · [Roadmap](#-roadmap) · [Getting Started](#-getting-started)

</div>

---

## 01 — The vision

Most RAG applications follow a relatively simple pattern:

`Upload document → Retrieve chunks → Ask LLM → Generate answer`

OpenRAG is being designed to go further.

The goal is to build a platform that can understand information from multiple sources and modalities, organize it into reusable knowledge, select the right retrieval strategy, coordinate specialist models and agents, and independently evaluate the results.

A knowledge base should not be limited to uploaded PDFs. It should be able to combine internal documents, public websites, images, spreadsheets, databases and other supported sources.

The platform should also distinguish between information that is merely available, information that is relevant, and information that has been verified.

### The OpenRAG principles

| Principle | What it means |
|---|---|
| Multi-source knowledge | Combine uploaded files, web sources, databases and other connectors. |
| Multimodal understanding | Work towards text, images, tables, audio and video. |
| Evidence-first retrieval | Connect answers to the underlying evidence and provenance. |
| Source-aware intelligence | Let users configure source priorities independently of trust and reliability. |
| Specialist execution | Assign different tasks to appropriate models, agents and deterministic tools. |
| Independent evaluation | Validate retrieval, reasoning, citations and answer quality. |
| Open-source models | Build around open-weight models and self-hosted inference. |
| Modular architecture | Keep models, storage, retrieval and orchestration replaceable. |

## 02 — What OpenRAG is designed to become

OpenRAG brings together seven major capabilities.

| Capability | Purpose |
|---|---|
| Knowledge ingestion | Collect information from documents, websites and connected sources. |
| Document intelligence | Extract, classify, normalize and enrich information. |
| Knowledge management | Maintain provenance, trust, freshness, relationships and versions. |
| Retrieval intelligence | Search using semantic, lexical, hybrid and graph-based strategies. |
| Multi-model orchestration | Assign work to specialist models and agents. |
| Evaluation and quality | Validate evidence, accuracy, citations and safety. |
| Knowledge interface | Deliver answers, research reports, analytics and source exploration. |

These are architectural goals. They are not all implemented in the current repository.

## 03 — Architecture

The platform is organized into independent layers with explicit interfaces.

```mermaid
flowchart TB
    USER["User / Application"]

    subgraph SOURCE["1. Knowledge Sources"]
        DOC["Documents"]
        WEB["Internet / Websites"]
        IMG["Images / Diagrams"]
        TAB["Spreadsheets / Databases"]
        AV["Audio / Video"]
    end

    subgraph INGEST["2. Multimodal Ingestion"]
        CON["Source Connectors"]
        EXT["Extraction / OCR / Transcription"]
        NORM["Normalization / Metadata"]
    end

    subgraph KNOW["3. Knowledge Management"]
        OKF["OKF-compatible Knowledge"]
        PROV["Provenance / Trust / Freshness"]
        GRAPH["Entity and Relationship Graph"]
    end

    subgraph RET["4. Retrieval Intelligence"]
        VEC["Vector Search"]
        LEX["Lexical Search"]
        HYB["Hybrid Retrieval"]
        GR["Graph Retrieval"]
        RANK["Reranking / Fusion"]
    end

    subgraph AGENT["5. Model and Agent Intelligence"]
        ORCH["LangGraph Orchestrator"]
        RES["Research Specialist"]
        ANA["Analytics Specialist"]
        REA["Reasoning Specialist"]
        GEN["Generation Specialist"]
    end

    subgraph EVAL["6. Independent Evaluation"]
        E1["Evidence Evaluator"]
        E2["Grounding and Citation Evaluator"]
        E3["Quality and Safety Evaluator"]
    end

    OUT["7. Evidence-backed Response"]

    USER --> CON
    DOC --> CON
    WEB --> CON
    IMG --> CON
    TAB --> CON
    AV --> CON

    CON --> EXT --> NORM --> OKF
    OKF --> PROV
    OKF --> GRAPH

    USER --> ORCH
    PROV --> VEC
    PROV --> LEX
    GRAPH --> GR

    VEC --> HYB
    LEX --> HYB
    GR --> RANK
    HYB --> RANK

    ORCH --> RES
    ORCH --> ANA
    ORCH --> REA
    RANK --> REA
    RES --> REA
    ANA --> REA
    REA --> GEN

    GEN --> E1 --> E2 --> E3
    E3 --> OUT
    E2 -. "Insufficient evidence" .-> ORCH
```

### Architectural boundaries

| Layer | Owns |
|---|---|
| Source connectors | External source access and ingestion contracts |
| Document intelligence | Extraction, normalization, classification and chunking |
| Knowledge management | Provenance, trust, versions and OKF representation |
| Retrieval | Candidate generation, ranking, filtering and graph traversal |
| Agent orchestration | Workflow state, routing, execution and retries |
| Evaluation | Quality checks, thresholds and acceptance decisions |
| Application API | Authentication, authorization and user-facing contracts |

The API should not contain model-specific implementation logic. Model execution and retrieval should be accessed through dedicated services and adapters.

## 04 — Knowledge sources

OpenRAG is intended to support multiple source types within one knowledge base.

| Source type | Examples | Planned processing |
|---|---|---|
| Documents | PDF, TXT, DOCX, PPTX | Extraction, normalization and chunking |
| Images | PNG, JPEG, screenshots | OCR, visual understanding and metadata |
| Websites | URLs, documentation, public pages | Fetching, parsing and indexing |
| Structured data | CSV, XLSX, SQL | Schema discovery and structured querying |
| Audio | Meetings, recordings | Transcription and segmentation |
| Video | Recordings, demonstrations | Frame extraction, transcription and timestamps |

### Two internet knowledge modes

**Live web research**

Retrieve information at query time. Useful for recent developments, external research and questions that require current information.

**Persistent web knowledge**

Allow users to add websites, documentation portals or selected domains to a knowledge base. Crawl permitted pages, index them, and refresh them according to a configurable policy.

These modes share the same evidence and provenance architecture, but have different refresh and freshness requirements.

### Source priority and trust are separate

Users should be able to configure the importance of different source categories.

For example:

| Source category | Example priority |
|---|---:|
| Internal documents | 50% |
| Internet sources | 20% |
| Images and diagrams | 15% |
| Structured data | 15% |

These percentages are illustrative.

OpenRAG will distinguish:

- **Source priority:** user preference for which sources should influence retrieval.
- **Source authority:** how authoritative the source is.
- **Evidence quality:** how directly the evidence supports a claim.
- **Freshness:** how current the information is.
- **Relevance:** how closely the evidence matches the request.

A high source priority must not automatically make weak or outdated evidence trustworthy.

The retrieval engine will use these as separate ranking and policy signals, not as a single arbitrary confidence score.

## 05 — Knowledge representation: Open Knowledge Format

OpenRAG plans to support the **Open Knowledge Format (OKF)** as an interoperable representation for curated knowledge.

OKF is a vendor-neutral specification based on Markdown files with YAML frontmatter. It provides a portable way to represent knowledge that can be authored, consumed and exchanged by humans and different AI systems.

Official specification: https://github.com/open-knowledge-format/open-knowledge-format

### Why OKF?

- Portable knowledge representation.
- Human-readable Markdown.
- Structured metadata through YAML frontmatter.
- Knowledge bundles that can be versioned and exchanged.
- Separation between source data and curated knowledge.
- Interoperability across different agents and frameworks.

### How OpenRAG will use it

```text
Knowledge Base
│
├── sources/
│   ├── uploaded-documents/
│   ├── websites/
│   ├── images/
│   └── structured-data/
│
├── knowledge/
│   ├── concepts/
│   ├── policies/
│   ├── processes/
│   └── entities/
│
├── provenance/
│   ├── source-records/
│   ├── verification/
│   └── versions/
│
└── indexes/
    ├── vector/
    ├── lexical/
    └── graph/
```

This is a conceptual organization, not a claim that every directory is part of the OKF specification.

OpenRAG will retain original source evidence separately from generated and curated knowledge. OKF compatibility will be implemented against the published specification version selected during development.

**Trust rule:** generated knowledge must not automatically become verified knowledge. Provenance and verification state must remain explicit.

## 06 — Retrieval intelligence

OpenRAG will support multiple retrieval strategies rather than relying on vector similarity alone.

| Retrieval strategy | Purpose |
|---|---|
| Semantic search | Find conceptually related evidence |
| Lexical search | Find exact terms, identifiers and phrases |
| Hybrid retrieval | Combine semantic and lexical candidates |
| Metadata filtering | Restrict by date, source, type or permissions |
| Reranking | Improve candidate ordering |
| Graph retrieval | Follow relationships between entities and concepts |
| Query expansion | Improve retrieval for ambiguous or complex questions |
| Query decomposition | Break complex requests into smaller retrieval tasks |

### GraphRAG

Graph-based retrieval will be introduced as a complementary strategy.

For example:

```text
Factory
   |
   +---- contains ----> Machine A
                           |
                           +---- has issue ----> Bearing Failure
                           |
                           +---- documented in -> Maintenance Report
                           |
                           +---- contributes to -> Production Downtime
```

This makes it possible to answer questions involving relationships across documents, structured records and other evidence.

Graph retrieval will not replace vector or lexical retrieval. The orchestrator will select the appropriate strategy based on the question and knowledge available.

## 07 — Multi-model and multi-agent intelligence

OpenRAG is designed around specialist execution rather than requiring one LLM to perform every task.

LangChain provides model and tool abstractions. LangGraph provides explicit workflow orchestration. Deep Agents provides a higher-level harness for more complex tasks such as planning, delegation and context management.

### The open-source LangChain stack

| Component | Responsibility | Adoption |
|---|---|---|
| LangChain | Model, tool and agent abstractions | Core framework |
| LangGraph | Stateful workflow orchestration | Core runtime |
| Deep Agents | Planning, subagents and long-running tasks | Advanced phase |
| LangChain integrations | Provider and infrastructure adapters | Selective |
| MCP integrations | Standardized external tool connections | Later phase |

Official resources:

- LangChain: https://docs.langchain.com/oss/python/langchain/overview
- LangGraph: https://docs.langchain.com/oss/python/langgraph/overview
- Deep Agents: https://docs.langchain.com/oss/python/deepagents/overview

**Open-source ecosystem policy:** OpenRAG will not depend on LangSmith hosted services, managed agent runtimes or proprietary model APIs as mandatory infrastructure.

### Specialist teams

| Team | Responsibilities |
|---|---|
| Document Intelligence | Extraction, OCR, classification and enrichment |
| Retrieval Intelligence | Search, filtering, fusion and reranking |
| Research | Multi-source investigation and evidence gathering |
| Analytics | Structured data analysis and deterministic computation |
| Reasoning | Evidence synthesis and complex question handling |
| Generation | Response construction and citations |
| Evaluation | Independent quality and safety validation |

A team does not necessarily require a separate LLM. It may use a specialist model, a deterministic tool or a combination of both.

### Model strategy

OpenRAG will use a model registry and routing layer to select appropriate models by task.

The model strategy includes:

1. Start with established open-weight models.
2. Benchmark candidate models against representative tasks.
3. Select models according to quality, latency, memory and licensing.
4. Fine-tune only where evaluation demonstrates a meaningful benefit.
5. Keep model execution behind replaceable adapters.

Training a foundation model from scratch is outside the initial scope.

## 08 — Independent evaluation

Evaluation is a first-class subsystem, not an optional final step.

The system should not assume that a fluent response is a correct response, nor should one generation model be the sole judge of its own output.

### Evaluator responsibilities

| Evaluator | Responsibility |
|---|---|
| Retrieval evaluator | Check whether relevant evidence was retrieved |
| Relevance evaluator | Check whether evidence addresses the request |
| Grounding evaluator | Check whether claims are supported |
| Citation evaluator | Check whether citations support the associated claims |
| Hallucination evaluator | Identify unsupported assertions |
| Completeness evaluator | Check whether important parts of the question were answered |
| Safety evaluator | Apply safety and policy checks |
| Final quality evaluator | Decide whether the response meets acceptance criteria |

### Evaluation workflow

```mermaid
flowchart TD
    A["Candidate answer"] --> B["Evidence validation"]
    B --> C["Grounding and citation checks"]
    C --> D["Quality and safety checks"]
    D --> E{"Acceptance criteria met?"}
    E -->|Yes| F["Return answer"]
    E -->|No| G{"Retry budget available?"}
    G -->|Yes| H["Identify failure"]
    H --> I["Improve retrieval or generation"]
    I --> A
    G -->|No| J["Return qualified answer or abstain"]
```

The evaluator may reject an answer, request more evidence or trigger another generation attempt. Retry budgets and explicit acceptance thresholds will prevent uncontrolled loops.

### Evaluation metrics

| Area | Metrics |
|---|---|
| Retrieval | Recall@K, Precision@K, MRR, nDCG |
| Generation | Faithfulness, answer relevance |
| Grounding | Claim support and citation correctness |
| Operations | Latency, throughput and resource consumption |
| Agents | Task completion, tool success and execution reliability |

Evaluation datasets and regression tests will be maintained as the platform grows.

## 09 — Technology stack

The architecture separates the application framework, model ecosystem and infrastructure.

### Backend and application

| Technology | Responsibility |
|---|---|
| Python 3.13 | Backend language |
| FastAPI | Versioned REST API |
| Pydantic v2 | Validation and schemas |
| SQLAlchemy 2 | Relational ORM |
| Alembic | Database migrations |
| SQLite | Initial local metadata database |
| PostgreSQL | Planned production relational database |

### AI and orchestration

| Technology | Intended responsibility |
|---|---|
| LangChain | Model and tool abstractions |
| LangGraph | Workflow orchestration |
| Deep Agents | Advanced agent harness |
| Hugging Face ecosystem | Open model access and execution |
| MLX / MLX-LM | Local inference on Apple Silicon |
| BGE family | Embedding and reranking candidates |
| ChromaDB | Initial vector database |
| OpenTelemetry | Instrumentation and tracing |

### Knowledge and retrieval

| Technology | Intended responsibility |
|---|---|
| OKF | Portable curated knowledge representation |
| ChromaDB | Vector indexing |
| PostgreSQL | Structured metadata and relationships |
| BM25 / lexical engine | Keyword retrieval |
| Graph storage | Entity and relationship retrieval |
| Custom ranking services | Source-aware retrieval and fusion |

The graph storage and lexical engine will be selected after benchmarking the initial retrieval requirements.

### Multimodal processing

Candidate capabilities include:

- PDF and office document extraction.
- OCR and layout-aware processing.
- Image understanding and visual embeddings.
- Table extraction.
- Audio transcription.
- Video frame extraction and timestamped evidence.

The exact model and library choices will be made per modality after testing compatibility, licensing and resource requirements.

### Frontend

| Technology | Responsibility |
|---|---|
| Next.js | Application framework |
| React | UI |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| shadcn/ui | Interface components |

### Testing and quality

| Technology | Responsibility |
|---|---|
| Pytest | Backend tests |
| HTTPX | API tests |
| Ruff | Python linting and formatting |
| TypeScript checks | Frontend type safety |
| Evaluation datasets | Retrieval and generation quality |
| OpenTelemetry | Instrumentation |

## 10 — Local-first and open-source model policy

OpenRAG is designed to prioritize open-source software, open-weight models and self-hosted infrastructure.

The project will avoid mandatory dependencies on proprietary model APIs.

### Local development

The initial development environment targets Apple Silicon.

The inference architecture will be adapter-based so that the model runtime can change without rewriting the RAG pipeline.

### Resource management

Multiple specialist models do not need to be loaded simultaneously.

OpenRAG will progressively introduce:

- Model registry.
- Task-based model routing.
- Model loading and unloading.
- Memory-aware scheduling.
- Concurrency controls.
- Inference profiling.

### Model selection policy

Before adopting a model, evaluate:

- License and usage restrictions.
- Task-specific quality.
- Context length.
- Memory requirements.
- Inference latency.
- Quantization support.
- Runtime compatibility.
- Reproducibility.

The project will document model licenses separately from the software license of OpenRAG.

## 11 — Development status

The repository currently contains the initial backend foundation and document ingestion workflow.

The following table distinguishes implemented functionality from planned capabilities.

| Capability | Status |
|---|---|
| FastAPI application and health endpoint | Implemented |
| SQLAlchemy and Alembic foundation | Implemented |
| Knowledge Base create/list APIs | Implemented |
| PDF/TXT upload | Implemented |
| Local file storage | Implemented |
| PDF/TXT text extraction | Implemented |
| Ingestion status and error handling | Implemented |
| Document chunking and provenance | Next |
| LangChain integration | Planned |
| LangGraph workflows | Planned |
| Embedding generation | Planned |
| ChromaDB indexing | Planned |
| Hybrid retrieval and reranking | Planned |
| Internet source connectors | Planned |
| OKF compatibility | Planned |
| Multimodal ingestion | Planned |
| GraphRAG | Planned |
| Specialist model routing | Planned |
| Independent evaluators | Planned |
| Deep Agents | Planned |
| Frontend | Planned |
| Authentication and authorization | Planned |
| Production deployment | Planned |

### Last recorded verification

The last recorded development checks included:

- Alembic migration `0002 (head)`.
- Ruff checks passing.
- 11 pytest tests passing.
- PDF ingestion completing successfully.
- Extracted text retrieved through the API.

These are historical development results, not a claim that the current repository has been freshly tested or is production-ready.

## 12 — Roadmap

The roadmap prioritizes a reliable foundation before introducing complex multi-agent behavior.

```mermaid
flowchart TD
    P0["00 · Repository foundation"]
    P1["01 · Backend and metadata"]
    P2["02 · Document ingestion"]
    P3["03 · Document intelligence and chunking"]
    P4["04 · Embedding and vector indexing"]
    P5["05 · Retrieval and reranking"]
    P6["06 · LangChain and LangGraph integration"]
    P7["07 · Local model inference"]
    P8["08 · Grounded RAG and citations"]
    P9["09 · Web and multi-source knowledge"]
    P10["10 · OKF and knowledge management"]
    P11["11 · Multimodal ingestion"]
    P12["12 · GraphRAG"]
    P13["13 · Specialist agents and model routing"]
    P14["14 · Independent evaluation"]
    P15["15 · Frontend and user experience"]
    P16["16 · Security and governance"]
    P17["17 · Fine-tuning and optimization"]
    P18["18 · Production deployment"]

    P0 --> P1 --> P2 --> P3 --> P4 --> P5
    P5 --> P6 --> P7 --> P8 --> P9
    P9 --> P10 --> P11 --> P12 --> P13
    P13 --> P14 --> P15 --> P16 --> P17 --> P18

    classDef done fill:#DCFCE7,stroke:#16A34A,color:#14532D
    classDef next fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A
    classDef future fill:#F1F5F9,stroke:#94A3B8,color:#334155

    class P0,P1,P2 done
    class P3 next
    class P4,P5,P6,P7,P8,P9,P10,P11,P12,P13,P14,P15,P16,P17,P18 future
```

| Phase | Milestone | Status |
|---|---|---|
| 00–02 | Repository, backend and ingestion foundation | Complete |
| 03 | Document intelligence and chunking | Next |
| 04–05 | Embeddings, indexing and retrieval | Planned |
| 06–08 | LangChain, LangGraph, local inference and grounded RAG | Planned |
| 09–10 | Web sources and OKF knowledge management | Planned |
| 11–12 | Multimodal processing and GraphRAG | Planned |
| 13–14 | Specialist agents and evaluation | Planned |
| 15–16 | Frontend, security and governance | Planned |
| 17–18 | Fine-tuning, optimization and deployment | Planned |

Each milestone must include implementation, tests and documentation before the next major capability is introduced.

## 13 — Repository structure

```text
openrag/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── rag/
│   │   └── workers/
│   │
│   ├── migrations/
│   ├── tests/
│   └── pyproject.toml
│
├── frontend/
│
├── infrastructure/
│   ├── docker/
│   └── monitoring/
│
├── docs/
│   ├── architecture/
│   └── assets/
│
├── scripts/
├── .github/
│   └── workflows/
│
├── .env.example
├── .gitignore
└── README.md
```

Some directories represent planned architectural boundaries and may not yet contain implemented modules.

## 14 — Getting started

### Requirements

- Python 3.13
- Git
- macOS or another compatible Python environment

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

### 3. Configure environment variables

```bash
cp .env.example .env
```

The current root `.env.example` contains:

```dotenv
OPENRAG_APP_NAME=OpenRAG
OPENRAG_APP_VERSION=0.1.0
OPENRAG_ENVIRONMENT=development
OPENRAG_DEBUG=true
OPENRAG_API_V1_PREFIX=/api/v1
OPENRAG_DATABASE_URL=sqlite:///./openrag.db
```

### 4. Install backend dependencies

```bash
cd backend
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### 5. Run migrations

```bash
python -m alembic -c alembic.ini upgrade head
```

### 6. Start the API

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Available endpoints:

- API root: http://127.0.0.1:8000
- Health: http://127.0.0.1:8000/health
- Interactive API documentation: http://127.0.0.1:8000/docs

### 7. Run tests and quality checks

From the `backend/` directory:

```bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
```

## 15 — Current API

All versioned endpoints use the `/api/v1` prefix.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | API welcome response |
| `GET` | `/health` | Health check |
| `POST` | `/api/v1/knowledge-bases` | Create a knowledge base |
| `GET` | `/api/v1/knowledge-bases` | List knowledge bases |
| `POST` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload a document |
| `POST` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Extract document text |
| `GET` | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Retrieve extracted text |

Future API groups will cover source connectors, chunks, retrieval, chat, model configuration, agent execution and evaluation.

## 16 — Security and governance

Security must be part of the architecture, not an afterthought.

Planned controls include:

- Authentication and role-based access control.
- Knowledge-base and document ownership.
- Source-level permissions.
- Upload validation and resource limits.
- Safe handling of untrusted documents and web content.
- Prompt-injection-aware retrieval and tool execution.
- Restricted agent tools and explicit permissions.
- Sandboxed execution where code execution is required.
- Secrets management.
- Privacy-conscious logs and observability.
- Source attribution and audit trails.

Internet content and uploaded files must be treated as untrusted input. Instructions found inside a document or webpage must not automatically become instructions for an agent.

## 17 — Engineering principles

1. **Open-source first:** avoid mandatory proprietary model APIs and hosted AI infrastructure.
2. **Evidence over fluency:** a convincing answer is not necessarily a correct answer.
3. **Provenance by design:** preserve the origin and transformation history of information.
4. **Trust is explicit:** source priority and source reliability are separate.
5. **Specialization over unnecessary complexity:** use a specialist model or tool only when it improves a measurable task.
6. **Evaluation before expansion:** every new retrieval strategy or agent should be tested.
7. **Modularity over lock-in:** model providers, vector stores and orchestration boundaries should remain replaceable.
8. **Incremental engineering:** implement, test, document and verify each milestone.
9. **Honest status:** never describe planned features as implemented.

## 18 — Contributing

Issues, bug reports, architectural feedback and contributions are welcome.

For substantial changes:

1. Open an issue to discuss the proposed change.
2. Keep changes focused and preserve service boundaries.
3. Add or update tests.
4. Run Pytest and Ruff.
5. Update documentation when behavior or interfaces change.

## 19 — License and project status

OpenRAG is under active development.

The current repository contains the backend foundation and initial document ingestion workflow. The expanded multimodal, multi-source, multi-agent architecture is being developed incrementally.

**License: not yet selected.**

Until a license is added to the repository, do not assume that the code is available for unrestricted reuse.

---

<div align="center">

### OpenRAG

**Your knowledge. Connected. Evaluated. Actionable.**

An open-source effort to build a modular, evidence-first knowledge intelligence platform.

[Repository](https://github.com/Er-Devanshu/openrag) · [Issues](https://github.com/Er-Devanshu/openrag/issues)

</div>
