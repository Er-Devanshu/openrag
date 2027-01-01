"""Batch generation and transactional persistence of chunk embeddings."""

from math import isfinite
from uuid import uuid4

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document_chunk import StoredDocumentChunk
from app.services.embeddings.base import EmbeddingProvider


def embed_document_chunks(
    *,
    document_id: str,
    db: Session,
    provider: EmbeddingProvider,
    batch_size: int = 32,
) -> int:
    """Embed every persisted chunk for a document and atomically replace its vectors."""

    if batch_size < 1:
        raise ValueError("batch_size must be greater than zero.")

    chunks = db.scalars(
        select(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document_id)
        .order_by(StoredDocumentChunk.chunk_index)
    ).all()
    if not chunks:
        raise ValueError("Document has no persisted chunks. Ingest it before embedding.")

    vectors: list[list[float]] = []
    for offset in range(0, len(chunks), batch_size):
        batch = chunks[offset : offset + batch_size]
        batch_vectors = provider.embed_documents([chunk.content for chunk in batch])
        if len(batch_vectors) != len(batch):
            raise ValueError("Embedding provider returned an unexpected number of vectors.")
        vectors.extend(batch_vectors)

    for vector in vectors:
        if len(vector) != provider.dimensions:
            raise ValueError("Embedding dimension does not match provider metadata.")
        if not all(isfinite(value) for value in vector):
            raise ValueError("Embedding vectors must contain only finite numbers.")

    try:
        db.execute(
            delete(StoredChunkEmbedding).where(
                StoredChunkEmbedding.chunk_id.in_([chunk.id for chunk in chunks])
            )
        )
        db.add_all(
            [
                StoredChunkEmbedding(
                    id=uuid4().hex,
                    chunk_id=chunk.id,
                    model_name=provider.model_name,
                    dimensions=provider.dimensions,
                    vector=vector,
                    normalized=True,
                )
                for chunk, vector in zip(chunks, vectors, strict=True)
            ]
        )
        db.commit()
    except Exception:
        db.rollback()
        raise

    return len(vectors)
