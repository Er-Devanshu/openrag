from pydantic import BaseModel


class DocumentEmbeddingResponse(BaseModel):
    """Summary of a document embedding operation."""

    document_id: str
    embedded_chunks: int
    model_name: str
    dimensions: int
