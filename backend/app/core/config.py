from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "OpenRAG"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./openrag.db"
    embedding_model_name: str = "BAAI/bge-small-en-v1.5"
    embedding_batch_size: int = 32
    hf_token: SecretStr | None = None
    generation_model_name: str = "openai/gpt-oss-20b:fastest"
    generation_provider: str = "auto"
    generation_timeout_seconds: float = 90.0
    generation_max_tokens: int = 700
    generation_temperature: float = 0.1
    generation_context_max_characters: int = 18000

    model_config = SettingsConfigDict(
        env_prefix="OPENRAG_",
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached application settings instance."""
    return Settings()
