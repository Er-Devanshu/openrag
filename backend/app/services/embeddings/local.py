"""Local open-source embedding provider backed by Sentence Transformers."""

from collections.abc import Sequence
from functools import lru_cache
from typing import Any

from app.core.config import get_settings


class LocalSentenceTransformer:
    """Generate normalized embeddings with a locally executed model."""

    def __init__(self, model_name: str) -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:
            raise RuntimeError(
                "Local embeddings require the 'embeddings' optional dependency. "
                "Install with: pip install -e '.[dev,embeddings]'"
            ) from exc

        device = "mps" if self._mps_available() else "cpu"
        self._model: Any = SentenceTransformer(model_name, device=device)
        self._model_name = model_name
        self._dimensions = self._resolve_embedding_dimension(self._model)

    @staticmethod
    def _resolve_embedding_dimension(model: Any) -> int:
        """Resolve dimensions across Sentence Transformers API versions."""
        dimension_getter = getattr(model, "get_embedding_dimension", None)

        if not callable(dimension_getter):
            dimension_getter = getattr(
                model,
                "get_sentence_embedding_dimension",
                None,
            )

        if not callable(dimension_getter):
            raise RuntimeError(
                "The loaded Sentence Transformer model does not expose "
                "an embedding dimension method."
            )

        dimensions = dimension_getter()

        if dimensions is None or int(dimensions) <= 0:
            raise RuntimeError(
                "The loaded Sentence Transformer model returned an invalid embedding dimension."
            )

        return int(dimensions)

    @staticmethod
    def _mps_available() -> bool:
        """Check whether Apple Metal Performance Shaders are available."""
        try:
            import torch
        except ImportError:
            return False

        return bool(torch.backends.mps.is_available())

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dimensions(self) -> int:
        return self._dimensions

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        """Generate normalized embeddings for a sequence of texts."""
        if not texts:
            return []

        vectors = self._model.encode(
            list(texts),
            batch_size=get_settings().embedding_batch_size,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        )

        return [[float(value) for value in vector] for vector in vectors]


@lru_cache(maxsize=2)
def get_local_embedding_provider(model_name: str) -> LocalSentenceTransformer:
    """Cache model instances so API calls do not reload model weights."""
    return LocalSentenceTransformer(model_name)
