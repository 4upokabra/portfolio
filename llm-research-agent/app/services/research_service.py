"""Research orchestration service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, Optional

from ..core.logging import get_logger
from ..models.research import (
    ResearchCreateRequest,
    ResearchDto,
    ResearchStatus,
    ResearchStatusResponse,
)
from ..monitoring.metrics import research_submitted, research_running


log = get_logger(__name__)


class ResearchService:
    def __init__(self) -> None:
        self._status: Dict[str, ResearchStatusResponse] = {}

    async def submit_research(self, payload: ResearchCreateRequest) -> ResearchDto:
        research_id = str(uuid.uuid4())
        status = ResearchStatusResponse(
            id=research_id,
            status=ResearchStatus.pending,
            progress=0.0,
        )
        self._status[research_id] = status
        research_submitted.inc()
        research_running.inc()
        log.info("Research %s submitted (%s steps)", research_id, len(payload.steps))
        return ResearchDto(id=research_id, status=status.status, **payload.model_dump())

    async def get_status(self, research_id: str) -> Optional[ResearchStatusResponse]:
        return self._status.get(research_id)

