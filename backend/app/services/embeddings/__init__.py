"""Embedding provider implementations and contracts."""

from app.services.embeddings.base import EmbeddingProvider
from app.services.embeddings.local import get_local_embedding_provider

__all__ = ["EmbeddingProvider", "get_local_embedding_provider"]
