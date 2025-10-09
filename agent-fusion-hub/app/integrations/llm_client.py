"""LLM provider client abstractions (stub implementation)."""

from __future__ import annotations

from typing import Protocol, Any


class LlmClient(Protocol):
    """Common interface for querying LLM providers."""

    async def generate(self, prompt: str, **kwargs: Any) -> str:
        """Generate completion."""


class DummyLlmClient:
    """Fallback client returning canned responses (for tests)."""

    async def generate(self, prompt: str, **kwargs: Any) -> str:
        return f"[dummy-response] {prompt}"  # pragma: no cover

