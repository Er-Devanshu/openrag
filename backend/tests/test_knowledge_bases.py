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
def test_app() -> FastAPI:
    """Create an isolated in-memory database for API tests."""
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
async def test_create_knowledge_base(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/knowledge-bases",
            json={
                "name": "Engineering Documentation",
                "description": "Technical documents and guides.",
            },
        )

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "Engineering Documentation"
    assert data["description"] == "Technical documents and guides."
    assert "id" in data
    assert "created_at" in data


@pytest.mark.anyio
async def test_list_knowledge_bases(test_app: FastAPI) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "First Knowledge Base"},
        )

        await client.post(
            "/api/v1/knowledge-bases",
            json={"name": "Second Knowledge Base"},
        )

        response = await client.get("/api/v1/knowledge-bases")

    assert response.status_code == 200
    assert len(response.json()) == 2


@pytest.mark.anyio
async def test_create_knowledge_base_rejects_empty_name(
    test_app: FastAPI,
) -> None:
    transport = httpx.ASGITransport(app=test_app)

    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/knowledge-bases",
            json={"name": ""},
        )

    assert response.status_code == 422
