"""Request and response schemas for grounded answer generation."""

from typing import Literal

from pydantic import BaseModel, Field


class AnswerRequest(BaseModel):
    """Question-answering request scoped to one knowledge base."""

    question: str = Field(min_length=1, max_length=4000)
    top_k: int = Field(default=5, ge=1, le=20)
    max_chunks_per_document: int = Field(default=2, ge=1, le=20)


class AnswerCitation(BaseModel):
    """A retrieved source cited by the generated answer."""

    source_id: str
    chunk_id: str
    document_id: str
    filename: str
    page_start: int
    page_end: int
    excerpt: str
    retrieval_score: float


class AnswerResponse(BaseModel):
    """Grounded answer and its validated source references."""

    knowledge_base_id: str
    question: str
    answer: str
    status: Literal["answered", "insufficient_context"]
    model_name: str
    retrieval_model_name: str
    citations: list[AnswerCitation]
