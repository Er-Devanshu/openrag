from pathlib import Path

from app.services.document_ingestion import extract_text_from_file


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


def test_extract_text_from_pdf_file(tmp_path: Path, monkeypatch) -> None:
    file_path = tmp_path / "sample.pdf"
    file_path.write_bytes(b"%PDF-test")

    class FakePage:
        def extract_text(self) -> str:
            return "Extracted PDF content."

    class FakePdfReader:
        is_encrypted = False
        pages = [FakePage()]

        def __init__(self, path: str) -> None:
            assert path == str(file_path)

    monkeypatch.setattr(
        "app.services.document_ingestion.PdfReader",
        FakePdfReader,
    )

    extracted_text = extract_text_from_file(
        str(file_path),
        "application/pdf",
    )

    assert extracted_text == "Extracted PDF content."
