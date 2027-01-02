import json

import pytest

from app.evaluation.benchmark import load_dataset
from app.evaluation.metrics import aggregate_query_metrics, calculate_query_metrics


def test_metrics_are_perfect_when_all_relevant_chunks_are_retrieved() -> None:
    metrics = calculate_query_metrics(
        ["chunk-a", "chunk-b", "chunk-c"],
        ["chunk-a", "chunk-b"],
        k=3,
    )

    assert metrics["precision@3"] == pytest.approx(2 / 3)
    assert metrics["recall@3"] == pytest.approx(1.0)
    assert metrics["reciprocal_rank"] == pytest.approx(1.0)
    assert metrics["ndcg@3"] == pytest.approx(1.0)


def test_metrics_penalize_relevant_chunks_ranked_lower() -> None:
    metrics = calculate_query_metrics(
        ["irrelevant", "relevant-b", "relevant-a"],
        ["relevant-a", "relevant-b"],
        k=3,
    )

    assert metrics["precision@3"] == pytest.approx(2 / 3)
    assert metrics["recall@3"] == pytest.approx(1.0)
    assert metrics["reciprocal_rank"] == pytest.approx(0.5)
    assert metrics["ndcg@3"] < 1.0


def test_metrics_return_zero_when_no_relevant_chunk_is_retrieved() -> None:
    metrics = calculate_query_metrics(
        ["chunk-x", "chunk-y"],
        ["chunk-a"],
        k=5,
    )

    assert metrics == {
        "precision@5": 0.0,
        "recall@5": 0.0,
        "reciprocal_rank": 0.0,
        "ndcg@5": 0.0,
    }


def test_metrics_do_not_count_duplicate_relevant_hits_twice_for_recall() -> None:
    metrics = calculate_query_metrics(
        ["chunk-a", "chunk-a", "chunk-b"],
        ["chunk-a", "chunk-b"],
        k=3,
    )

    assert metrics["recall@3"] == pytest.approx(1.0)


def test_metrics_reject_invalid_k() -> None:
    with pytest.raises(ValueError, match="k must be at least 1"):
        calculate_query_metrics(["chunk-a"], ["chunk-a"], k=0)


def test_metrics_reject_empty_relevance_labels() -> None:
    with pytest.raises(ValueError, match="at least one relevant chunk"):
        calculate_query_metrics(["chunk-a"], [], k=5)


def test_aggregate_metrics_macro_average_queries() -> None:
    results = [
        {
            "precision@2": 1.0,
            "recall@2": 1.0,
            "reciprocal_rank": 1.0,
            "ndcg@2": 1.0,
        },
        {
            "precision@2": 0.0,
            "recall@2": 0.0,
            "reciprocal_rank": 0.0,
            "ndcg@2": 0.0,
        },
    ]

    aggregate = aggregate_query_metrics(results, k=2)

    assert aggregate == {
        "precision@2": 0.5,
        "recall@2": 0.5,
        "mrr": 0.5,
        "ndcg@2": 0.5,
    }


def test_aggregate_metrics_reject_empty_results() -> None:
    with pytest.raises(ValueError, match="empty evaluation result set"):
        aggregate_query_metrics([], k=5)


def test_dataset_loader_reads_valid_jsonl(tmp_path) -> None:
    dataset_path = tmp_path / "dataset.jsonl"
    dataset_path.write_text(
        json.dumps(
            {
                "query_id": "q-001",
                "query": "How does semantic retrieval work?",
                "relevant_chunk_ids": ["chunk-a", "chunk-b"],
            }
        )
        + "\n",
        encoding="utf-8",
    )

    dataset = load_dataset(dataset_path)

    assert len(dataset) == 1
    assert dataset[0]["query_id"] == "q-001"
    assert dataset[0]["relevant_chunk_ids"] == ["chunk-a", "chunk-b"]


def test_dataset_loader_rejects_duplicate_query_ids(tmp_path) -> None:
    dataset_path = tmp_path / "dataset.jsonl"
    record = {
        "query_id": "q-001",
        "query": "What is retrieval?",
        "relevant_chunk_ids": ["chunk-a"],
    }
    dataset_path.write_text(
        json.dumps(record) + "\n" + json.dumps(record) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Duplicate query_id"):
        load_dataset(dataset_path)


def test_dataset_loader_rejects_empty_relevance_labels(tmp_path) -> None:
    dataset_path = tmp_path / "dataset.jsonl"
    dataset_path.write_text(
        json.dumps(
            {
                "query_id": "q-001",
                "query": "What is retrieval?",
                "relevant_chunk_ids": [],
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="relevant_chunk_ids"):
        load_dataset(dataset_path)


def test_dataset_loader_rejects_empty_dataset(tmp_path) -> None:
    dataset_path = tmp_path / "dataset.jsonl"
    dataset_path.write_text("\n", encoding="utf-8")

    with pytest.raises(ValueError, match="dataset is empty"):
        load_dataset(dataset_path)
