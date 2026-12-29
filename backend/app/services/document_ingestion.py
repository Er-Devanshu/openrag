from pathlib import Path

from pypdf import PdfReader


def extract_text_from_file(file_path: str, content_type: str) -> str:
    """Extract text from a supported PDF or TXT file."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("The uploaded document could not be found.")

    if content_type == "application/pdf":
        reader = PdfReader(str(path))

        if reader.is_encrypted:
            raise ValueError("Encrypted PDF files are not supported.")

        extracted_pages = []

        for page in reader.pages:
            page_text = page.extract_text() or ""
            extracted_pages.append(page_text)

        return "\n\n".join(extracted_pages).strip()

    if content_type == "text/plain":
        return path.read_text(encoding="utf-8").strip()

    raise ValueError("Unsupported document content type.")
