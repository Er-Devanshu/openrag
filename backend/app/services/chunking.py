"""Deterministic, page-aware text chunking for knowledge ingestion."""

from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True, slots=True)
class ChunkingConfig:
    """Character-based chunking settings pending model-specific token sizing."""

    chunk_size: int = 1200
    chunk_overlap: int = 150

    def __post_init__(self) -> None:
        if self.chunk_size < 1:
            raise ValueError("chunk_size must be greater than zero.")
        if self.chunk_overlap < 0:
            raise ValueError("chunk_overlap cannot be negative.")
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("chunk_overlap must be smaller than chunk_size.")


@dataclass(frozen=True, slots=True)
class DocumentChunk:
    """A text chunk with stable identity and source provenance."""

    id: str
    document_id: str
    chunk_index: int
    content: str
    page_start: int
    page_end: int
    metadata: dict[str, int | str]


def _window_end(text: str, start: int, limit: int) -> int:
    """Prefer a nearby whitespace boundary without exceeding the size limit."""

    hard_end = min(start + limit, len(text))
    if hard_end == len(text):
        return hard_end

    boundary = text.rfind(" ", start + limit // 2, hard_end)
    return boundary if boundary > start else hard_end


def _chunk_page(text: str, config: ChunkingConfig) -> list[tuple[str, int, int]]:
    """Return page-local chunks and offsets in normalized page text."""

    normalized = " ".join(text.split())
    if not normalized:
        return []

    chunks: list[tuple[str, int, int]] = []
    start = 0

    while start < len(normalized):
        end = _window_end(normalized, start, config.chunk_size)
        raw_content = normalized[start:end]
        content = raw_content.strip()

        if content:
            leading_trim = len(raw_content) - len(raw_content.lstrip())
            trailing_trim = len(raw_content) - len(raw_content.rstrip())
            chunks.append(
                (
                    content,
                    start + leading_trim,
                    end - trailing_trim,
                )
            )

        if end >= len(normalized):
            break

        next_start = max(start + 1, end - config.chunk_overlap)
        if next_start < len(normalized) and normalized[next_start] != " ":
            whitespace = normalized.rfind(" ", start, next_start)
            if whitespace > start:
                next_start = whitespace + 1
        start = next_start

    return chunks


def chunk_document(
    *,
    document_id: str,
    pages: list[str],
    config: ChunkingConfig | None = None,
) -> list[DocumentChunk]:
    """Chunk extracted pages without crossing page boundaries.

    Page numbers are one-based. Chunk IDs are deterministic for a given
    document, ordered chunk position, and content.
    """

    if not document_id.strip():
        raise ValueError("document_id cannot be empty.")

    settings = config or ChunkingConfig()
    chunks: list[DocumentChunk] = []

    for page_number, page_text in enumerate(pages, start=1):
        for content, char_start, char_end in _chunk_page(page_text, settings):
            chunk_index = len(chunks)
            digest = sha256(
                f"{document_id}:{chunk_index}:{content}".encode("utf-8")
            ).hexdigest()[:32]
            chunks.append(
                DocumentChunk(
                    id=digest,
                    document_id=document_id,
                    chunk_index=chunk_index,
                    content=content,
                    page_start=page_number,
                    page_end=page_number,
                    metadata={
                        "document_id": document_id,
                        "chunk_index": chunk_index,
                        "page_start": page_number,
                        "page_end": page_number,
                        "normalized_char_start": char_start,
                        "normalized_char_end": char_end,
                    },
                )
            )

    return chunks
