"""LLM provider stubs."""

from __future__ import annotations

from typing import Protocol


class LlmProvider(Protocol):
    async def generate(self, prompt: str) -> str:
        ...


class DummyProvider:
    async def generate(self, prompt: str) -> str:
        return f"[dummy] {prompt}"  # pragma: no cover

