from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import StoredDocumentChunk
from app.services.chunking import chunk_document
from app.services.document_ingestion import extract_pages_from_file


def process_document(document: Document, db: Session) -> Document:
    """Extract, chunk, and atomically persist a document's searchable text."""

    document_id = document.id
    document.status = "processing"
    document.error_message = None
    document.extracted_text = None
    db.commit()
    db.refresh(document)

    try:
        pages = extract_pages_from_file(document.file_path, document.content_type)
        extracted_text = "\n\n".join(page for page in pages if page).strip()

        if not extracted_text:
            raise ValueError("No extractable text was found in the document.")

        chunks = chunk_document(document_id=document_id, pages=pages)

        if not chunks:
            raise ValueError("No text chunks could be created from the document.")

        # Replace chunks and document state in one transaction. If insertion
        # fails, the deletion is rolled back and no partial chunk set is stored.
        db.execute(
            delete(StoredDocumentChunk).where(
                StoredDocumentChunk.document_id == document_id
            )
        )
        db.add_all(
            [
                StoredDocumentChunk(
                    id=chunk.id,
                    document_id=chunk.document_id,
                    chunk_index=chunk.chunk_index,
                    content=chunk.content,
                    page_start=chunk.page_start,
                    page_end=chunk.page_end,
                    chunk_metadata=chunk.metadata,
                )
                for chunk in chunks
            ]
        )

        document.extracted_text = extracted_text
        document.status = "completed"
        document.error_message = None
        db.commit()

    except Exception as exc:
        db.rollback()

        failed_document = db.get(Document, document_id)
        if failed_document is None:
            raise

        failed_document.extracted_text = None
        failed_document.status = "failed"
        failed_document.error_message = str(exc)[:2000]
        db.execute(
            delete(StoredDocumentChunk).where(
                StoredDocumentChunk.document_id == document_id
            )
        )
        db.commit()
        db.refresh(failed_document)
        return failed_document

    db.refresh(document)
    return document
