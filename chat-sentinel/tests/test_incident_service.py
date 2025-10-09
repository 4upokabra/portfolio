"""Tests for IncidentService."""

import pytest

from app.services.incident_service import IncidentService
from app.models.incidents import IncidentCreateRequest


@pytest.mark.asyncio
async def test_create_incident() -> None:
    service = IncidentService()

    payload = IncidentCreateRequest(
        channel_id="channel-1",
        message_id="msg-1",
        title="Keyword detected",
    )

    incident = await service.create_incident(payload)

    assert incident.id
    stored = await service.get_incident(incident.id)
    assert stored is not None

