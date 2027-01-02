import pytest

from app.services.retrieval_service import RetrievalMatch, _select_diverse_matches


def make_match(
    *,
    chunk_id: str,
    document_id: str,
    content: str,
    score: float,
) -> RetrievalMatch:
    return RetrievalMatch(
        chunk_id=chunk_id,
        document_id=document_id,
        filename=f"{document_id}.pdf",
        content=content,
        page_start=1,
        page_end=2,
        score=score,
    )


def test_selection_suppresses_exact_duplicates_after_normalization() -> None:
    matches = [
        make_match(
            chunk_id="chunk-1",
            document_id="document-1",
            content="OpenRAG provides semantic retrieval.",
            score=0.95,
        ),
        make_match(
            chunk_id="chunk-2",
            document_id="document-2",
            content="  openrag   PROVIDES semantic retrieval. ",
            score=0.90,
        ),
        make_match(
            chunk_id="chunk-3",
            document_id="document-3",
            content="OpenRAG supports document-grounded answers.",
            score=0.85,
        ),
    ]

    results = _select_diverse_matches(
        matches,
        top_k=5,
        max_chunks_per_document=2,
    )

    assert [match.chunk_id for match in results] == ["chunk-1", "chunk-3"]


def test_selection_limits_chunks_per_document() -> None:
    matches = [
        make_match(
            chunk_id="chunk-1",
            document_id="document-1",
            content="First distinct passage.",
            score=0.99,
        ),
        make_match(
            chunk_id="chunk-2",
            document_id="document-1",
            content="Second distinct passage.",
            score=0.97,
        ),
        make_match(
            chunk_id="chunk-3",
            document_id="document-1",
            content="Third distinct passage.",
            score=0.95,
        ),
        make_match(
            chunk_id="chunk-4",
            document_id="document-2",
            content="A passage from another document.",
            score=0.90,
        ),
    ]

    results = _select_diverse_matches(
        matches,
        top_k=5,
        max_chunks_per_document=2,
    )

    assert [match.chunk_id for match in results] == [
        "chunk-1",
        "chunk-2",
        "chunk-4",
    ]


def test_selection_preserves_similarity_order() -> None:
    matches = [
        make_match(
            chunk_id="chunk-3",
            document_id="document-3",
            content="Third passage.",
            score=0.70,
        ),
        make_match(
            chunk_id="chunk-1",
            document_id="document-1",
            content="First passage.",
            score=0.95,
        ),
        make_match(
            chunk_id="chunk-2",
            document_id="document-2",
            content="Second passage.",
            score=0.85,
        ),
    ]

    results = _select_diverse_matches(
        matches,
        top_k=2,
        max_chunks_per_document=2,
    )

    assert [match.chunk_id for match in results] == ["chunk-1", "chunk-2"]


def test_selection_uses_deterministic_tie_breaking() -> None:
    matches = [
        make_match(
            chunk_id="chunk-b",
            document_id="document-1",
            content="Passage B.",
            score=0.80,
        ),
        make_match(
            chunk_id="chunk-a",
            document_id="document-1",
            content="Passage A.",
            score=0.80,
        ),
    ]

    results = _select_diverse_matches(
        matches,
        top_k=2,
        max_chunks_per_document=2,
    )

    assert [match.chunk_id for match in results] == ["chunk-a", "chunk-b"]


def test_selection_rejects_invalid_document_limit() -> None:
    with pytest.raises(ValueError, match="max_chunks_per_document"):
        _select_diverse_matches(
            [],
            top_k=5,
            max_chunks_per_document=0,
        )


def test_selection_rejects_invalid_top_k() -> None:
    with pytest.raises(ValueError, match="top_k"):
        _select_diverse_matches(
            [],
            top_k=0,
            max_chunks_per_document=2,
        )


def test_selection_skips_empty_content() -> None:
    matches = [
        make_match(
            chunk_id="chunk-1",
            document_id="document-1",
            content="   \n  ",
            score=0.99,
        ),
        make_match(
            chunk_id="chunk-2",
            document_id="document-2",
            content="Useful evidence.",
            score=0.90,
        ),
    ]

    results = _select_diverse_matches(
        matches,
        top_k=5,
        max_chunks_per_document=2,
    )

    assert [match.chunk_id for match in results] == ["chunk-2"]
