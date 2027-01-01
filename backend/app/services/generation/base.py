"""Provider-independent text generation contract."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class GenerationProvider(Protocol):
    """Contract implemented by hosted or self-managed LLM providers."""

    @property
    def model_name(self) -> str: ...

    def generate(self, *, system_prompt: str, user_prompt: str) -> str: ...
