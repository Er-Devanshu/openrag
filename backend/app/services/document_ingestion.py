from pathlib import Path

from pypdf import PdfReader


def extract_pages_from_file(file_path: str, content_type: str) -> list[str]:
    """Extract source text while retaining page boundaries where available."""

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("The uploaded document could not be found.")

    if content_type == "application/pdf":
        reader = PdfReader(str(path))

        if reader.is_encrypted:
            raise ValueError("Encrypted PDF files are not supported.")

        return [(page.extract_text() or "").strip() for page in reader.pages]

    if content_type == "text/plain":
        return [path.read_text(encoding="utf-8").strip()]

    raise ValueError("Unsupported document content type.")


def extract_text_from_file(file_path: str, content_type: str) -> str:
    """Extract text from a supported PDF or TXT file."""

    pages = extract_pages_from_file(file_path, content_type)
    return "\n\n".join(page for page in pages if page).strip()
