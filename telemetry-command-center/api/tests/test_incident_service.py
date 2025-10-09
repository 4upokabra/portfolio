import pytest
from app.models.incidents import IncidentCreateRequest
from app.services.incident_service import IncidentService


@pytest.mark.asyncio
async def test_create_incident() -> None:
    service = IncidentService()
    payload = IncidentCreateRequest(source="prometheus", title="High CPU")

    incident = await service.create_incident(payload)

    assert incident.id
    stored = await service.get_incident(incident.id)
    assert stored is not None
