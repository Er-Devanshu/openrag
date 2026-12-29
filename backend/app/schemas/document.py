from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):
    """Document details returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    knowledge_base_id: str
    filename: str
    content_type: str
    file_size: int
    status: str
    extracted_text: str | None
    error_message: str | None
    created_at: datetime
    updated_at: datetime


class DocumentTextResponse(BaseModel):
    """Extracted text returned for a completed document."""

    document_id: str
    filename: str
    extracted_text: str
