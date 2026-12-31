from pathlib import Path

from app.services.document_ingestion import (
    extract_pages_from_file,
    extract_text_from_file,
)


def test_extract_text_from_txt_file(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_text(
        "OpenRAG document extraction test.",
        encoding="utf-8",
    )

    extracted_text = extract_text_from_file(
        str(file_path),
        "text/plain",
    )

    assert extracted_text == "OpenRAG document extraction test."


def test_extract_pages_from_txt_file(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_text("First line.\\nSecond line.", encoding="utf-8")

    pages = extract_pages_from_file(str(file_path), "text/plain")

    assert pages == ["First line.\\nSecond line."]


def test_extract_pages_from_pdf_file(tmp_path: Path, monkeypatch) -> None:
    file_path = tmp_path / "sample.pdf"
    file_path.write_bytes(b"%PDF-test")

    class FakePage:
        def __init__(self, content: str) -> None:
            self.content = content

        def extract_text(self) -> str:
            return self.content

    class FakePdfReader:
        is_encrypted = False
        pages = [FakePage("Page one."), FakePage("Page two.")]

        def __init__(self, path: str) -> None:
            assert path == str(file_path)

    monkeypatch.setattr(
        "app.services.document_ingestion.PdfReader",
        FakePdfReader,
    )

    pages = extract_pages_from_file(str(file_path), "application/pdf")

    assert pages == ["Page one.", "Page two."]
    assert extract_text_from_file(str(file_path), "application/pdf") == (
        "Page one.\\n\\nPage two."
    )
