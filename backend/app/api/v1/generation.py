"""Grounded question-answering endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models.knowledge_base import KnowledgeBase
from app.schemas.generation import AnswerRequest, AnswerResponse
from app.services.embeddings.local import get_local_embedding_provider
from app.services.generation.huggingface import get_configured_generation_provider
from app.services.generation_service import generate_grounded_answer
from app.services.retrieval_service import search_knowledge_base

router = APIRouter(
    prefix="/knowledge-bases",
    tags=["Generation"],
)


@router.post(
    "/{knowledge_base_id}/ask",
    response_model=AnswerResponse,
)
def ask_knowledge_base_endpoint(
    knowledge_base_id: str,
    payload: AnswerRequest,
    db: Session = Depends(get_db),
) -> AnswerResponse:
    """Answer a question using diversified knowledge-base evidence."""

    if db.get(KnowledgeBase, knowledge_base_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Knowledge base not found.",
        )

    settings = get_settings()
    try:
        embedding_provider = get_local_embedding_provider(settings.embedding_model_name)
        matches = search_knowledge_base(
            knowledge_base_id=knowledge_base_id,
            query=payload.question,
            provider=embedding_provider,
            db=db,
            top_k=payload.top_k,
            max_chunks_per_document=payload.max_chunks_per_document,
        )

        if not matches:
            return AnswerResponse(
                knowledge_base_id=knowledge_base_id,
                question=payload.question,
                answer=(
                    "The available documents do not contain enough information "
                    "to answer this question."
                ),
                status="insufficient_context",
                model_name=settings.generation_model_name,
                retrieval_model_name=embedding_provider.model_name,
                citations=[],
            )

        generation_provider = get_configured_generation_provider()
        generated = generate_grounded_answer(
            question=payload.question,
            matches=matches,
            provider=generation_provider,
            max_context_characters=settings.generation_context_max_characters,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc

    return AnswerResponse(
        knowledge_base_id=knowledge_base_id,
        question=payload.question,
        answer=generated.answer,
        status=generated.status,
        model_name=generation_provider.model_name,
        retrieval_model_name=embedding_provider.model_name,
        citations=generated.citations,
    )
