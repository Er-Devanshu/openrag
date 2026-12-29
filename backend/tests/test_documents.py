from collections.abc import Iterator

import httpx
import pytest
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app


@pytest.fixture
def test_app(
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[FastAPI]:
    """Create an isolated database and upload directory for document tests."""

    monkeypatch.setattr(
        "app.services.document_storage.UPLOAD_DIRECTORY",
        tmp_path,
    )

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    test_session = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db: Session = test_session()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    yield app

    app.dependency_overrides.clear()
    engine.dispose()


@pytest.mark.anyio
async def test_upload_and_ingest_txt_document(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        knowledge_base_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Document Test Knowledge Base"},
        )
        assert knowledge_base_response.status_code == 201

        knowledge_base_id = knowledge_base_response.json()["id"]

        upload_response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents",
            files={
                "file": (
                    "notes.txt",
                    b"OpenRAG extracts and stores document text.",
                    "text/plain",
                )
            },
        )

        assert upload_response.status_code == 201

        uploaded_document = upload_response.json()
        document_id = uploaded_document["id"]

        assert uploaded_document["status"] == "pending"
        assert uploaded_document["extracted_text"] is None
        assert uploaded_document["error_message"] is None

        ingest_response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest"
        )

        assert ingest_response.status_code == 200

        ingested_document = ingest_response.json()

        assert ingested_document["status"] == "completed"
        assert ingested_document["extracted_text"] == ("OpenRAG extracts and stores document text.")
        assert ingested_document["error_message"] is None

        text_response = await client.get(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text"
        )

        assert text_response.status_code == 200
        assert text_response.json()["extracted_text"] == (
            "OpenRAG extracts and stores document text."
        )


@pytest.mark.anyio
async def test_ingestion_marks_empty_text_document_as_failed(
    test_app: FastAPI,
) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        knowledge_base_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Empty Document Test"},
        )
        knowledge_base_id = knowledge_base_response.json()["id"]

        upload_response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents",
            files={
                "file": (
                    "empty.txt",
                    b"   \n",
                    "text/plain",
                )
            },
        )

        assert upload_response.status_code == 201
        document_id = upload_response.json()["id"]

        ingest_response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest"
        )

        assert ingest_response.status_code == 200

        document = ingest_response.json()

        assert document["status"] == "failed"
        assert document["extracted_text"] is None
        assert "No extractable text" in document["error_message"]


@pytest.mark.anyio
async def test_ingest_document_returns_404_for_unknown_document(
    test_app: FastAPI,
) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        knowledge_base_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Missing Document Test"},
        )
        knowledge_base_id = knowledge_base_response.json()["id"]

        response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/unknown-document-id/ingest"
        )

    assert response.status_code == 404
    assert response.json()["detail"] == ("Document not found in this knowledge base.")


@pytest.mark.anyio
async def test_get_document_text_rejects_unprocessed_document(
    test_app: FastAPI,
) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        knowledge_base_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Unprocessed Document Test"},
        )
        knowledge_base_id = knowledge_base_response.json()["id"]

        upload_response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents",
            files={
                "file": (
                    "pending.txt",
                    b"Document is waiting for ingestion.",
                    "text/plain",
                )
            },
        )
        document_id = upload_response.json()["id"]

        response = await client.get(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/text"
        )

    assert response.status_code == 409
