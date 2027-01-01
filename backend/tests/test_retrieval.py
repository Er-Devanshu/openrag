from collections.abc import Iterator, Sequence

import httpx
import pytest
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app


class FakeProvider:
    model_name = "test/retrieval"
    dimensions = 3

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        vectors = []
        for text in texts:
            lowered = text.lower()
            if "query: technology" in lowered or "technology" in lowered:
                vectors.append([1.0, 0.0, 0.0])
            elif "finance" in lowered:
                vectors.append([0.0, 1.0, 0.0])
            else:
                vectors.append([0.0, 0.0, 1.0])
        return vectors


@pytest.fixture
def test_app(tmp_path, monkeypatch: pytest.MonkeyPatch) -> Iterator[FastAPI]:
    monkeypatch.setattr("app.services.document_storage.UPLOAD_DIRECTORY", tmp_path)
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
    monkeypatch.setattr(
        "app.api.v1.retrieval.get_local_embedding_provider",
        lambda model_name: FakeProvider(),
    )
    monkeypatch.setattr(
        "app.api.v1.documents.get_local_embedding_provider",
        lambda model_name: FakeProvider(),
    )

    yield app

    app.dependency_overrides.clear()
    engine.dispose()


@pytest.mark.anyio
async def test_search_returns_relevant_chunks_in_similarity_order(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        kb_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Semantic Retrieval Test"},
        )
        assert kb_response.status_code == 201
        knowledge_base_id = kb_response.json()["id"]

        documents = [
            ("technology.txt", b"Technology engineering and software systems."),
            ("finance.txt", b"Finance accounting and investment reporting."),
        ]
        for filename, content in documents:
            upload = await client.post(
                f"/api/v1/knowledge-bases/{knowledge_base_id}/documents",
                files={"file": (filename, content, "text/plain")},
            )
            assert upload.status_code == 201
            document_id = upload.json()["id"]

            ingest = await client.post(
                f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/ingest"
            )
            assert ingest.status_code == 200

            embed = await client.post(
                f"/api/v1/knowledge-bases/{knowledge_base_id}/documents/{document_id}/embed"
            )
            assert embed.status_code == 200

        search = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/search",
            json={"query": "technology", "top_k": 2},
        )

    assert search.status_code == 200
    payload = search.json()
    assert payload["model_name"] == "test/retrieval"
    assert payload["dimensions"] == 3
    assert len(payload["results"]) == 2
    assert payload["results"][0]["filename"] == "technology.txt"
    assert payload["results"][0]["score"] == pytest.approx(1.0)
    assert payload["results"][1]["filename"] == "finance.txt"
    assert payload["results"][1]["score"] == pytest.approx(0.0)


@pytest.mark.anyio
async def test_search_rejects_unknown_knowledge_base(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/knowledge-bases/unknown/search",
            json={"query": "technology"},
        )

    assert response.status_code == 404


@pytest.mark.anyio
async def test_search_returns_empty_results_when_no_embeddings_exist(
    test_app: FastAPI,
) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        kb_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Empty Retrieval Test"},
        )
        knowledge_base_id = kb_response.json()["id"]

        response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/search",
            json={"query": "technology"},
        )

    assert response.status_code == 200
    assert response.json()["results"] == []


@pytest.mark.anyio
async def test_search_validates_top_k(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        kb_response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Invalid Top K Test"},
        )
        knowledge_base_id = kb_response.json()["id"]

        response = await client.post(
            f"/api/v1/knowledge-bases/{knowledge_base_id}/search",
            json={"query": "technology", "top_k": 0},
        )

    assert response.status_code == 422
