"""Worker handling flow execution steps."""

from __future__ import annotations

import asyncio
from typing import Any

from ..core.logging import get_logger
from ..services.dependencies import get_flow_service
from ..state.context_store import ContextStore, ContextRecord
from ..integrations.llm_client import DummyLlmClient


log = get_logger(__name__)
flow_service = get_flow_service()
context_store = ContextStore()
llm_client = DummyLlmClient()


async def execute_flow(flow_id: str, steps: list[dict[str, Any]]) -> None:
    """Simulated async execution of flow steps."""

    log.info("Executing flow %s", flow_id)
    for index, step in enumerate(steps, start=1):
        objective: str = step.get("objective", "")
        prompt = f"Agent objective: {objective}"
        response = await llm_client.generate(prompt)
        await context_store.append(
            ContextRecord(flow_id=flow_id, step=index, content=response)
        )
        await asyncio.sleep(0.1)
        status = await flow_service.get_flow(flow_id)
        if status is None:
            log.warning("Flow %s missing from registry", flow_id)
            return
        status.progress = index / len(steps)
        status.current_step = index
        log.info("Flow %s progressed to %.2f", flow_id, status.progress)

