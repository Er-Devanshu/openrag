from collections.abc import Iterator, Sequence
from pathlib import Path

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.models.knowledge_base import KnowledgeBase
from app.services.embedding_service import embed_document_chunks


class FakeEmbeddingProvider:
    model_name = "test/bge-small"
    dimensions = 3

    def __init__(self) -> None:
        self.batch_sizes: list[int] = []

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        self.batch_sizes.append(len(texts))
        return [[float(len(text)), 0.25, 0.5] for text in texts]


@pytest.fixture
def embedding_session(tmp_path: Path) -> Iterator[tuple[Session, Document]]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    db = Session(engine, expire_on_commit=False)
    knowledge_base = KnowledgeBase(name="Embedding tests")
    db.add(knowledge_base)
    db.flush()
    source_path = tmp_path / "embedding-source.txt"
    source_path.write_text("test", encoding="utf-8")
    document = Document(
        knowledge_base_id=knowledge_base.id,
        filename=source_path.name,
        file_path=str(source_path),
        content_type="text/plain",
        file_size=4,
        status="completed",
        extracted_text="first chunk second chunk third chunk",
    )
    db.add(document)
    db.flush()
    db.add_all(
        [
            StoredDocumentChunk(
                id=f"chunk-{index}",
                document_id=document.id,
                chunk_index=index,
                content=content,
                page_start=1,
                page_end=1,
                chunk_metadata={},
            )
            for index, content in enumerate(["first chunk", "second chunk", "third chunk"])
        ]
    )
    db.commit()
    yield db, document
    db.close()
    engine.dispose()


def test_embeddings_are_generated_in_batches_and_persisted(
    embedding_session: tuple[Session, Document],
) -> None:
    db, document = embedding_session
    provider = FakeEmbeddingProvider()

    count = embed_document_chunks(
        document_id=document.id,
        db=db,
        provider=provider,
        batch_size=2,
    )

    rows = db.scalars(
        select(StoredChunkEmbedding).order_by(StoredChunkEmbedding.chunk_id)
    ).all()
    assert count == 3
    assert provider.batch_sizes == [2, 1]
    assert len(rows) == 3
    assert all(row.model_name == provider.model_name for row in rows)
    assert all(row.dimensions == 3 and len(row.vector) == 3 for row in rows)
    assert all(row.normalized for row in rows)


def test_reembedding_replaces_existing_vectors(
    embedding_session: tuple[Session, Document],
) -> None:
    db, document = embedding_session
    provider = FakeEmbeddingProvider()
    embed_document_chunks(document_id=document.id, db=db, provider=provider)
    old_ids = set(db.scalars(select(StoredChunkEmbedding.id)).all())

    embed_document_chunks(document_id=document.id, db=db, provider=provider)
    rows = db.scalars(select(StoredChunkEmbedding)).all()

    assert len(rows) == 3
    assert not old_ids.intersection({row.id for row in rows})


def test_invalid_vector_does_not_replace_existing_embeddings(
    embedding_session: tuple[Session, Document],
) -> None:
    db, document = embedding_session
    provider = FakeEmbeddingProvider()
    embed_document_chunks(document_id=document.id, db=db, provider=provider)
    old_vectors = {
        row.chunk_id: row.vector for row in db.scalars(select(StoredChunkEmbedding)).all()
    }

    class InvalidProvider(FakeEmbeddingProvider):
        def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
            return [[float("nan"), 0.0, 0.0] for _ in texts]

    with pytest.raises(ValueError, match="finite numbers"):
        embed_document_chunks(document_id=document.id, db=db, provider=InvalidProvider())

    new_vectors = {
        row.chunk_id: row.vector for row in db.scalars(select(StoredChunkEmbedding)).all()
    }
    assert new_vectors == old_vectors


def test_embedding_requires_persisted_chunks(
    embedding_session: tuple[Session, Document],
) -> None:
    db, document = embedding_session
    db.query(StoredDocumentChunk).filter_by(document_id=document.id).delete()
    db.commit()

    with pytest.raises(ValueError, match="no persisted chunks"):
        embed_document_chunks(
            document_id=document.id,
            db=db,
            provider=FakeEmbeddingProvider(),
        )
