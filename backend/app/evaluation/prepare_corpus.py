"""Repair stale document ingestion state and export a local evaluation corpus.

Run from the backend directory:
    python -m app.evaluation.prepare_corpus --knowledge-base-id <id>
    python -m app.evaluation.prepare_corpus --knowledge-base-id <id> --apply

The export is written under storage/, which is git-ignored. It can contain
private source-document text and must not be committed or uploaded.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import SessionLocal
from app.models.chunk_embedding import StoredChunkEmbedding
from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.models.knowledge_base import KnowledgeBase
from app.services.document_processor import process_document
from app.services.embedding_service import embed_document_chunks
from app.services.embeddings.local import get_local_embedding_provider


def _document_counts(db: Session, document_id: str) -> tuple[int, int]:
    chunk_count = db.scalar(
        select(func.count())
        .select_from(StoredDocumentChunk)
        .where(StoredDocumentChunk.document_id == document_id)
    ) or 0
    embedding_count = db.scalar(
        select(func.count())
        .select_from(StoredChunkEmbedding)
        .join(
            StoredDocumentChunk,
            StoredChunkEmbedding.chunk_id == StoredDocumentChunk.id,
        )
        .where(StoredDocumentChunk.document_id == document_id)
    ) or 0
    return int(chunk_count), int(embedding_count)


def _export_corpus(db: Session, knowledge_base_id: str, output_path: Path) -> int:
    rows = db.execute(
        select(StoredDocumentChunk, Document)
        .join(Document, StoredDocumentChunk.document_id == Document.id)
        .where(
            Document.knowledge_base_id == knowledge_base_id,
            Document.status == "completed",
        )
        .order_by(Document.filename, StoredDocumentChunk.chunk_index)
    ).all()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as output:
        for chunk, document in rows:
            record = {
                "chunk_id": chunk.id,
                "document_id": document.id,
                "filename": document.filename,
                "chunk_index": chunk.chunk_index,
                "page_start": chunk.page_start,
                "page_end": chunk.page_end,
                "content": chunk.content,
            }
            output.write(json.dumps(record, ensure_ascii=False) + "\n")
    return len(rows)


def prepare_corpus(
    knowledge_base_id: str,
    *,
    apply_changes: bool,
    output_path: Path,
) -> int:
    """Inspect the KB; optionally repair missing chunks/embeddings and export."""
    settings = get_settings()
    provider = None

    with SessionLocal() as db:
        knowledge_base = db.get(KnowledgeBase, knowledge_base_id)
        if knowledge_base is None:
            raise ValueError(f"Knowledge base not found: {knowledge_base_id}")

        documents = db.scalars(
            select(Document)
            .where(Document.knowledge_base_id == knowledge_base_id)
            .order_by(Document.filename, Document.created_at)
        ).all()

        if not documents:
            print("No documents found in this knowledge base.")
            return 0

        print(f"Knowledge base: {knowledge_base.name} ({knowledge_base.id})")
        print(f"Documents found: {len(documents)}")

        for document in documents:
            chunks, embeddings = _document_counts(db, document.id)
            print(
                f"- {document.filename}: status={document.status}, "
                f"chunks={chunks}, embeddings={embeddings}"
            )

            if not apply_changes:
                if document.status == "completed" and chunks == 0:
                    print("  ACTION: re-ingest this completed document.")
                elif document.status == "completed" and chunks > 0 and embeddings < chunks:
                    print("  ACTION: generate missing embeddings.")
                elif document.status != "completed":
                    print("  SKIP: document is not completed; inspect its ingestion state.")
                continue

            if document.status != "completed":
                print("  SKIP: only completed documents are automatically repaired.")
                continue

            if chunks == 0:
                source_path = Path(document.file_path)
                if not source_path.is_file():
                    print(f"  ERROR: source file is missing: {source_path}")
                    continue

                document = process_document(document, db)
                db.refresh(document)
                chunks, embeddings = _document_counts(db, document.id)
                if document.status != "completed" or chunks == 0:
                    print(
                        f"  ERROR: re-ingestion failed: "
                        f"{document.error_message or 'no chunks were persisted'}"
                    )
                    continue
                print(f"  REPAIRED: persisted {chunks} chunks.")

            if chunks > 0 and embeddings < chunks:
                if provider is None:
                    provider = get_local_embedding_provider(settings.embedding_model_name)
                embedded = embed_document_chunks(
                    document_id=document.id,
                    db=db,
                    provider=provider,
                    batch_size=settings.embedding_batch_size,
                )
                print(f"  EMBEDDED: {embedded} chunks using {provider.model_name}.")

        if not apply_changes:
            print("\nDry run only. No database changes were made.")
            print("Re-run with --apply to repair completed documents and export the corpus.")
            return 0

        exported = _export_corpus(db, knowledge_base_id, output_path)
        print(f"\nExported chunk records: {exported}")
        print(f"Local corpus file: {output_path.resolve()}")
        print("The export may contain private document text; do not commit or upload it.")
        return exported


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Repair missing chunks/embeddings and export a local RAG corpus."
    )
    parser.add_argument("--knowledge-base-id", required=True)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Persist repairs and export corpus. Without this flag, only inspect.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("storage/evaluation_corpus.jsonl"),
        help="Local JSONL output path (default: storage/evaluation_corpus.jsonl).",
    )
    args = parser.parse_args()

    try:
        prepare_corpus(
            args.knowledge_base_id,
            apply_changes=args.apply,
            output_path=args.output,
        )
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
