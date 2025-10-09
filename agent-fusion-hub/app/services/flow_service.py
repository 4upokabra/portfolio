"""Service orchestrating flows."""

from __future__ import annotations

import uuid
from typing import Dict, Optional

from ..models.flows import FlowCreateRequest, FlowDto, FlowStatus, FlowStatusResponse
from ..core.logging import get_logger
from ..monitoring.metrics import flows_created


log = get_logger(__name__)


class FlowService:
    """Orchestrate flows and manage their lifecycle."""

    def __init__(self) -> None:
        self._flows: Dict[str, FlowStatusResponse] = {}
        self._definitions: Dict[str, FlowDto] = {}

    async def create_flow(self, payload: FlowCreateRequest) -> FlowDto:
        flow_id = str(uuid.uuid4())
        status = FlowStatusResponse(
            id=flow_id,
            status=FlowStatus.pending,
            progress=0.0,
            current_step=0,
            result=None,
        )
        self._flows[flow_id] = status
        dto = FlowDto(
            id=flow_id,
            title=payload.title,
            status=status.status,
            steps=payload.steps,
            metadata=payload.metadata,
        )
        self._definitions[flow_id] = dto
        flows_created.inc()
        log.info("Created flow %s with %s steps", flow_id, len(payload.steps))
        return dto

    async def get_flow(self, flow_id: str) -> Optional[FlowStatusResponse]:
        return self._flows.get(flow_id)

    async def cancel_flow(self, flow_id: str) -> FlowStatusResponse:
        flow = self._flows.get(flow_id)
        if not flow:
            raise ValueError("Flow not found")
        flow.status = FlowStatus.cancelled
        log.info("Cancelled flow %s", flow_id)
        return flow

    async def list_flows(self) -> Dict[str, FlowStatusResponse]:
        return dict(self._flows)

    async def get_definition(self, flow_id: str) -> Optional[FlowDto]:
        return self._definitions.get(flow_id)

