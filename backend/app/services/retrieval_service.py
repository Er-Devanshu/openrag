"""Exact cosine-similarity retrieval with duplicate suppression and diversification."""

from dataclasses import dataclass
from math import isfinite, sqrt

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.services.embeddings.base import EmbeddingProvider

QUERY_INSTRUCTION = "Represent this sentence for searching relevant passages: "
_DEFAULT_MAX_CHUNKS_PER_DOCUMENT = 2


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


def _normalize_content(content: str) -> str:
    """Normalize content for exact duplicate detection."""
    return " ".join(content.casefold().split())


def _select_diverse_matches(
    matches: list[RetrievalMatch],
    *,
    top_k: int,
    max_chunks_per_document: int,
) -> list[RetrievalMatch]:
    """Select ranked matches without duplicate content or document over-representation."""
    if top_k < 1 or top_k > 50:
        raise ValueError("top_k must be between 1 and 50.")
    if max_chunks_per_document < 1 or max_chunks_per_document > 50:
        raise ValueError("max_chunks_per_document must be between 1 and 50.")

    ranked_matches = sorted(
        matches,
        key=lambda match: (-match.score, match.document_id, match.chunk_id),
    )

    selected: list[RetrievalMatch] = []
    seen_content: set[str] = set()
    document_counts: dict[str, int] = {}

    for match in ranked_matches:
        normalized_content = _normalize_content(match.content)
        if not normalized_content or normalized_content in seen_content:
            continue

        document_count = document_counts.get(match.document_id, 0)
        if document_count >= max_chunks_per_document:
            continue

        selected.append(match)
        seen_content.add(normalized_content)
        document_counts[match.document_id] = document_count + 1

        if len(selected) >= top_k:
            break

    return selected


def search_knowledge_base(
    *,
    knowledge_base_id: str,
    query: str,
    provider: EmbeddingProvider,
    db: Session,
    top_k: int = 5,
    max_chunks_per_document: int = _DEFAULT_MAX_CHUNKS_PER_DOCUMENT,
) -> list[RetrievalMatch]:
    """Return diverse top-k chunks ranked by cosine similarity."""

    normalized_query = query.strip()
    if not normalized_query:
        raise ValueError("Search query cannot be empty.")
    if top_k < 1 or top_k > 50:
        raise ValueError("top_k must be between 1 and 50.")
    if max_chunks_per_document < 1 or max_chunks_per_document > 50:
        raise ValueError("max_chunks_per_document must be between 1 and 50.")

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

    return _select_diverse_matches(
        matches,
        top_k=top_k,
        max_chunks_per_document=max_chunks_per_document,
    )
