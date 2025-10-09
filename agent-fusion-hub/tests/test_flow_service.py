"""Tests for FlowService."""

import pytest

from app.services.flow_service import FlowService
from app.models.flows import FlowCreateRequest, FlowStep


@pytest.mark.asyncio
async def test_create_flow() -> None:
    service = FlowService()
    payload = FlowCreateRequest(
        title="Demo flow",
        steps=[FlowStep(agent_id="agent-1", objective="Research")],
    )

    flow = await service.create_flow(payload)

    assert flow.id
    status = await service.get_flow(flow.id)
    assert status is not None
    assert status.status.value == "pending"

