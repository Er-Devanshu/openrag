"""Hosted chat generation through Hugging Face Inference Providers."""

from functools import lru_cache

from app.core.config import get_settings


class HuggingFaceGenerationProvider:
    """Generate chat completions using an open-weight Hugging Face Hub model."""

    def __init__(
        self,
        *,
        token: str,
        model_name: str,
        provider: str = "auto",
        timeout: float = 90.0,
        max_tokens: int = 700,
        temperature: float = 0.1,
    ) -> None:
        if not token:
            raise RuntimeError(
                "Hugging Face inference is not configured. Set OPENRAG_HF_TOKEN "
                "to a fine-grained token with Inference Providers permission."
            )

        try:
            from huggingface_hub import InferenceClient
        except ImportError as exc:
            raise RuntimeError(
                "Hugging Face generation requires huggingface_hub. "
                "Install backend dependencies with: python -m pip install -e '.[dev]'"
            ) from exc

        self._model_name = model_name
        self._max_tokens = max_tokens
        self._temperature = temperature
        self._client = InferenceClient(
            provider=provider,
            api_key=token,
            timeout=timeout,
        )

    @property
    def model_name(self) -> str:
        return self._model_name

    def generate(self, *, system_prompt: str, user_prompt: str) -> str:
        """Generate a response from system and user messages."""
        try:
            completion = self._client.chat.completions.create(
                model=self._model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=self._max_tokens,
                temperature=self._temperature,
            )
        except Exception as exc:
            raise RuntimeError(f"Hugging Face inference request failed: {exc}") from exc

        if not completion.choices:
            raise RuntimeError("Hugging Face inference returned no completion choices.")

        content = completion.choices[0].message.content
        if not isinstance(content, str) or not content.strip():
            raise RuntimeError("Hugging Face inference returned an empty answer.")

        return content.strip()


@lru_cache(maxsize=2)
def get_huggingface_generation_provider(
    token: str,
    model_name: str,
    provider: str,
    timeout: float,
    max_tokens: int,
    temperature: float,
) -> HuggingFaceGenerationProvider:
    """Cache provider clients without exposing tokens in application responses."""
    return HuggingFaceGenerationProvider(
        token=token,
        model_name=model_name,
        provider=provider,
        timeout=timeout,
        max_tokens=max_tokens,
        temperature=temperature,
    )


def get_configured_generation_provider() -> HuggingFaceGenerationProvider:
    """Build the configured Hugging Face generation provider."""
    settings = get_settings()
    token = settings.hf_token.get_secret_value() if settings.hf_token else ""
    return get_huggingface_generation_provider(
        token,
        settings.generation_model_name,
        settings.generation_provider,
        settings.generation_timeout_seconds,
        settings.generation_max_tokens,
        settings.generation_temperature,
    )
