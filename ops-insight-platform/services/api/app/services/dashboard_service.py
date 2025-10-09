"""Dashboard service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..core.logging import get_logger
from ..models.dashboards import DashboardCreateRequest, DashboardDto
from ..monitoring.metrics import dashboards_total


log = get_logger(__name__)


class DashboardService:
    def __init__(self) -> None:
        self._dashboards: Dict[str, DashboardDto] = {}

    async def create_dashboard(self, payload: DashboardCreateRequest) -> DashboardDto:
        dashboard_id = str(uuid.uuid4())
        dashboard = DashboardDto(id=dashboard_id, **payload.model_dump())
        self._dashboards[dashboard_id] = dashboard
        dashboards_total.inc()
        log.info("Dashboard %s created", dashboard_id)
        return dashboard

    async def get_dashboard(self, dashboard_id: str) -> Optional[DashboardDto]:
        return self._dashboards.get(dashboard_id)

    async def list_dashboards(self) -> List[DashboardDto]:
        return list(self._dashboards.values())

