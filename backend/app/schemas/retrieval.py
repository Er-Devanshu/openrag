"""Request and response schemas for semantic retrieval."""

from pydantic import BaseModel, Field


class RetrievalRequest(BaseModel):
    """Semantic search request scoped to one knowledge base."""

    query: str = Field(min_length=1, max_length=4000)
    top_k: int = Field(default=5, ge=1, le=50)
    max_chunks_per_document: int = Field(default=2, ge=1, le=50)


class RetrievedChunk(BaseModel):
    """A matching document chunk with source provenance."""

    chunk_id: str
    document_id: str
    filename: str
    content: str
    page_start: int
    page_end: int
    score: float


class RetrievalResponse(BaseModel):
    """Ranked semantic search results."""

    knowledge_base_id: str
    query: str
    model_name: str
    dimensions: int
    results: list[RetrievedChunk]
