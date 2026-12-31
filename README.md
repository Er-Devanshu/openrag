<div align="center">

# OpenRAG

### Knowledge Intelligence Infrastructure

**Beyond retrieval. Towards evidence-driven intelligence.**

An open-source-first platform for turning heterogeneous information into traceable knowledge, retrieving defensible evidence, coordinating specialist capabilities, and producing answers that can be independently evaluated.

[System overview](#the-system) · [Architecture](#architecture) · [Knowledge lifecycle](#knowledge-lifecycle) · [Retrieval](#retrieval-intelligence) · [Engineering](#engineering) · [Roadmap](#roadmap) · [Contributing](#contributing)

**Python 3.13** · **FastAPI** · **SQLAlchemy 2** · **Open-source-first**

</div>

---

## The problem

Information is abundant. Reliable, contextualised answers are not.

A conventional retrieval-augmented generation (RAG) pipeline often follows a narrow pattern: split documents into chunks, embed those chunks, retrieve a few similar passages, and ask a language model to generate a response.

That pattern is useful, but it does not solve the larger knowledge problem:

- Sources have different authority, freshness, completeness, and reliability.
- Important information lives in documents, websites, tables, databases, images, audio, and video.
- Similarity search alone does not answer exact, relational, or calculation-heavy questions.
- Retrieved passages can be relevant while still being insufficient to support a conclusion.
- A fluent answer can contain unsupported claims or invalid citations.
- Models, indexes, and orchestration frameworks change; the system should not be locked to one provider.

OpenRAG is being developed to address these concerns as an engineering system rather than treating RAG as a single model call.

## The system

The intended knowledge journey is:

<div align="center">

<img src="project-visuals/output/openrag-system-flow.gif" width="100%" alt="OpenRAG system journey: acquire, process, retrieve, reason, evaluate and respond"/>

</div>

The RAG execution path is illustrated separately:

<div align="center">

<img src="project-visuals/output/openrag-rag-workflow.gif" width="100%" alt="OpenRAG retrieval-augmented generation workflow"/>

</div>

These animations are explanatory assets. They do not represent live requests, measured performance, or runtime telemetry.

### The operating model

~~~mermaid
flowchart TD
    SOURCES["Documents · Websites · Data · Media"]
    INGEST["Acquire and validate"]
    PROCESS["Extract · Normalise · Enrich"]
    KNOWLEDGE["Preserve source-linked knowledge"]
    INDEX["Build retrieval indexes"]
    QUERY["Understand the question"]
    RETRIEVE["Retrieve and rank evidence"]
    EXECUTE["Coordinate specialist capabilities"]
    GENERATE["Synthesize a candidate answer"]
    EVALUATE["Evaluate evidence, claims and citations"]
    DECISION{"Is the result supportable?"}
    RESPOND["Respond with evidence"]
    RETRY["Retrieve more / revise"]
    ABSTAIN["Abstain and explain the gap"]

    SOURCES --> INGEST --> PROCESS --> KNOWLEDGE --> INDEX
    QUERY --> RETRIEVE
    INDEX --> RETRIEVE --> EXECUTE --> GENERATE --> EVALUATE --> DECISION
    DECISION -->|Yes| RESPOND
    DECISION -->|More evidence or correction| RETRY
    RETRY --> RETRIEVE
    DECISION -->|Cannot support safely| ABSTAIN
~~~

### Design objectives

| Objective | Engineering implication |
|---|---|
| Evidence before generation | Build retrieval and evidence selection as first-class stages. |
| Provenance by default | Preserve source identity, location, version, and lineage. |
| Multiple retrieval strategies | Combine semantic, lexical, structured, and graph retrieval where justified. |
| Independent evaluation | Evaluate the candidate answer separately from generation. |
| Explicit uncertainty | Request more evidence, retry within limits, or abstain. |
| Replaceable infrastructure | Keep model, storage, and retrieval integrations behind clear interfaces. |
| Open ecosystem | Prefer open-source software and inspect model and dataset licences individually. |
| Measurable quality | Evaluate retrieval, grounding, citations, latency, and resource use. |

## What OpenRAG is — and is not

| OpenRAG is being designed as | OpenRAG is not intended to be |
|---|---|
| A source-aware knowledge platform | A thin wrapper around one LLM API |
| A modular RAG and research system | Vector search presented as complete reasoning |
| A provenance-preserving evidence pipeline | A system that discards source context after chunking |
| A controlled specialist orchestration layer | An unrestricted collection of autonomous agents |
| An independently evaluated response pipeline | A generator grading its own answer without controls |
| An open-source-first project | A claim that every model with open weights is OSI-approved open source |

The repository currently contains the initial backend and document-ingestion foundation. The broader architecture described below is the target design; planned capabilities are labelled as such.

---

# Architecture

## Architecture at a glance

<div align="center">

<img src="project-visuals/output/architecture-overview.svg" width="100%" alt="OpenRAG layered architecture overview"/>

</div>

OpenRAG separates the user experience, API, persistence, source ingestion, knowledge processing, retrieval, orchestration, evaluation, and operations. The boundaries are intended to keep responsibilities independently testable and replaceable.

| Layer | Responsibility | Current state |
|---|---|---|
| Experience | Workspace, knowledge management, chat, and research interface | Planned |
| API and access | REST endpoints, request validation, and application services | Foundation implemented |
| Persistence | Relational metadata, migrations, and source-file storage | Foundation implemented |
| Source ingestion | Upload, validation, extraction, and processing state | PDF/TXT foundation implemented |
| Knowledge processing | Normalisation, chunking, metadata enrichment, and embeddings | Planned |
| Retrieval intelligence | Semantic, lexical, structured, and graph-aware retrieval | Planned |
| Model infrastructure | Model registry, inference adapters, and task routing | Planned |
| Specialist orchestration | Controlled workflows and specialist execution | Planned |
| Independent evaluation | Evidence sufficiency, grounding, citations, and quality checks | Planned |
| Observability and governance | Traces, auditability, access policy, and operations | Planned |

### Target component map

~~~mermaid
flowchart TB
    USER["User / API client"]
    UI["Experience layer"]
    API["FastAPI application"]

    subgraph APP["Application services"]
        KB["Knowledge-base management"]
        DOC["Document management"]
        QUERY["Query orchestration"]
    end

    subgraph INTEL["Knowledge intelligence"]
        SOURCE["Source connectors"]
        EXTRACT["Extraction and normalisation"]
        CHUNK["Chunking and enrichment"]
        RET["Retrieval and reranking"]
        TEAM["Specialist execution"]
        EVAL["Independent evaluation"]
    end

    subgraph DATA["Data and infrastructure"]
        FILES[("Original source storage")]
        DB[("Relational metadata")]
        VEC[("Vector index")]
        LEX[("Lexical index")]
        GRAPH[("Knowledge graph")]
        TRACE[("Execution traces")]
    end

    subgraph MODELS["Model infrastructure"]
        REG["Model registry and policy"]
        EMB["Embedding models"]
        RANK["Rerankers"]
        LLM["Language / vision / speech models"]
    end

    USER --> UI --> API
    API --> KB
    API --> DOC
    API --> QUERY
    DOC --> SOURCE --> EXTRACT --> CHUNK
    SOURCE --> FILES
    DOC --> DB
    CHUNK --> DB
    CHUNK --> EMB --> VEC
    CHUNK --> LEX
    CHUNK --> GRAPH
    QUERY --> RET
    RET --> VEC
    RET --> LEX
    RET --> GRAPH
    RET --> RANK
    RET --> TEAM
    TEAM --> REG --> LLM
    TEAM --> EVAL
    EVAL --> QUERY
    API --> TRACE
    TEAM --> TRACE
~~~

This is a target component map, not a claim that every box is already present in the codebase.

## Interactive 3D architecture explorer

The repository includes a desktop 3D explorer for inspecting the target architecture as a layered system.

- **Renderer:** [project-visuals/live-3d/main.py](project-visuals/live-3d/main.py)
- **Architecture data:** [project-visuals/config/live-architecture.json](project-visuals/config/live-architecture.json)
- **Full setup and controls:** [Project visuals guide](project-visuals/README.md#interactive-3d-explorer)

The explorer supports rotation, zoom, component inspection, layer isolation, and exploded/assembled views. Its labels and statuses come from the JSON configuration. They are not inferred from application source or live service telemetry.

GitHub renders Markdown and supported image assets; it does not run a desktop OpenGL application inside the README. Run the explorer locally using the instructions in the project visuals guide.

---

# Knowledge lifecycle

The knowledge lifecycle separates source acquisition from the transformations and derived representations used for retrieval.

## 1. Source acquisition

**Implemented foundation:** PDF and TXT uploads.

**Planned connectors:** additional file types, websites, structured sources, and media.

| Source class | Planned acquisition and handling |
|---|---|
| PDF and text | Text extraction, page references, file metadata |
| Office documents | Text, tables, sheets, and document structure |
| Websites | Crawl, canonicalise, snapshot, and refresh |
| Images | OCR, layout understanding, and visual descriptions |
| CSV and spreadsheets | Schema discovery, typing, and row/column context |
| Databases | Schema-aware, permission-controlled queries |
| Audio | Transcription with timestamps and speaker metadata where available |
| Video | Frame sampling, scene descriptions, and timestamped evidence |

Source connectors should preserve the original source and record how extracted content was produced. A connector should not silently convert extraction failure into an apparently successful ingestion.

### Two internet knowledge modes

OpenRAG distinguishes two different ways to use web information:

1. **Live query-time research:** retrieve current information for a question without necessarily adding it to the persistent knowledge base.
2. **Persistent website ingestion:** crawl selected sites or URLs, retain snapshots and provenance, and refresh them according to an explicit policy.

These modes have different freshness, caching, permission, and retention requirements. They should not be conflated.

## 2. Extraction and validation

**Implemented foundation:** PDF and TXT.

The current backend supports:

- PDF and TXT upload.
- Extension and content validation.
- PDF signature validation.
- UTF-8 validation for text files.
- A 10 MB upload limit.
- UUID-based stored filenames.
- PDF text extraction through pypdf.
- Document processing status and extraction error tracking.
- Retrieval of extracted text through the API.

### Current document lifecycle

~~~mermaid
stateDiagram-v2
    [*] --> PENDING
    PENDING --> PROCESSING
    PROCESSING --> COMPLETED
    PROCESSING --> FAILED
    COMPLETED --> [*]
    FAILED --> [*]
~~~

The current ingestion path is synchronous. Background workers, retries, and distributed processing are future work.

## 3. Normalisation and knowledge processing

**Planned**

Extraction is not the same as knowledge preparation. The processing layer is intended to clean and structure content while retaining links to the source.

~~~mermaid
flowchart LR
    RAW["Extracted source"]
    NORMAL["Normalise"]
    CLASSIFY["Classify"]
    CHUNK["Segment"]
    ENRICH["Enrich metadata"]
    EMBED["Create embeddings"]
    INDEX["Index"]

    RAW --> NORMAL --> CLASSIFY --> CHUNK --> ENRICH --> EMBED --> INDEX
~~~

### Chunking strategy

| Strategy | Best suited to | Consideration |
|---|---|---|
| Fixed-size | Baseline text segmentation | Simple, but may split semantic units |
| Recursive | General structured prose | Uses separators and fallback sizes |
| Semantic | Conceptually coherent passages | More expensive and model-dependent |
| Section-aware | Reports, manuals, and technical documents | Requires structural extraction |
| Table-aware | Tables and spreadsheet content | Must preserve headers and row relationships |
| Hierarchical | Long documents and nested sections | Supports parent-child retrieval |

A chunk should carry enough metadata to reconstruct its context: source identity, content version, page or section, offsets where available, and parent-document relationship.

### Metadata enrichment

Potential metadata includes:

- Source and document identifiers.
- Title, author, and publication information when available.
- Source location, page, section, or timestamp.
- Content type and language.
- Ingestion and extraction timestamps.
- Content hash and version.
- Access-control labels.
- Extraction confidence and processing warnings.

Metadata must distinguish observed source facts from values inferred by a processing model.

## 4. Provenance and knowledge representation

**Planned**

OpenRAG distinguishes several information states:

| Representation | Meaning |
|---|---|
| Original source | The supplied or retrieved source artefact |
| Extracted content | Text, tables, or media-derived content extracted from it |
| Normalised content | Cleaned and structured content with source links retained |
| Derived knowledge | A representation produced from one or more source items |
| Curated knowledge | Knowledge deliberately selected or organised for reuse |
| Verified knowledge | Knowledge that has passed defined verification criteria |

A derived statement should be traceable to its supporting source evidence. A transformation should not erase the lineage of the information it produces.

### Illustrative provenance record

The following is a conceptual example, not a current API schema:

~~~json
{
  "knowledge_id": "knowledge-identifier",
  "source_id": "source-identifier",
  "source_type": "document",
  "source_location": {
    "page": 12,
    "section": "Architecture"
  },
  "content_version": "1",
  "ingested_at": "2027-01-01T10:00:00Z",
  "verification_status": "unverified",
  "evidence_refs": []
}
~~~

### Open Knowledge Format

OpenRAG plans to explore interoperability with [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format) for portable, curated knowledge representations.

The intended distinction is important: curated knowledge is not a replacement for original evidence. It should retain provenance and references back to source material so that downstream systems can inspect and verify the underlying evidence.

---

# Retrieval intelligence

**Planned**

Retrieval should be selected according to the question, the data available, and the type of evidence needed. Vector similarity is one retrieval signal, not a universal answer strategy.

## Multi-strategy retrieval

~~~mermaid
flowchart TB
    Q["Question"]
    ANALYSE["Intent and query analysis"]
    V["Semantic / vector search"]
    L["Lexical search"]
    S["Structured query"]
    G["Graph traversal"]
    FUSE["Candidate fusion"]
    FILTER["Permission and metadata filters"]
    RANK["Reranking"]
    SELECT["Evidence selection"]

    Q --> ANALYSE
    ANALYSE --> V
    ANALYSE --> L
    ANALYSE --> S
    ANALYSE --> G
    V --> FUSE
    L --> FUSE
    S --> FUSE
    G --> FUSE
    FUSE --> FILTER --> RANK --> SELECT
~~~

| Retrieval method | Strength | Limitation / engineering concern |
|---|---|---|
| Vector | Semantic similarity and paraphrase matching | May miss exact identifiers or numeric constraints |
| Lexical | Exact terms, names, and identifiers | Weak semantic matching on its own |
| Hybrid | Combines complementary signals | Requires fusion and evaluation |
| Structured | Exact filtering, aggregation, and calculation | Requires schemas, query controls, and permissions |
| Graph | Entity relationships and multi-hop context | Requires reliable entity and relationship construction |

### Candidate retrieval technologies

| Technology | Potential role | Selection question |
|---|---|---|
| ChromaDB | Initial vector-store candidate | Is it sufficient for local development and early evaluation? |
| Qdrant | Dedicated vector database | Do filtering and operational characteristics fit the workload? |
| pgvector | Vector search alongside PostgreSQL | Does relational integration simplify the system? |
| FAISS | Similarity-search library | Is a library-level index preferable to a database service? |
| OpenSearch | Lexical and broader search | Does the query mix justify an additional search service? |

No retrieval engine should be selected solely because it is popular. Selection should follow representative datasets, recall and latency measurements, operational constraints, and licence review.

## Reranking

Initial retrieval aims to find a useful candidate set. Reranking aims to improve the ordering of that set against the query.

~~~mermaid
flowchart LR
    QUERY["Query"] --> RETRIEVE["Initial retrieval"]
    RETRIEVE --> CANDIDATES["Candidate passages"]
    CANDIDATES --> RERANK["Reranker"]
    RERANK --> ORDER["Ranked evidence"]
    ORDER --> CONTEXT["Context selection"]
~~~

Candidate models include BGE rerankers and compatible open-weight cross-encoders. The final choice must consider quality, latency, memory, licence, and language coverage.

## GraphRAG

Graph retrieval complements vector and lexical retrieval when the question depends on relationships among entities, documents, processes, or concepts.

Potential graph operations include:

- Entity and relation extraction.
- Entity resolution and deduplication.
- Linking entities to source passages.
- Relationship-aware retrieval.
- Multi-hop evidence collection.
- Community or subgraph summarisation where justified.

A graph should not be treated as automatically true. Extracted relationships need provenance, confidence, and a way to inspect the source evidence from which they were derived.

## Retrieval evaluation

The retrieval layer should be measured independently of answer generation.

| Metric | What it helps measure |
|---|---|
| Recall@K | Whether relevant evidence appears in the top K results |
| Precision@K | How much of the returned set is relevant |
| Mean Reciprocal Rank | How early the first relevant result appears |
| nDCG@K | Ranking quality with graded relevance |
| Context precision | Whether selected context is useful |
| Context recall | Whether selected context covers required evidence |

Evaluation datasets should include exact-match questions, paraphrases, multi-hop questions, ambiguous queries, unanswerable questions, and permission-restricted content.

---

# Specialist intelligence and orchestration

**Planned**

OpenRAG is intended to use specialist capabilities where the task benefits from separation of responsibilities. A specialist is a bounded capability with explicit inputs, outputs, tools, and failure behaviour—not simply another unconstrained chat agent.

| Capability | Responsibility |
|---|---|
| Document intelligence | Understand document structure, sections, tables, and extracted content |
| Retrieval intelligence | Select retrieval methods, search, fuse, and rank evidence |
| Research intelligence | Investigate sources and identify information gaps |
| Analytics intelligence | Perform deterministic SQL, Python, and structured-data operations |
| Reasoning intelligence | Decompose a task and coordinate bounded subtasks |
| Generation intelligence | Synthesize a response from selected evidence |
| Evaluation intelligence | Independently assess evidence, claims, citations, and quality |

### Target orchestration flow

~~~mermaid
flowchart TD
    IN["Incoming question"]
    CLASSIFY["Classify intent, risk and complexity"]
    PLAN["Create bounded execution plan"]
    DOC["Document capability"]
    RET["Retrieval capability"]
    WEB["Research capability"]
    DATA["Analytics capability"]
    SYNTH["Evidence synthesis"]
    GEN["Generate candidate"]
    EVAL["Independent evaluation"]
    ACCEPT["Return grounded response"]
    RETRY["Retrieve more / revise"]
    STOP["Abstain or return limitation"]

    IN --> CLASSIFY --> PLAN
    PLAN --> DOC
    PLAN --> RET
    PLAN --> WEB
    PLAN --> DATA
    DOC --> SYNTH
    RET --> SYNTH
    WEB --> SYNTH
    DATA --> SYNTH
    SYNTH --> GEN --> EVAL
    EVAL -->|Accepted| ACCEPT
    EVAL -->|Correctable| RETRY --> RET
    EVAL -->|Not supportable| STOP
~~~

### Orchestration constraints

- Each task should have a defined contract and bounded scope.
- Tool access should follow least-privilege rules.
- Retries should be limited by count, time, and resource budget.
- Parallel work should be used only when tasks are independent.
- Agent output should be treated as untrusted until validated.
- Deterministic operations should remain deterministic code where practical.
- Every execution should have traceable inputs, outputs, and status.
- The workflow must have a defined failure and abstention path.

### Frameworks under consideration

| Framework / protocol | Potential role | Status |
|---|---|---|
| LangChain | Reusable model and retrieval integrations | Candidate |
| LangGraph | Stateful workflow orchestration | Candidate |
| Deep Agents | Advanced planning and delegation | Candidate |
| MCP | Tool and context interoperability | Candidate |
| Custom Python services | Deterministic application logic | Current engineering approach |

These are candidates, not currently integrated backend dependencies.

---

# Independent evaluation engine

**Planned — central architectural principle**

Generation and evaluation should be separate responsibilities. The evaluator should not simply ask the generator whether its own answer is correct.

## Evaluation dimensions

| Dimension | Evaluation question |
|---|---|
| Retrieval relevance | Did retrieval find evidence relevant to the question? |
| Evidence coverage | Does the evidence cover the claims required for an answer? |
| Grounding | Is each material claim supported by evidence? |
| Citation validity | Does each citation point to the correct source and location? |
| Completeness | Does the response address the actual question? |
| Consistency | Does the response conflict with the available evidence? |
| Freshness | Is the source current enough for the claim being made? |
| Safety and permissions | Was the evidence accessed and used within policy? |
| Answer quality | Is the response clear, useful, and appropriately qualified? |

## Evaluation and control loop

~~~mermaid
flowchart TD
    E["Selected evidence"]
    G["Generate candidate response"]
    V["Independent evaluator"]
    D{"Decision"}
    OK["Accept and return"]
    MORE["Retrieve additional evidence"]
    REVISE["Regenerate with correction"]
    ABSTAIN["Abstain with explanation"]

    E --> G --> V --> D
    D -->|Supported| OK
    D -->|Evidence insufficient| MORE --> E
    D -->|Correctable issue| REVISE --> V
    D -->|Unresolvable / unsafe| ABSTAIN
~~~

The evaluator should return structured findings: unsupported claims, missing evidence, citation mismatches, contradictions, and a recommended next action. The orchestrator should enforce retry budgets and prevent an endless generation/evaluation loop.

## Quality gates

A response should only be accepted when the relevant criteria are met. Thresholds should be calibrated against a representative evaluation set rather than chosen arbitrarily.

Possible outcomes:

- **Accept:** evidence and citations meet the configured requirements.
- **Retrieve more:** the evidence set is incomplete but the gap may be resolvable.
- **Revise:** the candidate contains a correctable synthesis or citation issue.
- **Abstain:** evidence is unavailable, conflicting, too weak, or the request cannot be handled safely.

---

# Model and inference infrastructure

**Planned**

OpenRAG follows an open-source-first strategy, with model selection treated as an engineering decision. Open weights, open-source code, model licences, training-data terms, and redistribution rights are separate questions and must be checked individually.

## Model task map

| Task | Candidate families / projects |
|---|---|
| Embeddings | BGE, E5 |
| Reranking | BGE rerankers and compatible cross-encoders |
| Language tasks | Qwen, Llama, Mistral, and other compatible model families |
| Vision | Open-weight vision-language models |
| Speech | Whisper-family models |
| OCR | PaddleOCR and alternatives |

These are candidates for evaluation, not pinned or integrated dependencies.

## Inference runtime candidates

| Runtime | Potential fit | Considerations |
|---|---|---|
| MLX / MLX-LM | Apple Silicon development and local inference | Apple hardware and model-format compatibility |
| llama.cpp | Quantised local inference | Model conversion, context size, and throughput |
| Ollama | Local model lifecycle and API | Runtime overhead and supported model formats |
| vLLM | Higher-throughput serving | Hardware and deployment requirements |

## Resource-aware model lifecycle

The development environment includes Apple Silicon with 32 GB unified memory. This makes resource management a design requirement, not an afterthought.

The intended runtime should:

- Load models only when needed.
- Reuse loaded models when workloads justify it.
- Unload or evict models under memory pressure.
- Route tasks to the smallest capable model.
- Avoid loading several large models concurrently without a clear reason.
- Track inference latency, memory use, and failures.
- Keep model adapters replaceable.

Model selection should consider task quality, context length, quantisation, latency, memory footprint, hardware compatibility, language support, and licence.

---

# Engineering

## Current implementation

The repository currently provides an initial backend foundation. It is not yet a complete end-to-end RAG application.

### Implemented foundation

- FastAPI application and versioned API router.
- Environment-based configuration using Pydantic Settings.
- Health endpoint.
- Knowledge-base creation and listing.
- SQLAlchemy persistence models.
- Alembic database migrations.
- PDF and TXT upload.
- File validation and local storage.
- Document ingestion and text extraction.
- Document processing status and extraction error tracking.
- Extracted-text retrieval endpoint.
- Backend tests and Ruff configuration.

### Not yet implemented

- Chunking and embedding pipelines.
- Vector, lexical, hybrid, or graph retrieval.
- Reranking.
- Query-time web research.
- Persistent website crawling and refresh.
- Structured-data analytics execution.
- Multimodal indexing and retrieval.
- Model registry and inference routing.
- Specialist agent orchestration.
- Independent evaluation engine.
- Production authentication, authorisation, and observability.

## Backend technology

| Component | Technology | Responsibility |
|---|---|---|
| Language | Python 3.13 | Backend implementation |
| API | FastAPI | HTTP interface and OpenAPI |
| Validation / settings | Pydantic and Pydantic Settings | Request and configuration validation |
| ORM | SQLAlchemy 2 | Relational persistence |
| Migrations | Alembic | Database schema evolution |
| Development database | SQLite | Local persistence |
| PDF extraction | pypdf | PDF text extraction |
| Multipart handling | python-multipart | File uploads |
| Tests | pytest and httpx | Service and API tests |
| Lint / format | Ruff | Static checks and formatting |

The current package constraints are maintained in [backend/pyproject.toml](backend/pyproject.toml).

## API surface

The initial API exposes the following routes:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API information |
| GET | /api/v1/health | Health check |
| POST | /api/v1/knowledge-bases | Create a knowledge base |
| GET | /api/v1/knowledge-bases | List knowledge bases |
| POST | /api/v1/knowledge-bases/{knowledge_base_id}/documents | Upload a document |
| POST | /api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest | Extract document content |
| GET | /api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text | Retrieve extracted text |

Interactive API documentation is available at /docs while the backend is running.

### Current ingestion sequence

~~~mermaid
sequenceDiagram
    participant Client
    participant API
    participant Storage
    participant DB as Database
    participant Extractor

    Client->>API: Upload PDF or TXT
    API->>API: Validate extension, content and size
    API->>Storage: Save source file
    API->>DB: Create pending document
    API-->>Client: Document metadata

    Client->>API: Request ingestion
    API->>DB: Mark processing
    API->>Extractor: Extract content
    Extractor-->>API: Extracted text

    alt Extraction succeeds
        API->>DB: Save text and completed status
    else Extraction fails
        API->>DB: Save error and failed status
    end

    API-->>Client: Processing result
~~~

This is the current synchronous ingestion flow. It does not imply a background job queue or distributed worker system.

---

# Data architecture

The target data architecture separates source artefacts, operational metadata, extracted content, indexes, derived knowledge, and execution traces.

| Data domain | Intended responsibility | Candidate storage |
|---|---|---|
| Original source files | Preserve uploaded or acquired artefacts | Filesystem / object storage |
| Knowledge-base metadata | Ownership, configuration, and lifecycle | Relational database |
| Document metadata | Source identity, version, status, and access labels | Relational database |
| Extracted content | Text and structured extraction output | Relational / document storage |
| Embeddings | Semantic retrieval representations | Vector index |
| Lexical index | Terms, identifiers, and exact-match retrieval | Search engine |
| Entity relationships | Relationships and graph traversal | Graph store |
| Curated knowledge | Portable, source-linked knowledge objects | Defined knowledge format |
| Execution traces | Query, retrieval, model, and evaluation traces | Observability store |

The initial implementation uses local file storage and relational persistence. The other stores are target architecture options, not currently deployed services.

## Source authority, evidence quality, and relevance

These concepts should remain separate:

- **Source authority:** how authoritative a source is for a particular domain or claim.
- **Evidence quality:** how directly and reliably the source supports a statement.
- **Freshness:** whether the information is current enough for the question.
- **Relevance:** how closely the evidence addresses the query.
- **Source weighting:** a configurable ranking signal that may combine policy and task-specific preferences.

A source should not receive a high ranking simply because it is generally reputable if the passage does not support the claim. Conversely, a relevant passage should not automatically be treated as authoritative. The retrieval and evaluation pipeline should preserve these distinctions.

---

# Security, reliability, and governance

**Planned production controls**

Security must apply across ingestion, storage, retrieval, orchestration, and tool execution—not only at the API boundary.

## Ingestion and storage

- Validate file type, size, and content.
- Use safe server-generated storage names.
- Keep uploaded files outside executable paths.
- Apply explicit retention and deletion policies.
- Record ingestion failures and processing state.
- Prevent one knowledge base from accessing another's content.

## Retrieval and knowledge access

- Enforce access control before evidence reaches a model.
- Carry permission metadata through chunks and indexes.
- Apply tenant and knowledge-base filters consistently.
- Avoid leaking restricted content through summaries, caches, or citations.
- Preserve source lineage for derived knowledge.

## Models, prompts, and tools

- Treat source content as untrusted input.
- Defend against prompt injection in retrieved documents and web pages.
- Use allow-listed tools and least-privilege credentials.
- Validate structured model outputs before use.
- Bound tool calls, retries, timeouts, and resource consumption.
- Keep secrets out of prompts, logs, and repository files.

## Reliability principles

A failed operation must not silently become a successful result.

Every stage should define:

1. Inputs and validation rules.
2. Outputs and their schema.
3. Status transitions.
4. Timeouts and resource limits.
5. Retryability and idempotency.
6. Error reporting.
7. Trace and provenance identifiers.

---

# Testing and evaluation strategy

Tests should validate the behaviour that exists today and provide a path to validate future intelligence capabilities. No benchmark scores are claimed in this repository.

| Test layer | Validation objective |
|---|---|
| Unit | Service and transformation correctness |
| API | Endpoint contracts, validation, and error responses |
| Integration | Database and storage behaviour |
| Ingestion | Extraction, status transitions, and failure handling |
| Retrieval | Recall, ranking, filters, and evidence coverage |
| Grounding | Claim-to-evidence support |
| Citation | Source and location correctness |
| Security | Access boundaries and malicious input handling |
| Performance | Latency, throughput, and resource consumption |
| Regression | Prevent previously fixed defects from returning |

### Planned evaluation metrics

| Area | Metrics / checks |
|---|---|
| Retrieval | Recall@K, Precision@K, MRR, nDCG |
| Context | Context precision and context recall |
| Generation | Faithfulness, completeness, and answer relevance |
| Citations | Citation precision, citation recall, and source-location validity |
| Operations | Latency percentiles, throughput, error rate, and memory use |
| Agent workflows | Task success, tool correctness, retry count, and policy violations |

Evaluation datasets should be versioned and include answerable, ambiguous, conflicting, and unanswerable questions. Results should be reproducible and tied to the model, prompt, index, and dataset versions used.

---

# Technology decisions

Technology choices should follow the responsibility of each component and evidence from representative workloads.

## API framework

| Option | Strength | Trade-off |
|---|---|---|
| FastAPI | Typed APIs, async support, OpenAPI | Requires deliberate service boundaries |
| Django | Mature integrated framework | Broader framework surface |
| Flask | Lightweight and flexible | More infrastructure must be assembled |

**Current direction:** FastAPI.

## Persistence

| Option | Strength | Trade-off |
|---|---|---|
| SQLite | Simple local development | Concurrency and deployment limits for some workloads |
| PostgreSQL | Mature relational database | Operational requirements |
| PostgreSQL + pgvector | Relational and vector integration | Index and query tuning |

**Current direction:** SQLite for the initial development foundation; PostgreSQL is a production candidate.

## Workflow orchestration

| Option | Potential strength | Trade-off |
|---|---|---|
| LangChain | Broad integration ecosystem | Abstraction and dependency surface |
| LangGraph | Explicit stateful workflow control | Requires workflow design and state management |
| Deep Agents | Planning and delegation patterns | Must be bounded and evaluated |
| Custom Python services | Clear deterministic logic | More integration code to maintain |

Use abstractions where they protect replaceability or reduce meaningful complexity. Avoid introducing frameworks before the workflow contracts are understood.

---

# Roadmap

The roadmap is capability-oriented. Status reflects the repository's current implementation foundation, not a promise of delivery dates.

<div align="center">

<img src="project-visuals/output/roadmap.svg" width="100%" alt="OpenRAG engineering roadmap"/>

</div>

| Phase | Engineering scope | Status |
|---|---|---|
| 01. Platform foundation | API, database, knowledge bases, document upload and extraction | Foundation implemented |
| 02. Knowledge intelligence | Normalisation, chunking, embeddings, vector storage, hybrid retrieval and reranking | Planned |
| 03. Connected knowledge | Live web research, persistent website ingestion, refresh, provenance and curated knowledge | Planned |
| 04. Multimodal intelligence | OCR, images, tables, structured data, audio and video | Planned |
| 05. Agentic intelligence | Model registry, routing, specialist workflows and independent evaluation | Planned |
| 06. Production intelligence | Security, governance, observability, deployment, reliability and performance | Planned |

## Engineering sequence

The next implementation work should build on stable contracts:

1. Define document, source, extraction, and knowledge-processing interfaces.
2. Introduce normalised content and provenance metadata.
3. Implement chunking with source-location preservation.
4. Add an embedding interface and model adapter.
5. Integrate a vector-store adapter behind a repository boundary.
6. Create a retrieval evaluation dataset and baseline.
7. Add lexical retrieval and candidate fusion.
8. Evaluate and integrate reranking.
9. Add query orchestration and evidence selection.
10. Introduce web and structured-data connectors with explicit security boundaries.
11. Add specialist workflows and independent evaluation.
12. Build production controls, observability, and deployment automation.

Each stage should be tested and measured before expanding the architecture.

---

# Getting started

## Prerequisites

- Python **3.13**
- Git
- macOS, Linux, or a compatible Python environment

The backend does not currently require Docker or a separately hosted model runtime for its implemented API and document-ingestion foundation.

## 1. Clone the repository

~~~bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
~~~

To work on the README experience branch:

~~~bash
git switch feat/readme-experience
~~~

## 2. Create a virtual environment

~~~bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
~~~

On Windows PowerShell, activate with:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

## 3. Install the backend

~~~bash
cd backend
python -m pip install -e ".[dev]"
~~~

## 4. Configure the environment

From the repository root:

~~~bash
cd ..
cp .env.example .env
~~~

Review the values in .env before running the application. Do not commit secrets or local credentials.

## 5. Apply database migrations

~~~bash
cd backend
python -m alembic -c alembic.ini upgrade head
~~~

## 6. Start the API

~~~bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
~~~

The API will be available at:

| Resource | URL |
|---|---|
| API root | http://127.0.0.1:8000/ |
| Health | http://127.0.0.1:8000/api/v1/health |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

Stop the development server with Ctrl+C.

## 7. Run tests and quality checks

Run these commands from the backend/ directory:

~~~bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
~~~

These commands validate the backend test suite and configured Ruff checks. They do not validate future components that have not yet been implemented.

---

# Explore the project visuals

The visual tooling is maintained separately from the application runtime.

## Generate documentation diagrams

From the repository root:

~~~bash
python project-visuals/generator/generate.py
~~~

Validate generated diagrams:

~~~bash
python project-visuals/generator/generate.py --check
~~~

Run visual-generator tests:

~~~bash
python -m unittest discover -s project-visuals/tests -p "test_*.py" -v
~~~

## Run the interactive 3D explorer

Install its optional desktop graphics dependencies:

~~~bash
python -m pip install pygame-ce moderngl numpy
~~~

Launch from the repository root:

~~~bash
python project-visuals/live-3d/main.py
~~~

| Interaction | Control |
|---|---|
| Rotate | Click and drag |
| Zoom | Mouse wheel |
| Inspect component | Click a component |
| Explode / assemble | Space |
| Isolate layer 1–8 | Number keys 1–8 |
| Show all layers | 0 |
| Toggle auto-rotation | A |
| Reset camera | R |
| Exit | Esc |

The desktop explorer requires an OpenGL 3.3-capable graphics context. See [project-visuals/README.md](project-visuals/README.md) for its detailed setup and data format.

---

# Repository structure

The main areas of the repository are organised as follows:

~~~text
openrag/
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
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   └── pyproject.toml
├── project-visuals/
│   ├── config/
│   │   ├── project.json
│   │   └── live-architecture.json
│   ├── generator/
│   ├── live-3d/
│   │   └── main.py
│   ├── output/
│   ├── templates/
│   ├── tests/
│   └── README.md
├── docs/
│   └── architecture/
├── frontend/
├── infrastructure/
├── scripts/
├── .github/
│   └── workflows/
├── .env.example
├── .gitignore
└── README.md
~~~

Some top-level directories are reserved for planned components and may not yet contain a complete implementation.

---

# Contributing

Contributions are welcome when they improve correctness, maintainability, usability, or measurable system quality.

## Before opening a change

1. Check existing issues and discussions to avoid duplicate work.
2. Describe the problem and expected behaviour.
3. Keep changes scoped to a clear component responsibility.
4. Add or update tests for changed behaviour.
5. Update documentation and architecture status where relevant.
6. Check dependency and model licence compatibility.
7. Avoid unsupported performance, quality, or implementation claims.

## Pull request expectations

A useful pull request should explain:

- What problem is being solved?
- Why is the proposed approach appropriate?
- What changed at the API, data, or workflow boundary?
- How was the change tested?
- What limitations or follow-up work remain?

For larger architectural changes, include alternatives considered and the trade-offs that informed the decision.

## Engineering standards

- Prefer typed interfaces and explicit contracts.
- Keep application logic separate from infrastructure adapters.
- Preserve provenance through transformations.
- Make state transitions explicit.
- Handle errors deliberately.
- Avoid unnecessary abstractions.
- Keep secrets and personal data out of source control.
- Document whether a feature is implemented, in progress, or planned.

---

# Current implementation status

This table is the concise source of truth for the distinction between the existing foundation and the target architecture.

| Capability | Status |
|---|---|
| FastAPI application and health endpoint | Implemented |
| Knowledge-base management | Implemented |
| SQLAlchemy persistence foundation | Implemented |
| Alembic migrations | Implemented |
| PDF and TXT upload and validation | Implemented |
| Local document storage | Implemented |
| PDF and TXT text extraction | Implemented |
| Document processing status and error tracking | Implemented |
| Chunking and metadata enrichment | Planned |
| Embedding pipeline | Planned |
| Vector and lexical retrieval | Planned |
| Hybrid retrieval and reranking | Planned |
| Website ingestion and live research | Planned |
| Structured-data querying | Planned |
| GraphRAG | Planned |
| Multimodal processing | Planned |
| Model registry and inference routing | Planned |
| Specialist orchestration | Planned |
| Independent evaluation | Planned |
| Production authentication and authorisation | Planned |
| Production observability and deployment | Planned |

---

## Project principles

OpenRAG is being built around a few non-negotiable engineering principles:

- **Traceability:** important claims should be connected to evidence.
- **Separation of concerns:** ingestion, retrieval, reasoning, and evaluation should have clear boundaries.
- **Replaceability:** models and infrastructure should be replaceable without rewriting the whole system.
- **Controlled autonomy:** specialist workflows should operate within explicit policies and budgets.
- **Honest status:** planned architecture must never be presented as implemented functionality.
- **Measured quality:** decisions should be supported by tests and representative evaluation.

<div align="center">

---

# OpenRAG

**Building the infrastructure between information and intelligence.**

[Repository](https://github.com/Er-Devanshu/openrag) · [Issues](https://github.com/Er-Devanshu/openrag/issues) · [Project visuals](project-visuals/README.md)

</div>
