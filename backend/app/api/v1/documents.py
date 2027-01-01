from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.document import Document
from app.models.knowledge_base import KnowledgeBase
from app.schemas.document import DocumentResponse, DocumentTextResponse
from app.schemas.embedding import DocumentEmbeddingResponse
from app.services.document_processor import process_document
from app.services.document_storage import validate_and_store_upload
from app.services.embedding_service import embed_document_chunks
from app.services.embeddings.local import get_local_embedding_provider

router = APIRouter(
    prefix="/knowledge-bases",
    tags=["Documents"],
)


@router.post(
    "/{knowledge_base_id}/documents",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
def upload_document(
    knowledge_base_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> Document:
    """Upload a PDF or TXT document to a knowledge base."""

    knowledge_base = db.get(KnowledgeBase, knowledge_base_id)

    if knowledge_base is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Knowledge base not found.",
        )

    try:
        file_path, content_type, file_size = validate_and_store_upload(file)
    finally:
        file.file.close()

    document = Document(
        knowledge_base_id=knowledge_base_id,
        filename=Path((file.filename or "").replace("\\", "/")).name,
        file_path=file_path,
        content_type=content_type,
        file_size=file_size,
        status="pending",
    )

    try:
        db.add(document)
        db.commit()
        db.refresh(document)
    except Exception:
        db.rollback()
        Path(file_path).unlink(missing_ok=True)
        raise

    return document


@router.post(
    "/{knowledge_base_id}/documents/{document_id}/ingest",
    response_model=DocumentResponse,
)
def ingest_document(
    knowledge_base_id: str,
    document_id: str,
    db: Session = Depends(get_db),
) -> Document:
    """Extract, chunk and persist text from an uploaded document."""

    statement = select(Document).where(
        Document.id == document_id,
        Document.knowledge_base_id == knowledge_base_id,
    )
    document = db.scalar(statement)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found in this knowledge base.",
        )

    if document.status == "processing":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Document is already being processed.",
        )

    return process_document(document, db)


@router.post(
    "/{knowledge_base_id}/documents/{document_id}/embed",
    response_model=DocumentEmbeddingResponse,
)
def embed_document(
    knowledge_base_id: str,
    document_id: str,
    db: Session = Depends(get_db),
) -> DocumentEmbeddingResponse:
    """Generate and persist local embeddings for an ingested document."""

    document = db.scalar(
        select(Document).where(
            Document.id == document_id,
            Document.knowledge_base_id == knowledge_base_id,
        )
    )
    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found in this knowledge base.",
        )
    if document.status != "completed":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ingest the document successfully before generating embeddings.",
        )

    settings = get_settings()
    try:
        provider = get_local_embedding_provider(settings.embedding_model_name)
        embedded_chunks = embed_document_chunks(
            document_id=document.id,
            db=db,
            provider=provider,
            batch_size=settings.embedding_batch_size,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc

    return DocumentEmbeddingResponse(
        document_id=document.id,
        embedded_chunks=embedded_chunks,
        model_name=provider.model_name,
        dimensions=provider.dimensions,
    )


@router.get(
    "/{knowledge_base_id}/documents/{document_id}/text",
    response_model=DocumentTextResponse,
)
def get_document_text(
    knowledge_base_id: str,
    document_id: str,
    db: Session = Depends(get_db),
) -> DocumentTextResponse:
    """Return extracted text for a successfully processed document."""

    statement = select(Document).where(
        Document.id == document_id,
        Document.knowledge_base_id == knowledge_base_id,
    )
    document = db.scalar(statement)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found in this knowledge base.",
        )

    if document.status != "completed" or document.extracted_text is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Document text is not available. Ingest the document first.",
        )

    return DocumentTextResponse(
        document_id=document.id,
        filename=document.filename,
        extracted_text=document.extracted_text,
    )
