"""Semantic retrieval endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.knowledge_base import KnowledgeBase
from app.schemas.retrieval import RetrievalRequest, RetrievalResponse, RetrievedChunk
from app.services.embeddings.local import get_local_embedding_provider
from app.services.retrieval_service import search_knowledge_base

router = APIRouter(
    prefix="/knowledge-bases",
    tags=["Retrieval"],
)


@router.post(
    "/{knowledge_base_id}/search",
    response_model=RetrievalResponse,
)
def search_knowledge_base_endpoint(
    knowledge_base_id: str,
    payload: RetrievalRequest,
    db: Session = Depends(get_db),
) -> RetrievalResponse:
    """Search embedded chunks using similarity and diversity controls."""

    if db.get(KnowledgeBase, knowledge_base_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Knowledge base not found.",
        )

    settings = get_settings()
    try:
        provider = get_local_embedding_provider(settings.embedding_model_name)
        matches = search_knowledge_base(
            knowledge_base_id=knowledge_base_id,
            query=payload.query,
            provider=provider,
            db=db,
            top_k=payload.top_k,
            max_chunks_per_document=payload.max_chunks_per_document,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc

    return RetrievalResponse(
        knowledge_base_id=knowledge_base_id,
        query=payload.query,
        model_name=provider.model_name,
        dimensions=provider.dimensions,
        results=[
            RetrievedChunk(
                chunk_id=match.chunk_id,
                document_id=match.document_id,
                filename=match.filename,
                content=match.content,
                page_start=match.page_start,
                page_end=match.page_end,
                score=match.score,
            )
            for match in matches
        ],
    )
