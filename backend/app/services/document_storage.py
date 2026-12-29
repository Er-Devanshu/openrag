from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile, status

MAX_FILE_SIZE = 10 * 1024 * 1024

BACKEND_ROOT = Path(__file__).resolve().parents[2]
UPLOAD_DIRECTORY = BACKEND_ROOT / "storage" / "uploads"

ALLOWED_EXTENSIONS = {".pdf", ".txt"}


def validate_and_store_upload(upload: UploadFile) -> tuple[str, str, int]:
    """Validate an uploaded PDF or TXT file and store it locally."""

    original_filename = Path(upload.filename or "").name

    if not original_filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A filename is required.",
        )

    if len(original_filename) > 255:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Filename must not exceed 255 characters.",
        )

    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail="Only PDF and TXT files are supported.",
        )

    file_content = upload.file.read(MAX_FILE_SIZE + 1)

    if not file_content:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file is empty.",
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="File size must not exceed 10 MB.",
        )

    if extension == ".pdf":
        if not file_content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The uploaded file is not a valid PDF.",
            )
        content_type = "application/pdf"

    else:
        try:
            file_content.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="TXT files must use UTF-8 encoding.",
            ) from exc

        if b"\x00" in file_content:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The TXT file contains invalid binary data.",
            )

        content_type = "text/plain"

    stored_filename = f"{uuid4().hex}{extension}"

    UPLOAD_DIRECTORY.mkdir(parents=True, exist_ok=True)

    file_path = UPLOAD_DIRECTORY / stored_filename
    file_path.write_bytes(file_content)

    return str(file_path), content_type, len(file_content)
