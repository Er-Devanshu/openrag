<div align="center">

<img src="docs/assets/openrag-hero.svg" width="100%" alt="OpenRAG">

# OpenRAG

### Open-Source Knowledge Intelligence Infrastructure

**Beyond Retrieval. Towards Evidence-Driven Intelligence.**

A modular, multimodal, model-agnostic RAG platform designed to connect heterogeneous knowledge, coordinate specialist intelligence, and deliver independently evaluated, evidence-grounded responses.

<br>

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API%20Infrastructure-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Architecture](https://img.shields.io/badge/Architecture-Modular-7764A8?style=flat-square)](#architecture)
[![Models](https://img.shields.io/badge/Models-Open--Source--First-477A65?style=flat-square)](#model-infrastructure)
[![Development](https://img.shields.io/badge/Development-Active-orange?style=flat-square)](#development-roadmap)

[Architecture](#architecture) |
[Pipeline](#knowledge-intelligence-pipeline) |
[Retrieval](#retrieval-intelligence) |
[Agents](#specialist-intelligence) |
[Evaluation](#independent-evaluation) |
[Technology](#technology-decisions) |
[Roadmap](#development-roadmap)

</div>

---

# 01. Project Overview

OpenRAG is an open-source-first knowledge intelligence platform built around an advanced Retrieval-Augmented Generation architecture.

Traditional RAG systems primarily focus on retrieving relevant document chunks and passing them to a language model.

OpenRAG takes a broader engineering approach.

It is designed to ingest information from heterogeneous sources, transform that information into reusable knowledge, select suitable retrieval strategies, coordinate specialist models and tools, and independently evaluate the resulting responses.

The objective is to build a system where the quality of an answer depends not only on the language model, but also on:

- The quality and diversity of available knowledge.
- The reliability of source information.
- The retrieval strategy.
- The relevance of supporting evidence.
- The reasoning and analytical process.
- The validity of citations.
- The quality of independent evaluation.

## The problem with conventional RAG

A conventional RAG implementation often follows this pattern:

```text
                 DOCUMENTS
                     |
                     v
                TEXT PARSING
                     |
                     v
                  CHUNKING
                     |
                     v
                 EMBEDDINGS
                     |
                     v
                VECTOR STORE
                     |
                     v
                  RETRIEVAL
                     |
                     v
                LLM GENERATION
                     |
                     v
                   ANSWER
```

This is effective for straightforward document-question-answering scenarios.

However, it creates limitations when a question requires:

1. Information from multiple source types.
2. Exact matching alongside semantic similarity.
3. Structured calculations or database queries.
4. Relationships between entities and documents.
5. Current information from external sources.
6. Multiple stages of research and reasoning.
7. Independent verification of generated claims.

OpenRAG is designed to address these limitations through a coordinated intelligence architecture.

## Core proposition

```text
                 HETEROGENEOUS KNOWLEDGE
                           |
                           v
                MULTIMODAL PROCESSING
                           |
                           v
                 KNOWLEDGE REPRESENTATION
                           |
                           v
                  RETRIEVAL INTELLIGENCE
                           |
                           v
                 SPECIALIST ORCHESTRATION
                           |
                           v
                  EVIDENCE SYNTHESIS
                           |
                           v
                INDEPENDENT EVALUATION
                           |
                           v
                 TRUSTWORTHY RESPONSE
```

> OpenRAG is not designed to make language models appear more intelligent. It is designed to make the complete knowledge and reasoning process more reliable.

---

# 02. Design Principles

| Principle | Engineering interpretation |
|---|---|
| Evidence-first | Generated claims should be supported by retrievable evidence. |
| Multi-source | Knowledge should not be limited to uploaded documents. |
| Multimodal | Each modality should have appropriate processing and retrieval. |
| Hybrid retrieval | Semantic and lexical search should complement one another. |
| Model agnostic | Models and inference engines should be replaceable. |
| Specialist execution | Tasks should be delegated to suitable models or deterministic tools. |
| Independent evaluation | Generation and evaluation should be separate responsibilities. |
| Provenance preservation | Original sources and derived knowledge must remain traceable. |
| Resource awareness | Model execution should account for available hardware. |
| Modular infrastructure | Storage, retrieval, orchestration and inference should have independent interfaces. |
| Open ecosystem | Prefer open-source software and models with compatible licences. |

---

# 03. System Architecture

OpenRAG uses a layered architecture to separate application infrastructure from knowledge processing, retrieval, inference and evaluation.

<div align="center">

<img src="project-visuals/output/architecture-overview.svg" width="100%" alt="OpenRAG system architecture">

</div>

## 3.1 Architecture layers

| Layer | Responsibility | Current state |
|---|---|---|
| Experience | User workspace, chat, research and analytics interfaces | Planned |
| API and Access | API endpoints, validation and access management | Foundation implemented |
| Persistence | Database models, metadata and source storage | Foundation implemented |
| Source Ingestion | Upload, validation and initial extraction | Initial implementation |
| Knowledge Processing | Chunking, normalization and enrichment | Planned |
| Retrieval Intelligence | Search, fusion, filtering and reranking | Planned |
| Model Infrastructure | Model registry, routing and inference | Planned |
| Agent Orchestration | Specialist workflows and tool execution | Planned |
| Independent Evaluation | Evidence validation and quality decisions | Planned |
| Observability | Metrics, tracing, monitoring and auditability | Planned |

## 3.2 Architectural boundaries

The platform follows explicit component boundaries.

```mermaid
flowchart TB
    CLIENT["Client Applications"]

    API["API Layer"]
    APP["Application Services"]

    ING["Ingestion Interface"]
    KNOW["Knowledge Processing Interface"]
    RET["Retrieval Interface"]
    MOD["Model Interface"]
    EVAL["Evaluation Interface"]

    DB[("Relational Database")]
    OBJ[("Object Storage")]
    VEC[("Vector Index")]
    LEX[("Lexical Index")]
    GRAPH[("Knowledge Graph")]

    CLIENT --> API
    API --> APP

    APP --> ING
    APP --> KNOW
    APP --> RET
    APP --> MOD
    APP --> EVAL

    ING --> OBJ
    ING --> DB

    KNOW --> DB
    KNOW --> VEC

    RET --> VEC
    RET --> LEX
    RET --> GRAPH
    RET --> DB

    MOD --> EVAL
    EVAL --> APP
```

The interfaces above describe intended architectural boundaries, not a claim that all adapters and storage systems are implemented.

### Design rule

Application services should depend on interfaces rather than specific model providers, vector databases or orchestration frameworks.

This allows infrastructure components to be replaced without redesigning the entire application.

---

# 04. Knowledge Intelligence Pipeline

The OpenRAG knowledge pipeline is designed to transform heterogeneous information into structured, searchable and traceable knowledge.

<div align="center">

<img src="project-visuals/output/openrag-rag-workflow.gif" width="100%" alt="Animated OpenRAG RAG workflow">

**From raw knowledge to evidence-grounded responses.**

</div>

## 4.1 Pipeline architecture

```mermaid
flowchart TD
    A["Knowledge Sources"]

    A --> B["Source Connectors"]
    B --> C["Content Extraction"]

    C --> D["Normalization"]
    D --> E["Classification"]
    E --> F["Chunking"]

    F --> G["Metadata Enrichment"]
    G --> H["Embedding Generation"]

    H --> I["Knowledge Storage"]

    I --> J["Vector Index"]
    I --> K["Lexical Index"]
    I --> L["Structured Knowledge"]
    I --> M["Graph Representation"]

    J --> N["Retrieval Intelligence"]
    K --> N
    L --> N
    M --> N

    N --> O["Reranking"]
    O --> P["Evidence Context"]
    P --> Q["Generation"]
    Q --> R["Independent Evaluation"]

    R -->|Accepted| S["Grounded Response"]
    R -->|Rejected| T["Additional Retrieval / Regeneration"]
    T --> R
    R -->|Insufficient Evidence| U["Abstention"]
```

## 4.2 Knowledge source adapters

Each source type should have a dedicated connector and processing strategy.

| Source | Formats | Processing |
|---|---|---|
| Documents | PDF, TXT, DOCX, PPTX | Parsing, layout extraction and chunking |
| Images | PNG, JPEG, screenshots | OCR and visual understanding |
| Websites | URLs, documentation, web pages | Crawling, parsing and indexing |
| Structured data | CSV, XLSX, SQL | Schema discovery and structured querying |
| Audio | WAV, MP3, recordings | Transcription and segmentation |
| Video | MP4, recordings | Frame extraction and timestamped evidence |

### Adapter contract

A source connector should conceptually expose a consistent interface.

```python
from typing import Protocol


class SourceConnector(Protocol):
    async def validate(self, source: object) -> bool:
        ...

    async def extract(self, source: object) -> object:
        ...

    async def get_metadata(self, source: object) -> dict:
        ...
```

The exact implementation should remain source-specific.

A PDF parser should not be forced to behave like a website crawler, and an audio transcription system should not be treated as a document parser.

## 4.3 Document processing

The intended document-processing workflow:

```mermaid
flowchart TD
    A["Uploaded Document"]
    B["File Validation"]
    C["Format Detection"]
    D["Document Extraction"]
    E["Content Validation"]
    F["Metadata Extraction"]
    G["Chunk Generation"]
    H["Index Preparation"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

Important processing requirements:

- Preserve the original file.
- Validate file type and content.
- Extract content without losing source identity.
- Maintain page and section references where available.
- Preserve metadata.
- Track processing failures.
- Make processing states explicit.
- Ensure repeated processing does not create uncontrolled duplicate records.

## 4.4 Chunking strategy

Chunking should be configurable according to the source and content structure.

Candidate strategies:

| Strategy | Suitable content |
|---|---|
| Fixed-size | General text |
| Recursive | Structured documents |
| Semantic | Conceptually related passages |
| Sentence-based | Short-form content |
| Section-aware | Reports and technical documentation |
| Table-aware | Tabular information |
| Hierarchical | Long documents and multi-level content |

Chunk configuration should consider:

- Token budget.
- Chunk overlap.
- Section boundaries.
- Semantic completeness.
- Metadata preservation.
- Retrieval granularity.

A chunk must remain traceable to its original document and location.

---

# 05. Knowledge Representation and Provenance

OpenRAG separates original source content from extracted, generated, curated and verified knowledge.

## 5.1 Conceptual knowledge organization

```text
Knowledge Base/
│
├── sources/
│   ├── documents/
│   ├── websites/
│   ├── images/
│   ├── audio/
│   ├── video/
│   └── structured-data/
│
├── extracted/
│   ├── text/
│   ├── tables/
│   ├── transcripts/
│   └── metadata/
│
├── knowledge/
│   ├── concepts/
│   ├── entities/
│   ├── processes/
│   └── relationships/
│
├── provenance/
│   ├── source-records/
│   ├── versions/
│   └── verification/
│
└── indexes/
    ├── vector/
    ├── lexical/
    └── graph/
```

This is a conceptual OpenRAG organization and not a claim that every directory is defined by an external knowledge-format specification.

## 5.2 Open Knowledge Format

OpenRAG plans to explore compatibility with the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format).

The intended direction is to support portable, human-readable and structured representations of curated knowledge.

Potential benefits:

- Knowledge portability.
- Human-readable records.
- Structured metadata.
- Versioning.
- Interoperability.
- Separation between original evidence and derived knowledge.

Implementation will follow the selected published specification version.

## 5.3 Provenance model

A knowledge record should preserve information such as:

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
  "ingested_at": "2026-12-31T00:00:00Z",
  "processing_status": "processed",
  "verification_status": "unverified"
}
```

The above is an illustrative record, not a currently implemented API response schema.

### Knowledge trust states

```mermaid
stateDiagram-v2
    [*] --> RawSource
    RawSource --> Extracted
    Extracted --> Normalized
    Normalized --> Indexed
    Indexed --> Retrieved
    Retrieved --> Curated
    Curated --> Verified
    Curated --> Rejected
    Verified --> Versioned
```

**Core rule:** Generated or summarized information must not automatically become verified knowledge.

---

# 06. Retrieval Intelligence

Retrieval is a dedicated intelligence layer rather than a simple vector database lookup.

## 6.1 Retrieval strategies

| Strategy | Purpose |
|---|---|
| Semantic retrieval | Conceptual similarity |
| Lexical retrieval | Exact terms and identifiers |
| Hybrid retrieval | Combine semantic and lexical results |
| Metadata filtering | Apply source, date and permission constraints |
| Reranking | Improve candidate ordering |
| Graph retrieval | Retrieve connected entities and relationships |
| Structured retrieval | Query tabular and relational information |
| Query expansion | Improve retrieval coverage |
| Query decomposition | Break complex questions into subtasks |

## 6.2 Hybrid retrieval

```mermaid
flowchart TD
    Q["User Query"]

    Q --> P["Query Processing"]

    P --> V["Semantic Search"]
    P --> L["Lexical Search"]
    P --> S["Structured Search"]
    P --> G["Graph Search"]

    V --> F["Candidate Fusion"]
    L --> F
    S --> F
    G --> F

    F --> R["Reranking"]
    R --> C["Context Selection"]
    C --> E["Evidence Set"]
```

Hybrid retrieval should improve candidate coverage by combining different matching mechanisms.

Vector search is useful for semantic similarity. Lexical retrieval is useful for exact terminology, identifiers, product codes and error messages.

Neither strategy is sufficient for every query.

## 6.3 Candidate fusion

A candidate fusion layer can combine multiple retrieval result sets.

Potential approaches:

- Reciprocal Rank Fusion.
- Weighted score fusion.
- Metadata-aware ranking.
- Source-aware ranking.
- Learned ranking.

The fusion strategy should be benchmarked against representative query datasets.

## 6.4 Reranking

Reranking evaluates the relevance of candidate evidence against the actual query.

```text
Query
  |
  v
Initial Retrieval
  |
  v
Candidate Documents
  |
  v
Cross-Encoder / Reranker
  |
  v
Ranked Evidence
  |
  v
Context Selection
```

Candidate reranking models include BGE rerankers and other compatible cross-encoder models.

## 6.5 GraphRAG

Graph retrieval complements semantic and lexical search.

```mermaid
flowchart LR
    A["Organization"]
    B["Department"]
    C["Employee"]
    D["Project"]
    E["Document"]
    F["Business Process"]

    A -->|contains| B
    B -->|employs| C
    C -->|works on| D
    D -->|documented by| E
    E -->|describes| F
```

Graph relationships can help answer questions requiring connected information across multiple sources.

Graph retrieval should be selected when relationship traversal provides value, rather than being used indiscriminately for every query.

---

# 07. Query Intelligence and Orchestration

OpenRAG is designed to interpret the query before deciding how to retrieve and process information.

## 7.1 Query processing

```mermaid
flowchart TD
    A["Incoming Query"]
    B["Query Classification"]
    C["Intent Detection"]
    D["Complexity Assessment"]
    E["Source Requirement Analysis"]
    F["Retrieval Plan"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F

    F --> G["Semantic Retrieval"]
    F --> H["Lexical Retrieval"]
    F --> I["Structured Analytics"]
    F --> J["Web Research"]
    F --> K["Graph Retrieval"]
```

A simple factual question may need one retrieval operation.

A complex analytical question may require multiple retrieval operations, SQL execution, evidence synthesis and independent evaluation.

## 7.2 Query execution modes

| Query type | Execution direction |
|---|---|
| Factual | Retrieve evidence and generate a concise response |
| Comparative | Retrieve evidence from multiple sources |
| Analytical | Retrieve data and execute deterministic calculations |
| Research | Decompose query and investigate sources |
| Relational | Traverse connected entities and documents |
| Current information | Use live research where appropriate |
| Unsupported | Explain limitations or abstain |

## 7.3 Stateful workflow

LangGraph is a candidate for implementing stateful workflows.

A conceptual execution state could contain:

```python
class WorkflowState:
    query: str
    intent: str
    retrieval_plan: dict
    evidence: list
    candidate_answer: str | None
    evaluation_result: dict | None
    retry_count: int
    final_answer: str | None
```

This is an architectural example, not an existing production state model.

---

# 08. Specialist Intelligence

OpenRAG is designed around specialist responsibilities rather than expecting one general-purpose model to execute every task.

## 8.1 Intelligence teams

```mermaid
flowchart TD
    O["Orchestration Layer"]

    O --> D["Document Intelligence"]
    O --> R["Retrieval Intelligence"]
    O --> W["Research Intelligence"]
    O --> A["Analytics Intelligence"]
    O --> T["Reasoning Intelligence"]
    O --> G["Generation Intelligence"]

    D --> E["Evidence Workspace"]
    R --> E
    W --> E
    A --> E
    T --> E
    G --> E

    E --> V["Independent Evaluation"]
    V --> O
```

| Team | Responsibilities |
|---|---|
| Document Intelligence | Extraction, OCR, classification and document understanding |
| Retrieval Intelligence | Semantic, lexical, hybrid and graph retrieval |
| Research Intelligence | External research and source verification |
| Analytics Intelligence | SQL, statistical analysis and deterministic computation |
| Reasoning Intelligence | Multi-step reasoning and evidence synthesis |
| Generation Intelligence | Answer construction and citation formatting |
| Evaluation Intelligence | Grounding, relevance and quality assessment |

A team does not necessarily require a dedicated LLM.

A specialist can be implemented using:

- A dedicated model.
- A deterministic Python service.
- A database query.
- A search engine.
- A combination of models and tools.

## 8.2 Technology candidates

| Technology | Role |
|---|---|
| LangChain | Model and tool abstractions |
| LangGraph | Stateful workflow orchestration |
| Deep Agents | Advanced planning and delegation |
| MCP | External tool integration |

Official resources:

- [LangChain](https://docs.langchain.com/oss/python/langchain/overview)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)
- [Model Context Protocol](https://modelcontextprotocol.io/)

These integrations are part of the proposed architecture, not dependencies of the current backend foundation.

---

# 09. Model Infrastructure

OpenRAG follows an open-source-first model strategy.

The model layer should remain independent of the application and retrieval layers.

## 9.1 Model registry

The future model registry should maintain:

- Model identifier.
- Model family.
- Task compatibility.
- Model licence.
- Model location.
- Runtime compatibility.
- Hardware requirements.
- Quantization.
- Performance benchmarks.
- Availability state.

## 9.2 Model routing

```mermaid
flowchart TD
    A["Incoming Task"]
    B["Task Classification"]
    C["Model Registry"]
    D["Capability Matching"]
    E["Resource Availability"]
    F["Model Selection"]
    G["Inference Adapter"]
    H["Execution Result"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

Model selection should consider more than benchmark scores.

Relevant dimensions include:

- Task-specific accuracy.
- Context-window requirements.
- Memory consumption.
- Latency.
- Throughput.
- Quantization compatibility.
- Licence restrictions.
- Hardware availability.

## 9.3 Inference runtimes

| Runtime | Primary strength | Intended consideration |
|---|---|---|
| MLX / MLX-LM | Apple Silicon optimization | Local Mac inference |
| llama.cpp | Quantized model execution | Local inference |
| Ollama | Convenient model lifecycle | Optional local runtime |
| vLLM | High-throughput model serving | Future GPU infrastructure |

The runtime should be selected according to deployment environment and workload.

## 9.4 Hardware-aware execution

The development environment includes Apple Silicon hardware with 32 GB unified memory.

This makes model lifecycle management important.

OpenRAG should eventually account for:

- Model loading and unloading.
- Memory availability.
- Quantization.
- Concurrent inference.
- Model priority.
- Inference latency.
- Resource contention.

The architecture must not assume that multiple large models can remain loaded simultaneously.

---

# 10. Independent Evaluation

Evaluation is a separate intelligence responsibility.

A fluent response is not necessarily a correct response.

OpenRAG is designed to independently evaluate both retrieval quality and answer quality.

## 10.1 Evaluation dimensions

| Dimension | Validation objective |
|---|---|
| Retrieval relevance | Was useful evidence retrieved? |
| Context relevance | Does the context address the query? |
| Grounding | Are claims supported by evidence? |
| Citation correctness | Do citations point to valid supporting sources? |
| Completeness | Does the response address the full question? |
| Consistency | Are claims internally consistent? |
| Hallucination risk | Are unsupported claims present? |
| Safety | Does the answer meet applicable safety requirements? |

## 10.2 Evaluation workflow

```mermaid
flowchart TD
    A["Candidate Answer"]
    B["Evidence Validation"]
    C["Citation Validation"]
    D["Grounding Evaluation"]
    E["Completeness Evaluation"]
    F["Quality Decision"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F

    F -->|Accept| G["Final Response"]
    F -->|Reject| H["Additional Evidence"]
    H --> I["Regeneration"]
    I --> B

    F -->|Insufficient Evidence| J["Abstention"]
```

## 10.3 Bounded retry policy

An evaluation failure should not cause an unlimited generation loop.

The intended policy:

```python
MAX_RETRIES = 2

for attempt in range(MAX_RETRIES + 1):
    answer = generate_response(
        query=query,
        evidence=evidence,
    )

    evaluation = evaluate_response(
        query=query,
        answer=answer,
        evidence=evidence,
    )

    if evaluation.accepted:
        break

    if attempt >= MAX_RETRIES:
        answer = abstain_from_unsupported_response()
        break

    evidence = retrieve_additional_evidence(
        query=query,
        previous_evidence=evidence,
        evaluation=evaluation,
    )
```

This is an illustrative control flow, not an implemented evaluation service.

## 10.4 Evaluation metrics

Potential benchmark metrics:

| Metric | Purpose |
|---|---|
| Precision@K | Relevant results among retrieved candidates |
| Recall@K | Coverage of relevant evidence |
| MRR | Position of the first relevant result |
| NDCG | Quality of ranked retrieval results |
| Faithfulness | Evidence support for generated claims |
| Answer relevance | Alignment with the question |
| Citation accuracy | Correctness of references |
| Latency | Execution performance |

Evaluation thresholds should be determined using representative datasets.

---

# 11. Technology Decisions

Technology selection is based on architectural fit, maintainability, operational complexity, performance and licensing.

## 11.1 Backend framework

| Framework | Advantages | Trade-offs | Decision |
|---|---|---|---|
| FastAPI | Async support, typed validation, OpenAPI | Requires deliberate service architecture | Selected |
| Django | Mature ORM and administrative ecosystem | More framework structure | Alternative |
| Flask | Lightweight | More manual integration | Alternative |

FastAPI provides a practical foundation for Python-based AI infrastructure and typed REST interfaces.

## 11.2 Database infrastructure

| Technology | Advantages | Limitations | Intended role |
|---|---|---|---|
| SQLite | Simple local setup | Limited write concurrency | Initial database |
| PostgreSQL | Strong relational capabilities | Operational requirements | Production database |
| Redis | Fast in-memory operations | Not a primary relational database | Cache and coordination |
| Object storage | Binary storage scalability | Requires metadata management | Production file storage |

SQLite is used as the initial local persistence foundation. PostgreSQL is the production-oriented direction.

## 11.3 Vector infrastructure

| Technology | Strengths | Trade-offs | Consideration |
|---|---|---|---|
| ChromaDB | Simple local integration | Production characteristics require benchmarking | Initial candidate |
| Qdrant | Dedicated vector search | Separate service | Production candidate |
| pgvector | Relational and vector integration | Workload-specific indexing trade-offs | Unified database candidate |
| FAISS | Efficient similarity search | Persistence and metadata need additional management | Experimentation |
| OpenSearch | Search and filtering | More operational complexity | Larger workloads |

## 11.4 Embedding and reranking

| Candidate | Role |
|---|---|
| BGE embeddings | Semantic representations |
| E5 embeddings | Semantic representations |
| BGE rerankers | Candidate relevance scoring |
| Cross-encoders | Query-document relevance |

Final selection requires retrieval benchmarks.

## 11.5 Orchestration

| Technology | Role | Reason |
|---|---|---|
| LangChain | Model and tool abstraction | Integration ecosystem |
| LangGraph | Stateful orchestration | Explicit control flow |
| Deep Agents | Complex planning | Delegation and task decomposition |
| Custom Python services | Deterministic business logic | Direct control |

## 11.6 Document processing

| Technology | Role |
|---|---|
| pypdf | PDF text extraction |
| PyMuPDF | PDF layout and content processing |
| Tesseract | OCR |
| Docling | Structured document understanding |
| Whisper-compatible implementations | Audio transcription |
| OpenCV | Image and video processing |

The initial backend uses pypdf for PDF text extraction. The remaining tools are candidates for future capabilities.

## 11.7 Model runtime

| Runtime | Target environment |
|---|---|
| MLX / MLX-LM | Apple Silicon |
| llama.cpp | Local and quantized inference |
| Ollama | Local model management |
| vLLM | GPU-oriented serving |

### Technology selection principle

No framework or model should be introduced solely because it is popular.

Every significant dependency should justify its place through:

1. Technical capability.
2. Performance.
3. Maintainability.
4. Licensing.
5. Resource requirements.
6. Integration complexity.

---

# 12. Data Architecture

OpenRAG separates source content, extracted content, knowledge representations and retrieval indexes.

```mermaid
flowchart TD
    A["Source Systems"]
    B["Source Metadata"]
    C["Binary Storage"]
    D["Extraction Services"]
    E["Extracted Content"]
    F["Knowledge Processing"]

    G["Knowledge Records"]
    H["Vector Index"]
    I["Lexical Index"]
    J["Graph Index"]

    A --> B
    A --> C
    B --> D
    C --> D

    D --> E
    E --> F

    F --> G
    G --> H
    G --> I
    G --> J
```

## Persistence responsibilities

| Data | Responsibility |
|---|---|
| Application records | Knowledge bases and configuration |
| Source records | Source identity and metadata |
| Binary files | Original uploaded content |
| Extracted content | Parsed and processed information |
| Knowledge records | Curated representations |
| Search indexes | Vector, lexical and graph retrieval |
| Evaluation records | Quality decisions and metrics |

The initial implementation uses SQLAlchemy and SQLite. The future persistence architecture may introduce PostgreSQL and dedicated object storage.

---

# 13. API Architecture

The backend exposes versioned REST endpoints through FastAPI.

## Current endpoint foundation

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application health |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |
| POST | `/api/v1/knowledge-bases` | Create knowledge base |
| Document routes | `/api/v1/documents` | Initial document operations |

The exact document operations are defined by the current API router and schemas.

## API documentation

```text
http://127.0.0.1:8000/docs
```

## Future API domains

```text
/api/v1/
    knowledge-bases/
    documents/
    sources/
    ingestion/
    retrieval/
    research/
    analytics/
    models/
    agents/
    evaluation/
    system/
```

These are planned API domains, not all currently implemented endpoints.

---

# 14. Security and Governance

Security must be applied across ingestion, storage, retrieval, inference and tool execution.

| Area | Requirement |
|---|---|
| File ingestion | Validate type, content and size |
| Storage | Prevent unsafe paths and unauthorized access |
| Authentication | Verify application identity |
| Authorization | Enforce knowledge-base permissions |
| Retrieval | Apply access restrictions before generation |
| Model execution | Control resource and execution limits |
| External tools | Restrict permissions and execution scope |
| Secrets | Keep credentials outside source control |
| Provenance | Preserve source identity and history |
| Audit | Track relevant system operations |

### Critical retrieval security requirement

Unauthorized documents must not enter a model's context.

Access control must be applied before evidence is supplied to generation.

---

# 15. Observability and Reliability

The platform will eventually need observability across the entire knowledge lifecycle.

Potential metrics:

```text
INGESTION
    upload_success
    extraction_duration
    extraction_failures

KNOWLEDGE PROCESSING
    chunks_generated
    embedding_duration
    indexing_failures

RETRIEVAL
    retrieval_latency
    candidates_retrieved
    reranking_latency

INFERENCE
    model_load_duration
    inference_latency
    memory_consumption

EVALUATION
    grounding_score
    citation_accuracy
    retry_count
    abstention_rate
```

Reliability requirements include:

- Explicit processing states.
- Bounded retries.
- Recoverable long-running jobs.
- Idempotent operations where appropriate.
- Source provenance preservation.
- Failure isolation.
- Structured logging.
- Traceable evaluation decisions.

---

# 16. Testing Strategy

OpenRAG uses a layered testing strategy.

| Test type | Objective |
|---|---|
| Unit | Validate individual components |
| API | Validate endpoint behaviour |
| Database | Validate persistence |
| Ingestion | Validate extraction and file handling |
| Retrieval | Measure relevance and ranking |
| Model | Validate task-specific behaviour |
| Evaluation | Validate grounding and quality decisions |
| Integration | Validate component interactions |
| Performance | Measure throughput and latency |
| Security | Validate access restrictions and unsafe inputs |

The current backend includes tests for health, knowledge bases and initial document ingestion.

The project-visuals subsystem includes generator tests and deterministic output validation.

---

# 17. Development Roadmap

<div align="center">

<img src="project-visuals/output/roadmap.svg" width="100%" alt="OpenRAG development roadmap">

</div>

## Phase 01 — Platform Foundation

**Status: Initial implementation**

- [x] Repository foundation.
- [x] FastAPI application.
- [x] Configuration management.
- [x] SQLAlchemy database foundation.
- [x] Alembic migrations.
- [x] Knowledge-base APIs.
- [x] Initial PDF and TXT upload.
- [x] Initial text extraction.
- [x] Backend tests.
- [x] Automated project visual generator.

## Phase 02 — Knowledge Intelligence

**Status: Planned**

- [ ] Configurable chunking.
- [ ] Metadata enrichment.
- [ ] Embedding abstraction.
- [ ] Vector database integration.
- [ ] Knowledge indexing.
- [ ] Retrieval API.
- [ ] Hybrid search.
- [ ] Reranking.
- [ ] Retrieval benchmarks.

## Phase 03 — Connected Knowledge

**Status: Planned**

- [ ] Website connectors.
- [ ] Live research.
- [ ] Persistent web knowledge.
- [ ] Structured-data ingestion.
- [ ] Source-priority configuration.
- [ ] Provenance management.
- [ ] Knowledge versioning.
- [ ] OKF compatibility.

## Phase 04 — Multimodal Intelligence

**Status: Planned**

- [ ] OCR.
- [ ] Image understanding.
- [ ] Table extraction.
- [ ] Audio transcription.
- [ ] Video processing.
- [ ] Timestamp-aware retrieval.
- [ ] Multimodal indexing.

## Phase 05 — Agentic Intelligence

**Status: Planned**

- [ ] Model registry.
- [ ] Inference adapters.
- [ ] Model routing.
- [ ] LangChain integration.
- [ ] LangGraph orchestration.
- [ ] Specialist workflows.
- [ ] Research intelligence.
- [ ] Analytics intelligence.
- [ ] GraphRAG.
- [ ] Independent evaluation.
- [ ] Retry and abstention.

## Phase 06 — Production Intelligence

**Status: Planned**

- [ ] Frontend workspace.
- [ ] Authentication.
- [ ] Authorization.
- [ ] Background processing.
- [ ] Production database.
- [ ] Object storage.
- [ ] Observability.
- [ ] Performance benchmarking.
- [ ] Security hardening.
- [ ] Deployment automation.
- [ ] End-to-end evaluation.

---

# 18. Repository Structure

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
│   │   └── main.py
│   │
│   ├── migrations/
│   │   └── versions/
│   │
│   ├── tests/
│   ├── alembic.ini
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
│       └── openrag-hero.svg
│
├── project-visuals/
│   ├── config/
│   │   └── project.json
│   ├── generator/
│   │   ├── generate.py
│   │   ├── generate_animation.py
│   │   └── generate_rag_workflow.py
│   ├── templates/
│   │   └── theme.json
│   ├── tests/
│   └── output/
│
├── scripts/
│
├── .github/
│   └── workflows/
│       └── project-visuals.yml
│
├── .env.example
├── .gitignore
└── README.md
```

Directories reserved for future capabilities may currently be empty.

---

# 19. Local Development

## Requirements

- Python 3.13
- Git
- pip

The initial backend does not require Docker or an external model runtime.

## Clone repository

```bash
git clone https://github.com/Er-Devanshu/openrag.git

cd openrag
```

## Create virtual environment

```bash
python3.13 -m venv .venv

source .venv/bin/activate
```

## Install dependencies

```bash
cd backend

python -m pip install --upgrade pip

python -m pip install -e ".[dev]"
```

## Configure environment

```bash
cp ../.env.example ../.env
```

Review the environment variables before starting the application.

Do not commit `.env` or credentials.

## Run migrations

```bash
python -m alembic -c alembic.ini upgrade head
```

## Start backend

```bash
python -m uvicorn app.main:app \
    --reload \
    --host 127.0.0.1 \
    --port 8000
```

## API documentation

```text
http://127.0.0.1:8000/docs
```

## Run tests

```bash
python -m pytest
```

## Run linting

```bash
python -m ruff check .
python -m ruff format --check .
```

---

# 20. Project Visualization System

The project-visuals subsystem is maintained separately from the application backend.

Its purpose is to make architecture, roadmap and knowledge-flow documentation reproducible.

## Generate SVG diagrams

```bash
python project-visuals/generator/generate.py
```

## Validate generated diagrams

```bash
python project-visuals/generator/generate.py --check
```

## Generate animated RAG workflow

```bash
python -m pip install "Pillow>=10,<13"

python project-visuals/generator/generate_rag_workflow.py
```

## Run visualization tests

```bash
python -m unittest discover \
    -s project-visuals/tests \
    -p "test_*.py" \
    -v
```

---

# 21. Implementation Status

OpenRAG is under active development.

The current repository contains the initial backend foundation and project documentation infrastructure. The complete intelligence architecture described in this README is the engineering direction, not a claim that all features are operational.

| Component | Status |
|---|---|
| FastAPI backend | Foundation implemented |
| API versioning | Implemented foundation |
| SQLAlchemy | Implemented foundation |
| Alembic migrations | Implemented foundation |
| Knowledge-base APIs | Initial implementation |
| PDF/TXT upload | Initial implementation |
| Document extraction | Initial implementation |
| Backend testing | Initial implementation |
| SVG diagram generation | Implemented |
| Visual generator CI | Implemented |
| Animated RAG workflow | Separate generator |
| Chunking engine | Planned |
| Embedding engine | Planned |
| Vector retrieval | Planned |
| Hybrid retrieval | Planned |
| Reranking | Planned |
| Website connectors | Planned |
| GraphRAG | Planned |
| Model registry | Planned |
| Agent orchestration | Planned |
| Independent evaluation | Planned |
| Frontend | Planned |
| Production deployment | Planned |

---

# 22. Engineering Constraints and Decisions

## Open-source-first ecosystem

OpenRAG prioritizes open-source software and models whose licences are compatible with the intended use.

The following terms are not interchangeable:

- Open-source software.
- Open-weight models.
- Permissively licensed models.
- Models allowing commercial use.

Every model and dependency must be reviewed individually.

## Local-first development

The initial development approach prioritizes reproducibility and local execution.

Infrastructure should only be introduced when it provides meaningful engineering value.

## Resource-aware inference

Model execution must account for hardware limitations, memory usage, model size and concurrency.

## Replaceable infrastructure

Database engines, vector stores, embedding models and inference runtimes should be replaceable through defined interfaces.

## Evidence over fluency

The system should prefer a transparent limitation or abstention over a confident but unsupported response.

---

# 23. Contributing

Contributions should maintain clear architectural boundaries and include appropriate tests.

Before submitting a contribution:

1. Define the problem.
2. Keep the implementation focused.
3. Add or update tests.
4. Update relevant documentation.
5. Validate formatting and linting.
6. Avoid introducing unnecessary dependencies.
7. Document architectural trade-offs.

---

# 24. Licence

The project licence is currently to be determined.

Until a licence is selected and included in the repository, users should not assume unrestricted permission to use, modify or redistribute the project.

Third-party dependencies and model licences must be reviewed separately.

---

# 25. Long-Term Vision

OpenRAG aims to evolve from an initial RAG backend into a modular knowledge intelligence infrastructure.

The long-term architecture combines:

```text
MULTIMODAL KNOWLEDGE
        +
KNOWLEDGE REPRESENTATION
        +
HYBRID RETRIEVAL
        +
GRAPH INTELLIGENCE
        +
MODEL ROUTING
        +
SPECIALIST AGENTS
        +
DETERMINISTIC ANALYTICS
        +
INDEPENDENT EVALUATION
        |
        v
EVIDENCE-DRIVEN INTELLIGENCE
```

The goal is to build a platform where knowledge is not simply stored and retrieved.

It is connected, interpreted, evaluated and transformed into useful intelligence.

<div align="center">

---

# OPENRAG

### Your knowledge. Connected. Your intelligence. Grounded.

**Built with an open-source-first engineering philosophy.**

[GitHub Repository](https://github.com/Er-Devanshu/openrag) · [Issues](https://github.com/Er-Devanshu/openrag/issues) · [Pull Requests](https://github.com/Er-Devanshu/openrag/pulls)

</div>