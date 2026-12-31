<div align="center">

<img src="project-visuals/output/hero-openrag.svg" width="100%" alt="OpenRAG — evidence-driven knowledge intelligence. Acquire information, preserve provenance, retrieve evidence, coordinate intelligence, independently evaluate results."/>

<p>
  <a href="https://github.com/Er-Devanshu/openrag"><img alt="Repository" src="https://img.shields.io/badge/GitHub-OpenRAG-18181B?style=flat-square&logo=github&logoColor=white"/></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white"/>
  <img alt="SQLAlchemy" src="https://img.shields.io/badge/ORM-SQLAlchemy-D71F00?style=flat-square"/>
  <img alt="License" src="https://img.shields.io/badge/Model%20strategy-Open%20source%20first-7764A8?style=flat-square"/>
</p>

**The infrastructure between information and intelligence.**

[Explore the architecture](#01--the-system) &nbsp;·&nbsp;
[See the knowledge lifecycle](#02--from-source-to-knowledge) &nbsp;·&nbsp;
[Understand retrieval](#03--retrieval-is-a-system-not-a-vector-query) &nbsp;·&nbsp;
[Read the engineering](#06--inside-the-implementation) &nbsp;·&nbsp;
[Run OpenRAG](#10--run-it-locally)

</div>

---

<div align="center">
  <sub>PROJECT DOSSIER&nbsp; / &nbsp;SYSTEM DESIGN&nbsp; / &nbsp;ENGINEERING NOTES&nbsp; / &nbsp;CURRENT IMPLEMENTATION</sub>
</div>

# OpenRAG

## Evidence-driven knowledge intelligence

Information is easy to collect. Turning it into a dependable answer is an engineering problem.

A conventional RAG pipeline can retrieve passages that look similar to a question and pass them to a language model. But similarity is not proof. A relevant passage can be incomplete, a source can be stale, an entity can be ambiguous, and a confident answer can still be unsupported.

OpenRAG is being engineered around a more demanding principle:

> Every answer should be built from traceable evidence, selected through the right retrieval strategy, and checked independently before it is presented as reliable.

The system is designed to acquire information from heterogeneous sources, preserve the context from which knowledge was derived, retrieve evidence through complementary methods, coordinate specialist capabilities, and evaluate the final response.

**This repository is an active engineering project.** The backend currently implements the initial API, knowledge-base, persistence, and PDF/TXT ingestion foundation. The broader knowledge-intelligence architecture is a staged target—not a claim that all capabilities are already operational.

---

# 01 / THE SYSTEM

<div align="center">
<img src="project-visuals/output/openrag-system-flow.gif" width="100%" alt="Animated OpenRAG system flow: sources, processing, retrieval, specialist teams, independent evaluation."/>
<sub>THE KNOWLEDGE JOURNEY / EXPLANATORY ANIMATION — NOT LIVE RUNTIME TELEMETRY</sub>
</div>

## One system. Distinct engineering responsibilities.

~~~mermaid
flowchart TB
    SOURCES["01  SOURCE SYSTEMS<br/>Documents · Web · Data · Media"]
    INGEST["02  ACQUISITION<br/>Connect · Validate · Preserve"]
    PROCESS["03  KNOWLEDGE PROCESSING<br/>Extract · Normalize · Enrich"]
    REPRESENT["04  KNOWLEDGE REPRESENTATION<br/>Chunks · Metadata · Provenance"]
    INDEX["05  INDEXING<br/>Vector · Lexical · Graph · Structured"]
    QUESTION["QUESTION / INTENT"]
    RETRIEVAL["06  RETRIEVAL INTELLIGENCE<br/>Search · Filter · Fuse · Rerank"]
    SPECIALISTS["07  SPECIALIST EXECUTION<br/>Research · Analytics · Reasoning"]
    GENERATION["08  RESPONSE SYNTHESIS<br/>Ground claims in selected evidence"]
    EVALUATION["09  INDEPENDENT EVALUATION<br/>Coverage · Grounding · Citations · Quality"]
    DECISION{"Evidence sufficient?"}
    ANSWER["SUPPORTED RESPONSE"]
    MORE["More retrieval / correction"]
    ABSTAIN["ABSTAIN WITH REASON"]

    SOURCES --> INGEST --> PROCESS --> REPRESENT --> INDEX
    QUESTION --> RETRIEVAL
    INDEX --> RETRIEVAL --> SPECIALISTS --> GENERATION --> EVALUATION --> DECISION
    DECISION -->|Yes| ANSWER
    DECISION -->|Potentially resolvable gap| MORE --> RETRIEVAL
    DECISION -->|Cannot support safely| ABSTAIN
~~~

### The design thesis

| A conventional shortcut | OpenRAG engineering direction |
|---|---|
| Treat every source as equivalent | Separate authority, freshness, evidence quality, relevance, and access policy |
| Treat vector similarity as retrieval | Use semantic, lexical, structured, and graph retrieval according to the question |
| Discard context after chunking | Preserve source identity, location, version, and lineage |
| Let one model perform every task | Introduce bounded specialist capabilities where separation adds value |
| Trust the generated answer | Evaluate claims and citations independently |
| Keep retrying until an answer appears | Use bounded retries, request more evidence, or abstain |
| Lock the application to one runtime | Keep model and infrastructure integrations replaceable |

## What OpenRAG is being built to do

<div align="center">
<img src="project-visuals/output/hero-capabilities.svg" width="100%" alt="OpenRAG capability map: multi-source ingestion, provenance, hybrid retrieval, multimodal intelligence, specialist orchestration and independent evaluation."/>
</div>

The intended platform spans six capability domains:

1. **Source intelligence** — ingest documents, web pages, structured data, and media while preserving the original artefacts.
2. **Knowledge engineering** — normalise, classify, chunk, enrich, version, and represent information with provenance.
3. **Retrieval intelligence** — choose and combine retrieval strategies, enforce filters, and rerank candidate evidence.
4. **Research and analytics** — investigate external sources and use deterministic computation for structured questions.
5. **Specialist orchestration** — coordinate bounded capabilities under explicit tool, time, and resource policies.
6. **Independent evaluation** — assess coverage, factual grounding, citations, freshness, consistency, and answer quality.

These are architecture goals. The implementation status is documented in [the current capability ledger](#13--implementation-ledger).

---

# 02 / FROM SOURCE TO KNOWLEDGE

<div align="center">
<img src="project-visuals/output/knowledge-flow.svg" width="100%" alt="OpenRAG knowledge lifecycle from source acquisition through extraction, normalization, indexing, retrieval, reasoning, evaluation and response."/>
<sub>KNOWLEDGE LIFECYCLE / STATUS IS EXPLICITLY MAINTAINED</sub>
</div>

Knowledge preparation is not a single embedding operation. Each transformation should retain enough information to explain where content came from, how it changed, and where it can be verified.

## 2.1 Source acquisition

<sub>IMPLEMENTED FOUNDATION: PDF AND TXT &nbsp; / &nbsp; ADDITIONAL CONNECTORS: PLANNED</sub>

<div align="center">
<img src="project-visuals/output/source-atlas.svg" width="100%" alt="OpenRAG source atlas: documents, websites, structured data, images, audio and video, with current support and planned handling."/>
</div>

| Source family | Intended handling | Status |
|---|---|---|
| PDF | File validation, text extraction, page-aware evidence | Foundation implemented |
| TXT | UTF-8 validation and text extraction | Foundation implemented |
| Office documents | Text, tables, sheets, and document structure | Planned |
| Websites | Crawl, canonicalise, snapshot, refresh | Planned |
| Images | OCR, layout parsing, visual understanding | Planned |
| CSV and spreadsheets | Schema discovery, row and column semantics | Planned |
| Databases | Schema-aware, permission-controlled querying | Planned |
| Audio | Transcription and timestamped evidence | Planned |
| Video | Frame sampling, scene understanding, timestamped evidence | Planned |

### Two modes for internet knowledge

OpenRAG distinguishes two different ways to work with web information:

**Live query-time research** retrieves current information to answer a specific question. It does not need to create a persistent knowledge-base entry.

**Persistent website ingestion** captures selected URLs or domains, records snapshots and provenance, and refreshes content under an explicit policy.

The two modes should have separate rules for freshness, caching, permissions, retention, and citation. A live page lookup is not the same thing as a versioned, reusable knowledge source.

## 2.2 Extraction and validation

<sub>IMPLEMENTED / BACKEND FOUNDATION</sub>

The current ingestion service accepts PDF and TXT files and validates them before persistence.

<div align="center">
<img src="project-visuals/output/ingestion-blueprint.svg" width="100%" alt="Implemented ingestion sequence: upload validation, local storage, database metadata, synchronous extraction, completion or failure status."/>
</div>

The implemented behaviour includes:

- PDF and TXT extension checks.
- A 10 MB maximum upload size.
- Empty-file rejection.
- PDF signature validation using the file header.
- UTF-8 validation for text files.
- Null-byte rejection for TXT content.
- Server-generated UUID filenames for stored files.
- PDF extraction through `pypdf`.
- Encrypted-PDF rejection.
- Empty extraction detection.
- Explicit `pending`, `processing`, `completed`, and `failed` document states.
- Persisted extraction errors for failed processing.
- Extracted-text retrieval for completed documents.

The upload endpoint stores the source and its metadata. Ingestion is initiated through a separate request and currently executes synchronously. A distributed worker queue, automatic retry policy, and asynchronous processing service are not implemented yet.

### Document state machine

~~~mermaid
stateDiagram-v2
    [*] --> PENDING: source stored
    PENDING --> PROCESSING: ingest requested
    PROCESSING --> COMPLETED: text extracted
    PROCESSING --> FAILED: validation / extraction error
    COMPLETED --> [*]
    FAILED --> [*]
~~~

A completed extraction means text was obtained and persisted. It does not yet mean the content has been chunked, embedded, indexed, or made searchable through RAG.

## 2.3 Normalisation and transformation

<sub>PLANNED</sub>

~~~mermaid
flowchart LR
    RAW["Extracted content"]
    CLEAN["Normalisation"]
    CLASSIFY["Classification"]
    STRUCTURE["Structural parsing"]
    CHUNK["Chunking"]
    ENRICH["Metadata enrichment"]
    REPRESENT["Knowledge representation"]
    INDEX["Index preparation"]

    RAW --> CLEAN --> CLASSIFY --> STRUCTURE --> CHUNK --> ENRICH --> REPRESENT --> INDEX
~~~

### Chunking is a retrieval design decision

| Strategy | Where it helps | What needs measuring |
|---|---|---|
| Fixed-size | Baseline text segmentation | Boundary loss, overlap, token budget |
| Recursive | Structured prose with separators | Structural coherence |
| Semantic | Conceptually coherent passages | Retrieval gain versus embedding cost |
| Section-aware | Technical manuals and reports | Heading and section preservation |
| Table-aware | Tables and spreadsheets | Header-to-value relationships |
| Hierarchical | Long documents and nested content | Parent/child retrieval quality |

A chunk should not become an anonymous string. It should retain source identity, version, page or section, offsets where available, and its parent-document relationship.

## 2.4 Provenance and content lineage

<sub>PLANNED</sub>

<div align="center">
<img src="project-visuals/output/provenance-chain.svg" width="100%" alt="Provenance chain from original source through extracted content, normalized content, derived knowledge and verified claims."/>
</div>

OpenRAG distinguishes the following representations:

| Representation | Meaning |
|---|---|
| Original source | The artefact supplied or acquired |
| Extracted content | Text, tables, or media-derived output |
| Normalised content | Cleaned and structured content with source links |
| Derived knowledge | A representation created from source evidence |
| Curated knowledge | Deliberately selected and organised information |
| Verified knowledge | Content that has passed defined verification criteria |

An illustrative record might look like this:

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
  "verification_status": "unverified",
  "evidence_refs": []
}
~~~

This is a conceptual target record, not a current backend response schema.

### Curated knowledge and Open Knowledge Format

OpenRAG plans to explore interoperability with [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format).

The key distinction: a portable knowledge object should not replace its original evidence. It should preserve source references and lineage so another system can inspect how a fact or conclusion was derived.

---

# 03 / RETRIEVAL IS A SYSTEM, NOT A VECTOR QUERY

<sub>PLANNED / RETRIEVAL INTELLIGENCE</sub>

A query should determine the retrieval strategy. Semantic similarity is useful for paraphrases and conceptual matching; it is not the right tool for every exact, relational, or numeric question.

<div align="center">
<img src="project-visuals/output/retrieval-landscape.svg" width="100%" alt="Retrieval landscape comparing semantic, lexical, structured and graph retrieval, candidate fusion, permission filters and reranking."/>
</div>

## 3.1 Four complementary retrieval paths

| Retrieval path | Use it when | Failure mode to account for |
|---|---|---|
| Vector / semantic | Wording differs but meaning is similar | Exact identifiers and numeric filters can be missed |
| Lexical | Names, phrases, IDs, and exact terminology matter | Semantic relationships may be missed |
| Structured | The task needs filtering, aggregation, or calculation | Requires validated schemas and query controls |
| Graph | Relationships and multi-hop context matter | Extracted relationships may be incomplete or wrong |

### Candidate fusion

The target pipeline combines candidate results, filters by access and metadata policy, reranks, and selects evidence.

~~~mermaid
flowchart TB
    Q["Query and intent"]
    PLAN["Retrieval plan"]
    V["Vector search"]
    L["Lexical search"]
    S["Structured query"]
    G["Graph traversal"]
    F["Candidate fusion"]
    POLICY["Permission / tenant / metadata filters"]
    R["Reranking"]
    E["Evidence selection"]

    Q --> PLAN
    PLAN --> V
    PLAN --> L
    PLAN --> S
    PLAN --> G
    V --> F
    L --> F
    S --> F
    G --> F
    F --> POLICY --> R --> E
~~~

## 3.2 Reranking

Initial retrieval finds a candidate set. A reranker estimates which candidates best support the query. Context selection then has to balance relevance, coverage, diversity, duplication, and context-window constraints.

<div align="center">
<img src="project-visuals/output/reranking-workbench.svg" width="100%" alt="Reranking workbench: query, candidate retrieval, candidate scoring, ranking, evidence selection and context construction."/>
</div>

BGE rerankers and compatible open-weight cross-encoders are candidates for evaluation. No reranker is integrated in the current backend.

## 3.3 GraphRAG

Graph retrieval complements vector and lexical retrieval for questions involving relationships among entities, documents, processes, and concepts.

Potential operations:

- Entity and relation extraction.
- Entity resolution and deduplication.
- Linking entities to source passages.
- Relationship-aware retrieval.
- Multi-hop evidence collection.
- Subgraph or community summarisation where it improves answer quality.

A graph is not automatically ground truth. Every derived relationship should retain provenance, confidence, and a route back to the evidence from which it was inferred.

## 3.4 Retrieval quality

The retrieval layer should be evaluated independently from answer generation.

| Metric | Measurement question |
|---|---|
| Recall@K | Did the relevant evidence appear in the top K results? |
| Precision@K | How much of the returned set was relevant? |
| MRR | How early did the first relevant result appear? |
| nDCG@K | How well were graded relevant results ordered? |
| Context precision | Is the selected context useful? |
| Context recall | Does the selected context cover the required evidence? |

Evaluation data should include exact-match questions, paraphrases, multi-hop questions, ambiguous requests, unanswerable questions, and permission-restricted content.

---

# 04 / SPECIALIST INTELLIGENCE

<sub>PLANNED / CONTROLLED ORCHESTRATION</sub>

A specialist is a bounded capability with explicit responsibilities, inputs, outputs, tools, and failure behaviour—not simply another unrestricted chat agent.

<div align="center">
<img src="project-visuals/output/specialist-teams.svg" width="100%" alt="OpenRAG specialist capabilities: document intelligence, retrieval intelligence, research, analytics, reasoning, generation and independent evaluation."/>
</div>

| Capability | Responsibility | Output contract |
|---|---|---|
| Document intelligence | Interpret document structure, sections, tables, and extraction | Source-linked document facts |
| Retrieval intelligence | Select search methods, fuse results, and rank evidence | Ranked evidence set |
| Research intelligence | Investigate sources and identify information gaps | Source-backed research notes |
| Analytics intelligence | Execute deterministic SQL, Python, and data calculations | Reproducible result and method |
| Reasoning intelligence | Decompose work and coordinate bounded subtasks | Task plan and synthesis |
| Generation intelligence | Produce a response from selected evidence | Candidate answer with claim references |
| Evaluation intelligence | Assess evidence, claims, citations, and quality | Findings and accept/retry/abstain decision |

## Orchestration flow

~~~mermaid
flowchart TD
    IN["Incoming question"]
    CLASSIFY["Intent · complexity · risk"]
    PLAN["Bounded execution plan"]
    DOC["Document capability"]
    RET["Retrieval capability"]
    WEB["Research capability"]
    DATA["Analytics capability"]
    SYNTH["Evidence synthesis"]
    GEN["Candidate response"]
    EVAL["Independent evaluation"]
    ACCEPT["Return supported result"]
    RETRY["Retrieve more / revise"]
    STOP["Abstain with reason"]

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

- Give every task a defined contract and bounded scope.
- Apply least-privilege tool access.
- Limit retries by count, duration, and resource budget.
- Parallelise only independent tasks.
- Treat model and tool output as untrusted until validated.
- Keep deterministic operations in deterministic code wherever practical.
- Record traceable execution identity, inputs, outputs, and status.
- Design explicit failure, timeout, cancellation, and abstention paths.

### Framework candidates

| Project | Potential role | Repository status |
|---|---|---|
| LangChain | Reusable model and retrieval integrations | Candidate |
| LangGraph | Stateful workflow orchestration | Candidate |
| Deep Agents | Planning and delegation patterns | Candidate |
| MCP | Tool and context interoperability | Candidate |
| Custom Python services | Deterministic application logic | Current implementation approach |

These frameworks are not currently integrated backend dependencies.

---

# 05 / THE EVALUATION ENGINE

<sub>PLANNED / CORE ARCHITECTURAL PRINCIPLE</sub>

Generation and evaluation should be separate responsibilities. The generator should not be the only judge of whether its answer is correct.

<div align="center">
<img src="project-visuals/output/evaluation-loop.svg" width="100%" alt="Independent evaluation loop: inspect evidence, verify claims and citations, accept, retrieve more, revise, or abstain."/>
</div>

## What gets evaluated?

| Dimension | Evaluation question |
|---|---|
| Evidence relevance | Does the evidence address the question? |
| Evidence coverage | Are the material claims sufficiently supported? |
| Grounding | Can each material claim be traced to evidence? |
| Citation validity | Does each citation refer to the correct source and location? |
| Completeness | Does the answer address the actual request? |
| Consistency | Does it contradict the available evidence? |
| Freshness | Is the evidence current enough for the claim? |
| Access and safety | Was the evidence accessed and used within policy? |
| Answer quality | Is the response clear, useful, and appropriately qualified? |

## Quality decisions

<box>
  <b>ACCEPT</b> — Evidence and citations meet calibrated requirements.
  
  <b>RETRIEVE MORE</b> — Evidence is incomplete, but the gap may be resolvable.

  <b>REVISE</b> — The candidate has a correctable synthesis or citation issue.

  <b>ABSTAIN</b> — Evidence is missing, conflicting, too weak, or the request cannot be handled safely.
</box>

The evaluator should return structured findings such as unsupported claims, missing evidence, citation mismatches, contradictions, and a recommended next action. The orchestrator must enforce retry budgets and prevent endless generation/evaluation loops.

Evaluation thresholds should be calibrated against representative datasets. No benchmark scores or evaluation results are claimed in this repository.

---

# 06 / INSIDE THE IMPLEMENTATION

<sub>CODEBASE TOUR / CURRENT FOUNDATION</sub>

The current implementation is intentionally smaller than the target architecture. It establishes application boundaries, persistence, source storage, document validation, extraction, and an API contract.

<div align="center">
<img src="project-visuals/output/backend-blueprint.svg" width="100%" alt="OpenRAG backend blueprint: FastAPI routes, Pydantic schemas, SQLAlchemy models, database session, document services and local file storage."/>
</div>

## 6.1 Backend stack

<div align="center">
<img src="project-visuals/output/technology-stack.svg" width="100%" alt="Implemented OpenRAG stack: Python 3.13, FastAPI, Pydantic Settings, SQLAlchemy, Alembic, SQLite, pypdf, pytest, httpx and Ruff."/>
</div>

| Layer | Technology | Responsibility |
|---|---|---|
| Language | Python 3.13 | Backend implementation |
| API | FastAPI | HTTP interface and OpenAPI |
| Settings and validation | Pydantic / Pydantic Settings | Configuration and data contracts |
| ORM | SQLAlchemy 2 | Relational persistence |
| Migrations | Alembic | Schema evolution |
| Development database | SQLite | Local persistence |
| PDF extraction | pypdf | PDF text extraction |
| File upload | python-multipart | Multipart requests |
| Tests | pytest and httpx | API and service validation |
| Lint / format | Ruff | Static checks and formatting |

Dependency constraints are maintained in [backend/pyproject.toml](backend/pyproject.toml).

## 6.2 Repository structure

~~~text
openrag/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── documents.py
│   │   │       ├── health.py
│   │   │       ├── knowledge_bases.py
│   │   │       └── router.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   └── session.py
│   │   ├── models/
│   │   │   ├── document.py
│   │   │   └── knowledge_base.py
│   │   ├── schemas/
│   │   │   ├── document.py
│   │   │   └── knowledge_base.py
│   │   ├── services/
│   │   │   ├── document_ingestion.py
│   │   │   ├── document_processor.py
│   │   │   └── document_storage.py
│   │   └── main.py
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   └── pyproject.toml
├── project-visuals/
│   ├── config/
│   ├── generator/
│   ├── live-3d/
│   ├── output/
│   ├── templates/
│   ├── tests/
│   └── README.md
├── .github/
│   └── workflows/
├── .env.example
├── .gitignore
└── README.md
~~~

The frontend, infrastructure, and additional documentation directories are reserved for planned work; they are not currently complete application components.

## 6.3 API surface

The initial API currently exposes:

| Method | Endpoint | Responsibility |
|---|---|---|
| GET | `/` | API information |
| GET | `/api/v1/health` | Service health |
| POST | `/api/v1/knowledge-bases` | Create a knowledge base |
| GET | `/api/v1/knowledge-bases` | List knowledge bases |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents` | Upload a PDF/TXT document |
| POST | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest` | Extract and persist text |
| GET | `/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text` | Read extracted text |

When running locally, the interactive API reference is served at [`/docs`](http://127.0.0.1:8000/docs), with ReDoc at [`/redoc`](http://127.0.0.1:8000/redoc).

## 6.4 Data model

The initial relational model contains two core entities.

**KnowledgeBase**

- UUID primary key.
- Name and optional description.
- Creation and update timestamps.
- Relationship to its documents.
- Document cascade behaviour at the ORM relationship boundary.

**Document**

- UUID primary key.
- Knowledge-base foreign key.
- Original filename and stored file path.
- MIME/content type and file size.
- Processing status.
- Extracted text and error message.
- Creation and update timestamps.

This is the current ingestion model. It does not yet represent chunks, embeddings, evidence claims, source snapshots, graph entities, or retrieval traces.

## 6.5 Document upload and processing

The current code is divided into clear responsibilities:

| File | Responsibility |
|---|---|
| `api/v1/documents.py` | Upload, ingest, and extracted-text endpoints |
| `services/document_storage.py` | File validation and local storage |
| `services/document_ingestion.py` | PDF/TXT extraction |
| `services/document_processor.py` | Processing state and persistence |
| `models/document.py` | Document persistence model |
| `schemas/document.py` | API response contracts |

### Upload contract

The upload handler:

1. Confirms the knowledge base exists.
2. Validates the filename and extension.
3. Reads at most the configured size limit plus one byte.
4. Rejects empty, oversized, malformed, or unsupported content.
5. Generates a server-side UUID filename.
6. Stores the source under the backend upload directory.
7. Persists document metadata with a pending status.
8. Removes the stored file if database persistence fails.

### Extraction contract

The ingestion handler:

1. Resolves the document within the requested knowledge base.
2. Rejects unknown documents.
3. Rejects a document already marked as processing.
4. Moves the document to processing state.
5. Extracts text from the stored source.
6. Rejects empty extraction results.
7. Persists either completed text or a failed state with an error message.

The implementation is synchronous and runs in the API request path. Worker orchestration, job scheduling, retries, and idempotency beyond the current status checks remain future engineering work.

---

# 07 / DATA ARCHITECTURE & TRUST

<div align="center">
<img src="project-visuals/output/data-architecture.svg" width="100%" alt="OpenRAG data architecture separating source artefacts, relational metadata, extracted content, vector and lexical indexes, graph knowledge, derived knowledge and execution traces."/>
</div>

The target architecture separates several data domains:

| Domain | Intended purpose | Candidate storage |
|---|---|---|
| Original files | Preserve acquired artefacts | Local/object storage |
| Knowledge-base metadata | Ownership and configuration | Relational database |
| Document metadata | Identity, version, status, access labels | Relational database |
| Extracted content | Text and structured extraction results | Relational/document storage |
| Embeddings | Semantic retrieval representation | Vector index |
| Exact terms | Lexical retrieval | Search engine |
| Entity relationships | Relationship traversal | Graph store |
| Curated knowledge | Portable, source-linked objects | Defined knowledge format |
| Execution traces | Query, retrieval, model, and evaluation history | Observability store |

The initial implementation uses local file storage and a relational database. The remaining stores are target options, not deployed services.

## Source authority is not evidence quality

These signals should not be collapsed into one score:

- **Authority:** how authoritative is this source for this kind of claim?
- **Evidence quality:** how directly and reliably does this passage support the claim?
- **Freshness:** is it current enough for this question?
- **Relevance:** does it answer the question being asked?
- **Access policy:** is this information permitted for the requester?
- **Source weighting:** how should policy and task-specific preferences influence candidate ordering?

A highly reputable source can contain a passage irrelevant to a particular claim. A relevant passage can come from a source that requires qualification. Retrieval and evaluation should keep these concepts distinct.

---

# 08 / MULTIMODAL & CONNECTED KNOWLEDGE

<sub>TARGET ARCHITECTURE / PLANNED</sub>

OpenRAG is designed to move beyond plain-text documents. Different modalities require different extraction, indexing, and evidence-location strategies.

<div align="center">
<img src="project-visuals/output/multimodal-map.svg" width="100%" alt="Multimodal knowledge map showing documents, websites, images, tables, databases, audio and video connected to modality-specific extraction and source-linked evidence."/>
</div>

| Modality | Extraction path | Evidence locator |
|---|---|---|
| PDF | Text extraction, layout, tables | Page and bounding region |
| Office | Paragraphs, sheets, cells, tables | File, sheet, range, section |
| Web | Crawl, canonical URL, page snapshot | URL, heading, passage, snapshot version |
| Image | OCR and visual understanding | Asset identifier and region |
| Structured data | Schema discovery and deterministic queries | Table, row, column, query |
| Audio | Speech recognition and segmentation | Time range and speaker metadata |
| Video | Frame sampling and scene understanding | Time range and frame reference |

The system should retain original media and link derived descriptions or transcripts back to the source asset. A model-generated caption is derived information, not a replacement for the image, audio, or video itself.

---

# 09 / INFERENCE, SECURITY & OPERATIONS

## Open-source-first model infrastructure

<sub>PLANNED / CANDIDATES REQUIRE LICENCE AND COMPATIBILITY REVIEW</sub>

| Task | Candidate model families |
|---|---|
| Embeddings | BGE, E5 |
| Reranking | BGE rerankers and compatible cross-encoders |
| Language | Qwen, Llama, Mistral, and other compatible models |
| Vision | Open-weight vision-language models |
| Speech | Whisper-family models |
| OCR | PaddleOCR and alternatives |

Open weights, open-source code, training data terms, model licences, and redistribution rights are separate considerations. Each model must be reviewed individually. Candidate model families are not current backend dependencies.

### Runtime candidates

| Runtime | Candidate fit | Engineering trade-off |
|---|---|---|
| MLX / MLX-LM | Apple Silicon local inference | Hardware and model-format compatibility |
| llama.cpp | Quantised local inference | Conversion, context, and throughput trade-offs |
| Ollama | Local model lifecycle | Runtime overhead and model support |
| vLLM | High-throughput serving | Supported accelerator and deployment requirements |

### Resource-aware inference

The development machine has Apple Silicon and 32 GB unified memory. The target runtime should load models according to task requirements, avoid unnecessary concurrency, unload under memory pressure, and route work to the smallest capable model.

## Security and governance

<sub>PLANNED PRODUCTION CONTROLS</sub>

- File type, size, and content validation.
- Safe server-generated storage names.
- Explicit data retention and deletion.
- Knowledge-base access boundaries.
- Permission-aware retrieval and cache separation.
- Prompt-injection-aware treatment of retrieved source content.
- Allow-listed tools and least-privilege credentials.
- Structured output validation.
- Secret management and redacted logs.
- Rate limits, deadlines, and resource budgets.
- Audit and execution traces.

Every stage should have explicit inputs, outputs, status, retryability, idempotency expectations, limits, and failure behaviour. A failure must never be silently represented as a successful result.

---

# 10 / RUN IT LOCALLY

The current backend foundation can be run without a separately hosted LLM, vector database, or container runtime.

## Requirements

- Python 3.13
- Git
- macOS, Linux, or a compatible Python environment

## 1. Clone

~~~bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
git switch feat/readme-experience
~~~

## 2. Create an environment

~~~bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
~~~

Windows PowerShell:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

## 3. Install backend dependencies

~~~bash
cd backend
python -m pip install -e ".[dev]"
~~~

## 4. Configure environment

From the repository root:

~~~bash
cd ..
cp .env.example .env
~~~

Review the generated file. Do not add local credentials or secrets to source control.

## 5. Apply migrations

~~~bash
cd backend
python -m alembic -c alembic.ini upgrade head
~~~

## 6. Start the API

~~~bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
~~~

| Endpoint | Address |
|---|---|
| API root | http://127.0.0.1:8000/ |
| Health | http://127.0.0.1:8000/api/v1/health |
| Swagger | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

Stop the server with Ctrl+C.

## 7. Run tests and static checks

From the `backend/` directory:

~~~bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
~~~

These commands validate the implemented backend foundation only. They do not test planned retrieval, model orchestration, or evaluation features.

---

# 11 / EXPLORE THE VISUAL SYSTEM

OpenRAG maintains configuration-driven diagrams, generated animations, and a desktop 3D architecture explorer. They are documentation tools and are not dependencies of the backend.

## Regenerate SVG diagrams

From the repository root:

~~~bash
python project-visuals/generator/generate.py
python project-visuals/generator/generate.py --check
~~~

Run diagram generator tests:

~~~bash
python -m unittest discover -s project-visuals/tests -p "test_*.py" -v
~~~

The generator check is also wired into [the project-visuals GitHub Actions workflow](.github/workflows/project-visuals.yml).

## Run the desktop 3D architecture explorer

Install its optional dependencies:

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
| Explode / assemble layers | Space |
| Isolate layers 1–8 | Number keys 1–8 |
| Show all layers | 0 |
| Toggle auto rotation | A |
| Reset camera | R |
| Exit | Esc |

The explorer requires a desktop environment with an OpenGL 3.3-capable graphics context. GitHub README cannot run the interactive desktop renderer; use the local launch instructions.

See [project-visuals/README.md](project-visuals/README.md) for the visual tooling guide.

---

# 12 / ROADMAP

<div align="center">
<img src="project-visuals/output/roadmap.svg" width="100%" alt="Six-phase OpenRAG roadmap from platform foundation to production intelligence."/>
<sub>ENGINEERING ROADMAP / CAPABILITY-BASED — NOT DATE-BASED</sub>
</div>

| Phase | Scope | Status |
|---|---|---|
| 01 · Platform foundation | API, database, knowledge bases, PDF/TXT ingestion | Foundation implemented |
| 02 · Knowledge intelligence | Normalisation, chunking, embeddings, vector store, hybrid retrieval and reranking | Planned |
| 03 · Connected knowledge | Live web research, persistent website ingestion, freshness and curated knowledge | Planned |
| 04 · Multimodal intelligence | OCR, images, tables, structured data, audio and video | Planned |
| 05 · Agentic intelligence | Model registry, routing, specialist workflows and independent evaluation | Planned |
| 06 · Production intelligence | Authentication, governance, observability, deployment and reliability | Planned |

### Implementation sequence

1. Stabilise source, document, extraction, and knowledge-processing contracts.
2. Introduce normalised content and provenance metadata.
3. Implement chunking with source-location preservation.
4. Add an embedding interface and model adapter.
5. Integrate a vector-store adapter behind a repository boundary.
6. Build a retrieval evaluation dataset and baseline.
7. Add lexical retrieval and candidate fusion.
8. Evaluate and integrate reranking.
9. Build query orchestration and evidence selection.
10. Add web and structured-data connectors with explicit security boundaries.
11. Introduce specialist workflows and independent evaluation.
12. Add production security, observability, and deployment automation.

Every phase should be validated and measured before the next layer is added.

---

# 13 / IMPLEMENTATION LEDGER

This table is the status reference for the current repository. A feature appearing in an architecture diagram does not mean that feature has been implemented.

| Capability | Status |
|---|---|
| FastAPI application and versioned router | Implemented |
| Root and health endpoints | Implemented |
| Environment-based settings | Implemented |
| Knowledge-base create/list APIs | Implemented |
| SQLAlchemy models and session | Implemented |
| Alembic migrations | Implemented |
| PDF/TXT upload and validation | Implemented |
| Local source storage | Implemented |
| PDF/TXT extraction | Implemented |
| Document processing state and error tracking | Implemented |
| Extracted-text endpoint | Implemented |
| Chunking and metadata enrichment | Planned |
| Embedding pipeline | Planned |
| Vector / lexical / hybrid retrieval | Planned |
| Reranking | Planned |
| Website ingestion and live research | Planned |
| Structured-data analytics execution | Planned |
| GraphRAG | Planned |
| Multimodal processing | Planned |
| Model registry and inference routing | Planned |
| Specialist orchestration | Planned |
| Independent evaluation | Planned |
| Production authentication and authorisation | Planned |
| Production observability and deployment | Planned |

## Engineering principles

**Traceability** — claims and derived knowledge should retain links to their evidence.

**Separation of concerns** — ingestion, retrieval, reasoning, generation, and evaluation should have explicit boundaries.

**Replaceability** — model and infrastructure integrations should be replaceable through stable interfaces.

**Controlled autonomy** — specialist workflows should operate under explicit policies and resource budgets.

**Honest implementation status** — target architecture must never be presented as shipped functionality.

**Measured quality** — design choices should be supported by tests and representative evaluation.

---

# 14 / PROJECT VISUALS & REPOSITORY GUIDE

| Resource | What it contains |
|---|---|
| [Architecture overview](project-visuals/output/architecture-overview.svg) | Layered system and implementation states |
| [Knowledge flow](project-visuals/output/knowledge-flow.svg) | Eight-stage knowledge lifecycle and provenance |
| [Roadmap](project-visuals/output/roadmap.svg) | Six capability phases |
| [3D architecture renderer](project-visuals/live-3d/main.py) | Interactive desktop architecture model |
| [3D architecture data](project-visuals/config/live-architecture.json) | Layer and component definitions |
| [Visual generator](project-visuals/generator/generate.py) | Configuration-driven deterministic SVG generation |
| [Visual tooling guide](project-visuals/README.md) | Generate, validate, and run the visual tools |
| [Backend dependencies](backend/pyproject.toml) | Backend dependency and tooling constraints |

---

<div align="center">

<img src="project-visuals/output/closing-openrag.svg" width="100%" alt="OpenRAG — beyond retrieval, toward evidence-driven intelligence."/>

**OpenRAG / Knowledge Intelligence Infrastructure**

[Repository](https://github.com/Er-Devanshu/openrag) &nbsp;·&nbsp;
[Issues](https://github.com/Er-Devanshu/openrag/issues) &nbsp;·&nbsp;
[Visual system](project-visuals/README.md)

<sub>BUILT AROUND EVIDENCE. DESIGNED FOR TRACEABILITY. ENGINEERED FOR TRUST.</sub>

</div>
