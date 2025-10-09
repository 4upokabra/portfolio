"""Worker simulating research execution."""

from __future__ import annotations

import asyncio

from ..orchestrator.flow import ResearchOrchestrator
from ..state.context_store import ContextStore
from ..models.research import ResearchStep, ResearchStatus
from ..services.dependencies import get_research_service


context_store = ContextStore()
orchestrator = ResearchOrchestrator(context_store)
research_service = get_research_service()


async def execute_research(research_id: str, steps: list[ResearchStep]) -> None:
    await research_service.get_status(research_id)
    await orchestrator.execute(research_id, steps)
    status = await research_service.get_status(research_id)
    if status:
        status.status = ResearchStatus.completed
        status.progress = 1.0
    await asyncio.sleep(0)

