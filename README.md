<div align="center">

<img src="project-visuals/output/hero-openrag.svg" width="100%" alt="OpenRAG — evidence-driven knowledge intelligence."/>

<p>
<img src="https://img.shields.io/badge/PROJECT-OPENRAG-24202B?style=flat-square&logo=github&logoColor=white" alt="OpenRAG"/>
<img src="https://img.shields.io/badge/PYTHON-3.13-24202B?style=flat-square&logo=python&logoColor=white" alt="Python 3.13"/>
<img src="https://img.shields.io/badge/API-FASTAPI-24202B?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"/>
<img src="https://img.shields.io/badge/APPROACH-OPEN_SOURCE_FIRST-24202B?style=flat-square" alt="Open-source-first"/>
</p>

**Information is everywhere. Reliable answers are not.**

[The idea](#the-idea) · [System design](#the-system) · [What works](#what-works-today) · [Run locally](#run-the-foundation) · [Roadmap](#where-it-goes)

</div>

---

<div align="center"><sub>AN OPEN ENGINEERING PROJECT / KNOWLEDGE INFRASTRUCTURE / EVIDENCE FIRST</sub></div>

## The idea

Retrieval is not the same as understanding. Similarity is not proof. And a fluent answer is not necessarily a correct one.

OpenRAG is an open-source-first project exploring what it takes to build a dependable knowledge system: one that works across different sources, preserves where information came from, chooses an appropriate retrieval strategy, and makes the evidence behind an answer inspectable.

> **The objective is not to generate an answer at any cost. It is to produce an answer that can show its work — or explain why the evidence is not good enough.**

The repository is under active development. The API, knowledge-base foundation, and PDF/TXT extraction workflow are implemented. The broader retrieval and intelligence system described below is the target architecture, not a claim of shipped functionality.

---

## The system

<img src="project-visuals/output/hero-capabilities.svg" width="100%" alt="OpenRAG capability architecture: source intelligence, knowledge engineering, retrieval, specialist execution and independent evaluation."/>

| Stage | Responsibility | Intended outcome |
|---|---|---|
| **01 · Acquire** | Connect documents, websites, data and media | Identified source artefacts |
| **02 · Prepare** | Extract, validate, normalise and structure | Usable content |
| **03 · Preserve** | Track versions, locations and lineage | Traceable knowledge |
| **04 · Retrieve** | Select and combine search strategies | Relevant evidence |
| **05 · Execute** | Coordinate bounded research and analytics | Task-specific results |
| **06 · Evaluate** | Check claims, coverage and citations | Supported response or abstention |

<div align="center">
<img src="project-visuals/output/openrag-system-flow.gif" width="100%" alt="Conceptual OpenRAG system flow from sources through processing, retrieval, specialist execution and evaluation."/>
<sub>CONCEPTUAL SYSTEM FLOW · NOT LIVE RUNTIME TELEMETRY</sub>
</div>

### Design rules

- **Evidence has an origin.** Derived content should link back to its source and location.
- **Retrieval is question-dependent.** Semantic search is one tool, not the whole system.
- **Specialists are bounded.** Each capability needs explicit inputs, outputs, tools and limits.
- **Evaluation is independent.** Generation should not be the only judge of its own answer.
- **Abstention is valid.** Missing or conflicting evidence should not be hidden by confident wording.
- **Status stays visible.** Architecture diagrams describe direction; the code determines what exists today.

---

## Knowledge, not just chunks

A document passing extraction is only the beginning. OpenRAG is designed to retain the chain between an original source and the knowledge later used in an answer.

<img src="project-visuals/output/provenance-chain.svg" width="100%" alt="Source provenance chain from original artefact to extracted content, derived knowledge and evidence-backed claims."/>

A future knowledge record should be able to answer: Which source did this come from? Which version was used? Where can it be checked? What transformations were applied? Is it derived, curated or independently verified?

The project also plans to explore interoperability with [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format). Portable knowledge should preserve evidence lineage rather than detach facts from their origin.

### Multiple sources, different treatment

<img src="project-visuals/output/source-atlas.svg" width="100%" alt="Source atlas for documents, web pages, structured data, images, audio and video."/>

| Source | Intended handling | Current state |
|---|---|---|
| PDF | Validate, extract text and retain page context | **Implemented foundation** |
| TXT | Validate UTF-8 and extract text | **Implemented foundation** |
| Office files | Parse document, sheet and table structure | Planned |
| Websites | Crawl, snapshot, cite and refresh | Planned |
| CSV / databases | Schema-aware, controlled data access | Planned |
| Images | OCR and visual understanding | Planned |
| Audio / video | Transcription, frames and time-based evidence | Planned |

Live query-time web research and persistent website ingestion are separate planned capabilities: one answers a current question; the other creates a versioned source that can be reused and refreshed.

---

## Retrieval should fit the question

<img src="project-visuals/output/retrieval-landscape.svg" width="100%" alt="Complementary semantic, lexical, structured and graph retrieval paths, followed by fusion, filtering and reranking."/>

A vector query is not a universal answer to every search problem.

| Retrieval path | Best suited to |
|---|---|
| **Semantic** | Meaning and paraphrase |
| **Lexical** | Exact words, names, identifiers and phrases |
| **Structured** | Filters, aggregations and deterministic calculations |
| **Graph** | Entity relationships and multi-hop context |

The target retrieval flow combines candidates, applies permission and metadata filters, reranks evidence, and selects context that balances relevance, coverage and duplication.

Retrieval quality will be measured separately from answer quality. Planned evaluation includes Recall@K, Precision@K, MRR, nDCG, context precision and context recall. No retrieval benchmark results are claimed yet.

---

## From evidence to an answer

<img src="project-visuals/output/specialist-teams.svg" width="100%" alt="Planned specialist capabilities for documents, retrieval, research, analytics, reasoning, generation and evaluation."/>

The intended specialist layer separates work that should not be collapsed into one general-purpose agent.

| Capability | Responsibility |
|---|---|
| Document intelligence | Interpret document structure and extracted content |
| Retrieval intelligence | Plan search, fuse candidates and select evidence |
| Research intelligence | Investigate sources and surface information gaps |
| Analytics intelligence | Run deterministic queries and calculations |
| Reasoning intelligence | Decompose tasks and coordinate bounded work |
| Generation intelligence | Compose responses from selected evidence |
| Evaluation intelligence | Check support, citations, consistency and completeness |

<img src="project-visuals/output/evaluation-loop.svg" width="100%" alt="Independent evaluation loop checking evidence coverage, claim grounding, citation validity and answer quality."/>

The evaluator is intended to return structured findings: unsupported claims, missing evidence, citation mismatches, contradictions and a recommended next action.

**Accept** when evidence meets the required standard. **Retrieve more** when a gap may be resolvable. **Revise** when synthesis or citations need correction. **Abstain** when evidence remains insufficient or the request cannot be handled safely.

These are design goals. Specialist orchestration and independent evaluation are not implemented in the current backend.

---

## What works today

The current codebase deliberately starts with a small, testable backend foundation.

<img src="project-visuals/output/backend-blueprint.svg" width="100%" alt="Current backend foundation: FastAPI routes, Pydantic schemas, SQLAlchemy models, database session and document services."/>

| Area | Current implementation |
|---|---|
| API | FastAPI application and versioned router |
| Configuration | Pydantic Settings |
| Persistence | SQLAlchemy 2 and Alembic |
| Database | SQLite development default |
| Knowledge bases | Create and list endpoints |
| Source files | PDF/TXT upload and local storage |
| Validation | Extension, size, empty-file, PDF signature and UTF-8 checks |
| Extraction | PDF via pypdf; TXT text extraction |
| Processing | Document status and persisted extraction errors |
| Tests | pytest and httpx |
| Code quality | Ruff |

### Document processing

<img src="project-visuals/output/ingestion-blueprint.svg" width="100%" alt="Implemented upload and ingestion workflow: validation, storage, metadata persistence, extraction and completion or failure."/>

The current flow validates and stores an uploaded source, persists its metadata, then processes it through a separate ingestion request. Processing is synchronous in the API request path.

Implemented safeguards include a 10 MB upload limit, server-generated UUID filenames, PDF signature checks, UTF-8 validation, null-byte rejection for TXT, encrypted-PDF rejection and empty-extraction detection.

A completed document means text was extracted and persisted. It does **not** mean the document has been chunked, embedded, indexed or made searchable through RAG.

### Current API surface

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API information |
| GET | /api/v1/health | Health check |
| POST | /api/v1/knowledge-bases | Create knowledge base |
| GET | /api/v1/knowledge-bases | List knowledge bases |
| POST | /api/v1/knowledge-bases/{id}/documents | Upload PDF/TXT |
| POST | /api/v1/knowledge-bases/{id}/documents/{document_id}/ingest | Extract and persist text |
| GET | /api/v1/knowledge-bases/{id}/documents/{document_id}/text | Read extracted text |

---

## Run the foundation

**Requirements:** Python 3.13 and Git.

### 1 · Clone

~~~bash
git clone https://github.com/Er-Devanshu/openrag.git
cd openrag
git switch feat/readme-experience
~~~

### 2 · Create an environment

~~~bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
~~~

### 3 · Install backend dependencies

~~~bash
cd backend
python -m pip install -e ".[dev]"
~~~

### 4 · Configure and migrate

From the repository root:

~~~bash
cp .env.example .env
cd backend
python -m alembic -c alembic.ini upgrade head
~~~

### 5 · Start the API

~~~bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
~~~

| Interface | Local URL |
|---|---|
| API | http://127.0.0.1:8000/ |
| Health | http://127.0.0.1:8000/api/v1/health |
| Swagger | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

Run checks from backend/:

~~~bash
python -m pytest
python -m ruff check .
python -m ruff format --check .
~~~

---

## Where it goes

<img src="project-visuals/output/roadmap.svg" width="100%" alt="OpenRAG roadmap from platform foundation through knowledge intelligence, connected knowledge, multimodal intelligence, agentic intelligence and production readiness."/>

| Phase | Focus | Status |
|---|---|---|
| 01 | API, persistence and PDF/TXT ingestion | **Foundation implemented** |
| 02 | Normalisation, chunking, embeddings and retrieval | Planned |
| 03 | Web research and connected knowledge | Planned |
| 04 | Multimodal and structured-data processing | Planned |
| 05 | Model routing, specialist workflows and evaluation | Planned |
| 06 | Security, observability and production operations | Planned |

The next engineering priorities are source-linked content contracts, chunking with location preservation, replaceable embedding and vector-store interfaces, and a retrieval evaluation baseline.

## Engineering choices

The target platform follows an open-source-first model strategy. Candidate model families and runtimes will be evaluated individually for capability, licence, hardware compatibility, latency and resource cost. No model family or inference runtime shown in planning material should be interpreted as an integrated dependency today.

Production work will need explicit access boundaries, permission-aware retrieval, prompt-injection-aware source handling, secret management, retention controls, audit traces, resource budgets and predictable failure behaviour.

The diagrams in this repository are generated project artefacts. They explain the intended system and current implementation boundaries; they are not runtime telemetry.

---

<div align="center">

<img src="project-visuals/output/closing-openrag.svg" width="100%" alt="OpenRAG — beyond retrieval, toward evidence-driven intelligence."/>

**OpenRAG · Knowledge Intelligence Infrastructure**

[Explore the code](https://github.com/Er-Devanshu/openrag) · [Report an issue](https://github.com/Er-Devanshu/openrag/issues) · [Visual system](project-visuals/README.md)

<sub>BUILT AROUND EVIDENCE · DESIGNED FOR TRACEABILITY · ENGINEERED FOR TRUST</sub>

</div>