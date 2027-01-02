"""Ranking metrics for retrieval evaluation."""

from math import log2
from statistics import mean
from typing import Any


def calculate_query_metrics(
    retrieved_chunk_ids: list[str],
    relevant_chunk_ids: list[str],
    *,
    k: int,
) -> dict[str, float]:
    """Calculate binary relevance metrics for one query."""
    if k < 1:
        raise ValueError("k must be at least 1.")

    relevant = set(relevant_chunk_ids)
    if not relevant:
        raise ValueError("Each evaluation query must have at least one relevant chunk.")

    ranked = retrieved_chunk_ids[:k]
    relevant_hits = [chunk_id for chunk_id in ranked if chunk_id in relevant]

    precision = len(relevant_hits) / k
    recall = len(set(relevant_hits)) / len(relevant)

    reciprocal_rank = 0.0
    for rank, chunk_id in enumerate(ranked, start=1):
        if chunk_id in relevant:
            reciprocal_rank = 1.0 / rank
            break

    dcg = sum(
        1.0 / log2(rank + 1)
        for rank, chunk_id in enumerate(ranked, start=1)
        if chunk_id in relevant
    )
    ideal_hits = min(len(relevant), k)
    idcg = sum(1.0 / log2(rank + 1) for rank in range(1, ideal_hits + 1))
    ndcg = dcg / idcg if idcg else 0.0

    return {
        f"precision@{k}": precision,
        f"recall@{k}": recall,
        "reciprocal_rank": reciprocal_rank,
        f"ndcg@{k}": ndcg,
    }


def aggregate_query_metrics(
    query_results: list[dict[str, Any]],
    *,
    k: int,
) -> dict[str, float]:
    """Macro-average per-query metrics and report mean reciprocal rank."""
    if not query_results:
        raise ValueError("Cannot aggregate an empty evaluation result set.")

    return {
        f"precision@{k}": mean(
            float(result[f"precision@{k}"]) for result in query_results
        ),
        f"recall@{k}": mean(
            float(result[f"recall@{k}"]) for result in query_results
        ),
        "mrr": mean(float(result["reciprocal_rank"]) for result in query_results),
        f"ndcg@{k}": mean(float(result[f"ndcg@{k}"]) for result in query_results),
    }
