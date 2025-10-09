"""Incident service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..core.logging import get_logger
from ..models.incidents import IncidentCreateRequest, IncidentDto, IncidentStatus
from ..monitoring.metrics import incidents_ingested


log = get_logger(__name__)


class IncidentService:
    def __init__(self) -> None:
        self._incidents: Dict[str, IncidentDto] = {}

    async def create_incident(self, payload: IncidentCreateRequest) -> IncidentDto:
        incident_id = str(uuid.uuid4())
        incident = IncidentDto(id=incident_id, **payload.model_dump())
        self._incidents[incident_id] = incident
        incidents_ingested.inc()
        log.info("Incident %s created from %s", incident_id, payload.source)
        return incident

    async def get_incident(self, incident_id: str) -> Optional[IncidentDto]:
        return self._incidents.get(incident_id)

    async def list_incidents(self) -> List[IncidentDto]:
        return list(self._incidents.values())

    async def update_status(self, incident_id: str, status: IncidentStatus) -> IncidentDto:
        incident = self._incidents.get(incident_id)
        if not incident:
            raise ValueError("Incident not found")
        incident.status = status
        return incident

