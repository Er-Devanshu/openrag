import pytest

from app.services.chunking import ChunkingConfig, chunk_document


def test_chunk_document_preserves_page_provenance() -> None:
    chunks = chunk_document(
        document_id="doc-123",
        pages=["First page content.", "Second page content."],
    )

    assert [chunk.content for chunk in chunks] == [
        "First page content.",
        "Second page content.",
    ]
    assert [chunk.page_start for chunk in chunks] == [1, 2]
    assert all(chunk.page_start == chunk.page_end for chunk in chunks)


def test_chunk_document_respects_size_and_overlap() -> None:
    text = " ".join(f"word{i}" for i in range(30))
    config = ChunkingConfig(chunk_size=40, chunk_overlap=10)

    chunks = chunk_document(
        document_id="doc-456",
        pages=[text],
        config=config,
    )

    assert len(chunks) > 1
    assert all(len(chunk.content) <= config.chunk_size for chunk in chunks)
    assert chunks[0].content.split()[-1] in chunks[1].content.split()


def test_chunk_ids_are_deterministic() -> None:
    kwargs = {
        "document_id": "doc-stable",
        "pages": ["Stable chunk identity should be reproducible."],
    }

    first = chunk_document(**kwargs)
    second = chunk_document(**kwargs)

    assert [chunk.id for chunk in first] == [chunk.id for chunk in second]


def test_chunk_document_skips_empty_pages_and_content() -> None:
    chunks = chunk_document(
        document_id="doc-empty",
        pages=["", "   ", "Useful content."],
    )

    assert len(chunks) == 1
    assert chunks[0].page_start == 3


@pytest.mark.parametrize(
    ("chunk_size", "chunk_overlap"),
    [(0, 0), (10, -1), (10, 10)],
)
def test_chunking_config_rejects_invalid_values(
    chunk_size: int,
    chunk_overlap: int,
) -> None:
    with pytest.raises(ValueError):
        ChunkingConfig(chunk_size=chunk_size, chunk_overlap=chunk_overlap)


def test_chunk_document_rejects_empty_document_id() -> None:
    with pytest.raises(ValueError, match="document_id"):
        chunk_document(document_id=" ", pages=["content"])
