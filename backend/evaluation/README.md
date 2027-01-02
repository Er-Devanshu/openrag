# OpenRAG Retrieval Evaluation

This directory contains human-labelled retrieval evaluation data and benchmark
instructions.

## Why this dataset exists

Retrieval evaluation measures whether OpenRAG returns chunks relevant to a
question and whether it ranks them near the top.

The benchmark uses chunk-level binary relevance labels:

- Relevant: the chunk contains evidence useful for answering the query.
- Not relevant: the chunk does not provide meaningful evidence for the query.

A chunk must be labelled based on its content, not because it appeared in a
previous search result. This reduces selection bias.

## Dataset format

Create `retrieval_dataset.jsonl` in this directory. Each line is a separate
JSON object:

```json
{"query_id":"q-001","query":"What are the main components of the retrieval pipeline?","relevant_chunk_ids":["actual-chunk-id-1","actual-chunk-id-2"]}
{"query_id":"q-002","query":"How does OpenRAG validate source citations?","relevant_chunk_ids":["actual-chunk-id-3"]}
```

Use real `chunk_id` values from your knowledge base, not document IDs.

Each record requires:
- A unique, non-empty `query_id`.
- A non-empty natural-language `query`.
- At least one relevant chunk ID.
- No duplicate relevant chunk IDs.

## Building a representative evaluation set

Start with 30–50 queries across different retrieval behaviours:

| Query category | Suggested coverage |
|---|---|
| Direct factual | Facts stated in one passage |
| Paraphrase | Same concept expressed using different words |
| Multi-chunk | Evidence distributed across multiple chunks |
| Exact terminology | Names, identifiers, acronyms and technical phrases |
| Comparative | Questions requiring evidence from multiple passages |
| Ambiguous | Similar terminology in unrelated contexts |

Keep unanswerable queries in a separate abstention evaluation set. This
retrieval benchmark requires at least one labelled relevant chunk per query.

For each query, inspect the knowledge-base documents and identify every chunk
that provides meaningful evidence. Label relevance independently of the
retrieval ranking.

## Included sample dataset

`retrieval_dataset.jsonl` contains 40 manually assigned queries and chunk-level
relevance labels for the six files in
`backend/evaluation/sample_corpus/`. The labels were assigned from the
persisted chunk contents, independently of search rankings.

**Important:** the current dataset stores concrete chunk IDs from one seeded
knowledge-base instance. Chunk IDs are tied to document identity, so this
dataset will not automatically match a different database or a fresh seed in
another installation. Reuse it with the same database and seeded documents;
otherwise regenerate the labels against that installation's persisted chunk
IDs before running the benchmark. Do not treat a missing ID as an irrelevant
chunk.

## Run the benchmark

Start the OpenRAG API and ensure the target knowledge base has completed
document ingestion and embedding.

From the `backend/` directory:

```bash
python -m app.evaluation.benchmark \
  --knowledge-base-id YOUR_KNOWLEDGE_BASE_ID \
  --dataset evaluation/retrieval_dataset.jsonl \
  --top-k 5 \
  --max-chunks-per-document 2 \
  --output evaluation/reports/baseline.json
```

Optional arguments:

- `--base-url`: API base URL. Defaults to `http://127.0.0.1:8000`.
- `--timeout`: Per-query API timeout in seconds. Defaults to 30.

## Metrics

Metrics are macro-averaged across queries.

| Metric | Meaning |
|---|---|
| Precision@K | Relevant returned chunks divided by K |
| Recall@K | Labelled relevant chunks found in the top K |
| MRR | Mean reciprocal rank of the first relevant result |
| nDCG@K | Ranking quality with higher-ranked relevant chunks receiving more credit |

Precision@K uses K as its denominator even when fewer than K results are
returned. Relevance is binary. nDCG uses binary gain and logarithmic rank
discounting.

## Comparing experiments

Keep these constant when comparing retrieval changes:

- The same labelled dataset.
- The same knowledge-base contents and document versions.
- The same embedding model.
- The same K and document-diversity settings, unless they are the variables
  being tested.
- The same relevance labels.

Save each run under a distinct report filename. Compare aggregate metrics and
per-query results. Investigate regressions instead of relying only on one
aggregate score.

A benchmark report is only as representative as its labelled queries. Do not
describe results from a tiny or synthetic dataset as production retrieval
quality.
