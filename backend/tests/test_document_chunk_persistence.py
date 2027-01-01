from collections.abc import Iterator
from pathlib import Path

import pytest
from sqlalchemy import create_engine, event, func, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.models.knowledge_base import KnowledgeBase
from app.services.document_processor import process_document


@pytest.fixture
def document_session(tmp_path: Path) -> Iterator[tuple[Session, Document, Path]]:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, "connect")
    def enable_sqlite_foreign_keys(dbapi_connection, connection_record) -> None:
        """Match SQLite foreign-key behavior used by the application engine."""
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(bind=engine)
    db = Session(engine, expire_on_commit=False)

    source_path = tmp_path / "source.txt"
    source_path.write_text("OpenRAG persistence test. " * 100, encoding="utf-8")

    knowledge_base = KnowledgeBase(name="Chunk persistence tests")
    db.add(knowledge_base)
    db.flush()

    document = Document(
        knowledge_base_id=knowledge_base.id,
        filename=source_path.name,
        file_path=str(source_path),
        content_type="text/plain",
        file_size=source_path.stat().st_size,
        status="pending",
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    yield db, document, source_path

    db.close()
    engine.dispose()


def test_ingestion_persists_ordered_chunks_and_provenance(
    document_session: tuple[Session, Document, Path],
) -> None:
    db, document, _ = document_session

    processed = process_document(document, db)

    chunks = db.scalars(
        select(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document.id)
        .order_by(StoredDocumentChunk.chunk_index)
    ).all()

    assert processed.status == "completed"
    assert len(chunks) > 1
    assert [chunk.chunk_index for chunk in chunks] == list(range(len(chunks)))
    assert all(chunk.content for chunk in chunks)
    assert all(chunk.page_start == 1 and chunk.page_end == 1 for chunk in chunks)
    assert chunks[0].chunk_metadata["normalized_char_start"] == 0
    assert chunks[0].chunk_metadata["document_id"] == document.id


def test_reingestion_replaces_old_chunks(
    document_session: tuple[Session, Document, Path],
) -> None:
    db, document, source_path = document_session
    process_document(document, db)

    old_chunk_ids = set(
        db.scalars(
            select(StoredDocumentChunk.id).where(
                StoredDocumentChunk.document_id == document.id
            )
        ).all()
    )
    source_path.write_text("Replacement source text.", encoding="utf-8")

    processed = process_document(document, db)

    chunks = db.scalars(
        select(StoredDocumentChunk).where(
            StoredDocumentChunk.document_id == document.id
        )
    ).all()

    assert processed.status == "completed"
    assert len(chunks) == 1
    assert chunks[0].content == "Replacement source text."
    assert chunks[0].id not in old_chunk_ids


def test_failed_reingestion_clears_stale_chunks(
    document_session: tuple[Session, Document, Path],
) -> None:
    db, document, source_path = document_session
    process_document(document, db)
    source_path.write_text("   \n", encoding="utf-8")

    processed = process_document(document, db)

    chunk_count = db.scalar(
        select(func.count())
        .select_from(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document.id)
    )

    assert processed.status == "failed"
    assert processed.extracted_text is None
    assert chunk_count == 0


def test_deleting_document_cascades_to_chunks(
    document_session: tuple[Session, Document, Path],
) -> None:
    db, document, _ = document_session
    process_document(document, db)

    db.delete(document)
    db.commit()

    chunk_count = db.scalar(
        select(func.count())
        .select_from(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document.id)
    )

    assert chunk_count == 0
