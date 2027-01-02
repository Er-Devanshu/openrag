# Sample evaluation corpus

These six original, synthetic reference documents are intended to provide a
small, reproducible technical corpus for exercising OpenRAG's ingestion,
chunking, embedding, and retrieval pipeline.

They cover:

1. Document ingestion and provenance
2. Text chunking and overlap
3. Text embeddings and model consistency
4. Semantic retrieval and diversity
5. Retrieval evaluation and metrics
6. Grounded generation, citations, and abstention

The documents are deliberately self-contained and use recurring technical
concepts so that the resulting chunks support direct, paraphrased, comparative,
and cross-document retrieval questions.

They are **test fixtures, not evidence of production retrieval quality**.
The labelled query set must be created only after these documents are ingested
and their actual persisted chunk IDs are available. Relevance labels should be
reviewed against the chunk text, not inferred from the search ranking.

The corpus is original project-authored content and contains no personal
profile information. It is safe to keep in the public source repository.
