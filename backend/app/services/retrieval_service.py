"""Exact cosine-similarity retrieval over persisted chunk embeddings."""

from dataclasses import dataclass
from math import isfinite, sqrt

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.services.embeddings.base import EmbeddingProvider

QUERY_INSTRUCTION = "Represent this sentence for searching relevant passages: "


@dataclass(frozen=True, slots=True)
class RetrievalMatch:
    """A ranked chunk and its source document metadata."""

    chunk_id: str
    document_id: str
    filename: str
    content: str
    page_start: int
    page_end: int
    score: float


def search_knowledge_base(
    *,
    knowledge_base_id: str,
    query: str,
    provider: EmbeddingProvider,
    db: Session,
    top_k: int = 5,
) -> list[RetrievalMatch]:
    """Return the top-k chunks ranked by cosine similarity to a query."""

    normalized_query = query.strip()
    if not normalized_query:
        raise ValueError("Search query cannot be empty.")
    if top_k < 1 or top_k > 50:
        raise ValueError("top_k must be between 1 and 50.")

    statement = (
        select(StoredChunkEmbedding, StoredDocumentChunk, Document)
        .join(
            StoredDocumentChunk,
            StoredChunkEmbedding.chunk_id == StoredDocumentChunk.id,
        )
        .join(Document, StoredDocumentChunk.document_id == Document.id)
        .where(
            Document.knowledge_base_id == knowledge_base_id,
            Document.status == "completed",
            StoredChunkEmbedding.model_name == provider.model_name,
            StoredChunkEmbedding.dimensions == provider.dimensions,
        )
    )
    stored_rows = db.execute(statement).all()
    if not stored_rows:
        return []

    query_vectors = provider.embed_documents([f"{QUERY_INSTRUCTION}{normalized_query}"])
    if len(query_vectors) != 1:
        raise ValueError("Embedding provider returned an unexpected number of query vectors.")

    query_vector = query_vectors[0]
    if len(query_vector) != provider.dimensions:
        raise ValueError("Query embedding dimension does not match provider metadata.")
    if not all(isfinite(value) for value in query_vector):
        raise ValueError("Query embedding must contain only finite numbers.")

    query_norm = sqrt(sum(value * value for value in query_vector))
    if query_norm == 0:
        raise ValueError("Query embedding cannot be a zero vector.")

    matches: list[RetrievalMatch] = []
    for embedding, chunk, document in stored_rows:
        vector = embedding.vector
        if len(vector) != provider.dimensions:
            continue
        if not all(isfinite(value) for value in vector):
            continue

        vector_norm = sqrt(sum(value * value for value in vector))
        if vector_norm == 0:
            continue

        dot_product = sum(left * right for left, right in zip(query_vector, vector, strict=True))
        score = dot_product / (query_norm * vector_norm)
        matches.append(
            RetrievalMatch(
                chunk_id=chunk.id,
                document_id=document.id,
                filename=document.filename,
                content=chunk.content,
                page_start=chunk.page_start,
                page_end=chunk.page_end,
                score=max(-1.0, min(1.0, score)),
            )
        )

    matches.sort(key=lambda match: (-match.score, match.document_id, match.chunk_id))
    return matches[:top_k]
