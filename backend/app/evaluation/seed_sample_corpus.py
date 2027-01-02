"""Seed the local evaluation knowledge base with original technical reference documents.

Run from the backend directory:
    python -m app.evaluation.seed_sample_corpus --knowledge-base-id <id>

The operation is idempotent by filename within the selected knowledge base:
existing files with the same names are skipped. Source documents are copied
into the normal ignored upload-storage directory, then ingested and embedded.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from uuid import uuid4

from sqlalchemy import func, select

from app.core.config import get_settings
from app.db.session import SessionLocal
from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.models.knowledge_base import KnowledgeBase
from app.services.document_processor import process_document
from app.services.embedding_service import embed_document_chunks
from app.services.embeddings.local import get_local_embedding_provider

BACKEND_ROOT = Path(__file__).resolve().parents[2]
CORPUS_DIRECTORY = BACKEND_ROOT / "evaluation" / "sample_corpus"
UPLOAD_DIRECTORY = BACKEND_ROOT / "storage" / "uploads"


def _counts(db, document_id: str) -> tuple[int, int]:
    chunks = db.scalar(
        select(func.count())
        .select_from(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document_id)
    ) or 0
    embeddings = db.scalar(
        select(func.count())
        .select_from(StoredChunkEmbedding)
        .join(
            StoredDocumentChunk,
            StoredChunkEmbedding.chunk_id == StoredDocumentChunk.id,
        )
        .where(StoredDocumentChunk.document_id == document_id)
    ) or 0
    return int(chunks), int(embeddings)


def seed(knowledge_base_id: str) -> int:
    """Ingest and embed each sample document once in the selected knowledge base."""
    source_files = sorted(CORPUS_DIRECTORY.glob("*.txt"))
    if not source_files:
        raise ValueError(f"No sample TXT files found in {CORPUS_DIRECTORY}")

    settings = get_settings()
    provider = None
    created = 0

    UPLOAD_DIRECTORY.mkdir(parents=True, exist_ok=True)

    with SessionLocal() as db:
        knowledge_base = db.get(KnowledgeBase, knowledge_base_id)
        if knowledge_base is None:
            raise ValueError(f"Knowledge base not found: {knowledge_base_id}")

        print(f"Knowledge base: {knowledge_base.name} ({knowledge_base.id})")
        print(f"Sample documents available: {len(source_files)}")

        for source_path in source_files:
            existing = db.scalar(
                select(Document).where(
                    Document.knowledge_base_id == knowledge_base_id,
                    Document.filename == source_path.name,
                )
            )
            if existing is not None:
                chunks, embeddings = _counts(db, existing.id)
                print(
                    f"SKIP {source_path.name}: already registered "
                    f"(status={existing.status}, chunks={chunks}, "
                    f"embeddings={embeddings})."
                )
                continue

            stored_path = UPLOAD_DIRECTORY / f"{uuid4().hex}.txt"
            shutil.copyfile(source_path, stored_path)

            document = Document(
                knowledge_base_id=knowledge_base_id,
                filename=source_path.name,
                file_path=str(stored_path),
                content_type="text/plain",
                file_size=stored_path.stat().st_size,
                status="pending",
            )
            db.add(document)
            db.commit()
            db.refresh(document)

            document = process_document(document, db)
            db.refresh(document)
            chunks, _ = _counts(db, document.id)

            if document.status != "completed" or chunks == 0:
                raise RuntimeError(
                    f"Ingestion failed for {source_path.name}: "
                    f"{document.error_message or 'no chunks were persisted'}"
                )

            if provider is None:
                provider = get_local_embedding_provider(settings.embedding_model_name)

            embedded = embed_document_chunks(
                document_id=document.id,
                db=db,
                provider=provider,
                batch_size=settings.embedding_batch_size,
            )
            if embedded != chunks:
                raise RuntimeError(
                    f"Embedding count mismatch for {source_path.name}: "
                    f"{embedded} embeddings for {chunks} chunks."
                )

            created += 1
            print(
                f"ADDED {source_path.name}: document_id={document.id}, "
                f"chunks={chunks}, embeddings={embedded}, "
                f"model={provider.model_name}."
            )

    print(f"\nNew documents added: {created}")
    print("Existing documents were left unchanged.")
    return created


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Seed a knowledge base with original OpenRAG evaluation documents."
    )
    parser.add_argument("--knowledge-base-id", required=True)
    args = parser.parse_args()

    try:
        seed(args.knowledge_base_id)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
