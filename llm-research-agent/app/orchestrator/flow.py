"""LLM research flow orchestrator (simplified)."""

from __future__ import annotations

from typing import Iterable

from ..models.research import ResearchStep
from ..state.context_store import ContextStore, ContextFragment
from ..core.logging import get_logger


log = get_logger(__name__)


class ResearchOrchestrator:
    def __init__(self, context_store: ContextStore) -> None:
        self.context_store = context_store

    async def execute(self, research_id: str, steps: Iterable[ResearchStep]) -> None:
        for index, step in enumerate(steps, start=1):
            log.debug("Executing step %s via %s", index, step.provider)
            content = f"[{step.provider}] {step.objective}"
            await self.context_store.append(
                ContextFragment(research_id=research_id, step=index, content=content)
            )

