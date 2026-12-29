from sqlalchemy.orm import Session

from app.models.document import Document
from app.services.document_ingestion import extract_text_from_file


def process_document(document: Document, db: Session) -> Document:
    """Extract and persist text for an uploaded document."""

    document.status = "processing"
    document.error_message = None
    document.extracted_text = None
    db.commit()
    db.refresh(document)

    try:
        extracted_text = extract_text_from_file(
            document.file_path,
            document.content_type,
        )

        if not extracted_text.strip():
            raise ValueError("No extractable text was found in the document.")

        document.extracted_text = extracted_text
        document.status = "completed"
        document.error_message = None

    except Exception as exc:
        document.extracted_text = None
        document.status = "failed"
        document.error_message = str(exc)[:2000]

    db.commit()
    db.refresh(document)

    return document
