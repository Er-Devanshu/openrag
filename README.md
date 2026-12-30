 <div align="center">

<img src="docs/assets/openrag-hero.svg" alt="OpenRAG — Your knowledge, connected" width="100%">

<p>
  <img src="https://img.shields.io/badge/Status-Active%20Development-477A65?style=flat-square" alt="Active development">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.13">
  <img src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Architecture-Modular-7764A8?style=flat-square" alt="Modular architecture">
  <img src="https://img.shields.io/badge/Models-Open%20Source-477A65?style=flat-square" alt="Open-source model direction">
  <img src="https://img.shields.io/badge/Development-Local--First-555555?style=flat-square" alt="Local first">
</p>

# OpenRAG

### Open-source knowledge intelligence.

Connect knowledge. Retrieve evidence. Coordinate intelligence. Evaluate results.

**A modular, multimodal and agent-oriented Retrieval-Augmented Generation platform.**

[Architecture](#architecture) · [Capabilities](#capabilities) · [Technology](#technology-stack) · [Roadmap](#roadmap) · [Getting Started](#getting-started)

</div>

---

## 01. The vision

Traditional RAG applications often follow a simple pipeline:

`Upload → Chunk → Embed → Retrieve → Generate`

OpenRAG is being developed to go beyond that pattern.

The objective is to build an extensible knowledge intelligence platform that can:

- Connect information from multiple sources.
- Understand documents, images, tables and other modalities.
- Organize information into reusable, traceable knowledge.
- Select appropriate retrieval strategies for different questions.
- Coordinate specialist models, agents and deterministic tools.
- Independently evaluate evidence and generated responses.
- Deliver answers with transparent citations and provenance.

The central design principle is straightforward:

**A fluent answer is not necessarily a reliable answer. OpenRAG is designed to make evidence, traceability and evaluation fundamental to the system.**

### Engineering principles

| Principle | Design direction |
|---|---|
| Evidence-first | Responses should be grounded in retrievable evidence. |
| Multi-source | Knowledge should not be limited to uploaded documents. |
| Multimodal | Support different information formats through specialized processing. |
| Source-aware | Separate source priority, authority, relevance and freshness. |
| Specialized intelligence | Assign tasks to suitable models, agents or deterministic tools. |
| Independent evaluation | Validate retrieval, grounding, citations and response quality. |
| Open-source ecosystem | Use software and models compatible with the project's open-source policy. |
| Modular by design | Keep storage, models, retrieval and orchestration replaceable. |

## 02. Architecture

OpenRAG is organized into independent layers. Each layer has a defined responsibility and should communicate through explicit interfaces.

### System architecture

![OpenRAG architecture overview](project-visuals/output/architecture-overview.svg)

The architecture separates the application experience, API, persistence, ingestion, knowledge processing, retrieval, orchestration and evaluation.

**Current implementation:** API and access, persistence and initial PDF/TXT ingestion.

The remaining intelligence layers represent the intended architecture and are not yet implemented.

### Architectural boundaries

| Layer | Responsibility |
|---|---|
| Experience | Knowledge workspace, chat, research and application interfaces |
| API and access | REST endpoints, validation and access control |
| Persistence | Application metadata, database models and source storage |
| Ingestion | Source connectors, file validation and extraction |
| Knowledge processing | Chunking, metadata enrichment and knowledge representation |
| Retrieval intelligence | Search, filtering, ranking and graph traversal |
| Model orchestration | Model selection, workflow state and specialist execution |
| Independent evaluation | Evidence validation, grounding and acceptance decisions |

The API should not contain model-specific implementation logic. Model execution and retrieval should be accessed through dedicated services and adapters.

## 03. Capabilities

The following capabilities define the intended product direction. Their implementation status is tracked separately in the repository.

### 3.1 Multi-source knowledge

OpenRAG is intended to bring different information sources into a unified knowledge environment.

| Source | Examples | Intended processing |
|---|---|---|
| Documents | PDF, TXT, DOCX, PPTX | Extraction, classification and chunking |
| Images | PNG, JPEG, screenshots | OCR and visual understanding |
| Websites | URLs, documentation, public pages | Crawling, parsing and indexing |
| Structured data | CSV, XLSX, SQL | Schema discovery and structured querying |
| Audio | Meetings, recordings | Transcription and segmentation |
| Video | Demonstrations, recordings | Frame extraction and timestamped evidence |

### 3.2 Internet knowledge

Two distinct modes are planned.

**Live web research**

Retrieve external information at query time for current research and questions that require recent information.

**Persistent web knowledge**

Allow users to add URLs, documentation portals or selected domains to a knowledge base. Index permitted content and refresh it according to configurable policies.

Both modes should preserve source attribution and provenance.

### 3.3 Source priority versus trust

Source preference and source reliability must not be treated as the same thing.

OpenRAG will maintain separate signals:

- **Source priority:** how strongly a user wants a source category considered.
- **Source authority:** how authoritative the source is.
- **Evidence quality:** how directly evidence supports a claim.
- **Freshness:** how current the information is.
- **Relevance:** how closely the evidence addresses the question.

Illustrative source-priority configuration:

| Source category | Example priority |
|---|---:|
| Internal documents | 50% |
| Internet sources | 20% |
| Images and diagrams | 15% |
| Structured data | 15% |

These values are examples, not fixed defaults.

A high source priority must never automatically make weak or outdated evidence trustworthy. Retrieval and evaluation should consider these signals independently.

## 04. Knowledge representation and provenance

### Open Knowledge Format

OpenRAG plans to support the [Open Knowledge Format (OKF)](https://github.com/open-knowledge-format/open-knowledge-format) as an interoperable representation for curated knowledge.

OKF provides a portable, human-readable approach to organizing knowledge using Markdown and structured metadata.

The intended benefits include:

- Portable knowledge representation.
- Human-readable content.
- Structured metadata.
- Versionable knowledge bundles.
- Interoperability between tools and AI systems.
- Separation between original source material and curated knowledge.

### Conceptual knowledge organization

```text
Knowledge Base/
│
├── sources/
│   ├── documents/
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

This is a conceptual organization, not a claim that every directory belongs to the OKF specification.

OpenRAG will retain original evidence separately from generated and curated knowledge. Compatibility will be implemented against the published specification version selected during development.

**Trust rule:** generated knowledge must not automatically become verified knowledge.

### Evidence provenance

Every knowledge record should be able to preserve:

- Original source.
- Source location.
- Ingestion timestamp.
- Content version.
- Evidence references.
- Verification state.

![OpenRAG knowledge lifecycle](project-visuals/output/knowledge-flow.svg)

## 05. Retrieval intelligence

OpenRAG will use multiple retrieval strategies rather than relying exclusively on vector similarity.

| Strategy | Purpose |
|---|---|
| Semantic search | Find conceptually related evidence |
| Lexical search | Match exact terms, identifiers and phrases |
| Hybrid retrieval | Combine semantic and lexical candidates |
| Metadata filtering | Restrict results by date, source, type or permissions |
| Reranking | Improve candidate ordering |
| Graph retrieval | Explore relationships between entities and concepts |
| Query expansion | Improve retrieval for ambiguous questions |
| Query decomposition | Break complex questions into smaller tasks |

### GraphRAG

Graph-based retrieval will complement vector and lexical search.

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

This approach can help answer questions involving relationships across documents, structured records and other evidence.

Graph retrieval will not replace vector or lexical retrieval. The orchestrator should select strategies according to the question and available knowledge.

## 06. Multi-model and multi-agent intelligence

OpenRAG is designed around specialist execution rather than requiring one model to perform every task.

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

A specialist team does not necessarily require a separate LLM. It may use a specialist model, a deterministic tool or a combination of both.

### Orchestration ecosystem

| Component | Intended responsibility |
|---|---|
| LangChain | Model, tool and agent abstractions |
| LangGraph | Stateful workflow orchestration |
| Deep Agents | Advanced planning, delegation and context management |
| MCP integrations | Standardized external tool connections |

Official documentation:

- [LangChain](https://docs.langchain.com/oss/python/langchain/overview)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)

These are planned integrations, not dependencies of the current ingestion implementation.

OpenRAG will prioritize self-hosted and open-source infrastructure rather than making proprietary hosted AI services mandatory.

### Model selection and routing

A model registry and routing layer will select suitable models according to the task.

The strategy includes:

1. Select models compatible with the project's open-source policy.
2. Benchmark candidates against representative tasks.
3. Evaluate quality, latency, memory and licensing.
4. Fine-tune only when measured evaluation demonstrates meaningful improvement.
5. Keep inference behind replaceable adapters.

Training a foundation model from scratch is outside the initial scope.

## 07. Independent evaluation

Evaluation is a first-class subsystem, not an optional final step.

A fluent