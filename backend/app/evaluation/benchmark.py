"""Run a labelled retrieval benchmark against a running OpenRAG API."""

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.evaluation.metrics import aggregate_query_metrics, calculate_query_metrics


def load_dataset(path: Path) -> list[dict[str, Any]]:
    """Load and validate a JSONL retrieval evaluation dataset."""
    if not path.is_file():
        raise FileNotFoundError(f"Evaluation dataset does not exist: {path}")

    queries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    with path.open(encoding="utf-8") as dataset_file:
        for line_number, line in enumerate(dataset_file, start=1):
            if not line.strip():
                continue

            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON on dataset line {line_number}: {exc.msg}"
                ) from exc

            if not isinstance(item, dict):
                raise ValueError(f"Dataset line {line_number} must contain a JSON object.")

            query_id = item.get("query_id")
            query = item.get("query")
            relevant_chunk_ids = item.get("relevant_chunk_ids")

            if not isinstance(query_id, str) or not query_id.strip():
                raise ValueError(f"Dataset line {line_number} needs a non-empty query_id.")
            if query_id in seen_ids:
                raise ValueError(f"Duplicate query_id on dataset line {line_number}: {query_id}")
            if not isinstance(query, str) or not query.strip():
                raise ValueError(f"Dataset line {line_number} needs a non-empty query.")
            if (
                not isinstance(relevant_chunk_ids, list)
                or not relevant_chunk_ids
                or not all(isinstance(value, str) and value.strip() for value in relevant_chunk_ids)
            ):
                raise ValueError(
                    f"Dataset line {line_number} needs a non-empty list of relevant_chunk_ids."
                )
            if len(set(relevant_chunk_ids)) != len(relevant_chunk_ids):
                raise ValueError(
                    f"Dataset line {line_number} contains duplicate relevant_chunk_ids."
                )

            seen_ids.add(query_id)
            queries.append(
                {
                    "query_id": query_id,
                    "query": query.strip(),
                    "relevant_chunk_ids": relevant_chunk_ids,
                }
            )

    if not queries:
        raise ValueError(f"Evaluation dataset is empty: {path}")

    return queries


def search_api(
    *,
    base_url: str,
    knowledge_base_id: str,
    query: str,
    top_k: int,
    max_chunks_per_document: int,
    timeout_seconds: float,
) -> dict[str, Any]:
    """Call the existing OpenRAG semantic search endpoint."""
    url = (
        f"{base_url.rstrip('/')}/api/v1/knowledge-bases/"
        f"{knowledge_base_id}/search"
    )
    payload = json.dumps(
        {
            "query": query,
            "top_k": top_k,
            "max_chunks_per_document": max_chunks_per_document,
        }
    ).encode("utf-8")

    request = Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=timeout_seconds) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"OpenRAG API returned HTTP {exc.code}: {body}") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not connect to OpenRAG API: {exc.reason}") from exc
    except (TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"OpenRAG API request failed: {exc}") from exc

    if not isinstance(result, dict) or not isinstance(result.get("results"), list):
        raise RuntimeError("OpenRAG API returned an unexpected search response.")

    return result


def run_benchmark(
    *,
    dataset: list[dict[str, Any]],
    base_url: str,
    knowledge_base_id: str,
    top_k: int,
    max_chunks_per_document: int,
    timeout_seconds: float,
) -> dict[str, Any]:
    """Execute labelled queries and calculate aggregate ranking metrics."""
    query_results: list[dict[str, Any]] = []
    model_names: set[str] = set()
    dimensions: set[int] = set()

    for item in dataset:
        response = search_api(
            base_url=base_url,
            knowledge_base_id=knowledge_base_id,
            query=item["query"],
            top_k=top_k,
            max_chunks_per_document=max_chunks_per_document,
            timeout_seconds=timeout_seconds,
        )

        model_names.add(str(response.get("model_name", "unknown")))
        if isinstance(response.get("dimensions"), int):
            dimensions.add(response["dimensions"])

        retrieved_ids = [
            result["chunk_id"]
            for result in response["results"]
            if isinstance(result, dict) and isinstance(result.get("chunk_id"), str)
        ]

        metrics = calculate_query_metrics(
            retrieved_ids,
            item["relevant_chunk_ids"],
            k=top_k,
        )
        query_results.append(
            {
                "query_id": item["query_id"],
                "query": item["query"],
                "relevant_chunk_count": len(item["relevant_chunk_ids"]),
                "retrieved_chunk_ids": retrieved_ids,
                "metrics": metrics,
            }
        )

    if len(model_names) > 1 or len(dimensions) > 1:
        raise RuntimeError("The benchmark returned inconsistent embedding metadata.")

    aggregate = aggregate_query_metrics(query_results_metrics(query_results), k=top_k)

    return {
        "benchmark_version": 1,
        "generated_at": datetime.now(UTC).isoformat(),
        "knowledge_base_id": knowledge_base_id,
        "base_url": base_url.rstrip("/"),
        "configuration": {
            "top_k": top_k,
            "max_chunks_per_document": max_chunks_per_document,
            "query_count": len(dataset),
            "model_name": next(iter(model_names), "unknown"),
            "embedding_dimensions": next(iter(dimensions), None),
        },
        "aggregate_metrics": aggregate,
        "query_results": query_results,
    }


def query_results_metrics(
    query_results: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Extract metric dictionaries from detailed query results."""
    return [result["metrics"] for result in query_results]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate OpenRAG retrieval against labelled relevant chunk IDs."
    )
    parser.add_argument("--knowledge-base-id", required=True)
    parser.add_argument(
        "--dataset",
        type=Path,
        default=Path("evaluation/retrieval_dataset.jsonl"),
    )
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--max-chunks-per-document", type=int, default=2)
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not 1 <= args.top_k <= 50:
        parser.error("--top-k must be between 1 and 50.")
    if not 1 <= args.max_chunks_per_document <= 50:
        parser.error("--max-chunks-per-document must be between 1 and 50.")
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero.")

    try:
        dataset = load_dataset(args.dataset)
        report = run_benchmark(
            dataset=dataset,
            base_url=args.base_url,
            knowledge_base_id=args.knowledge_base_id,
            top_k=args.top_k,
            max_chunks_per_document=args.max_chunks_per_document,
            timeout_seconds=args.timeout,
        )
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"Benchmark failed: {exc}", file=sys.stderr)
        return 1

    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Report saved to {args.output}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
