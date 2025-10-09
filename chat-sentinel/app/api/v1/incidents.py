"""Incident management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.incidents import (
    IncidentCreateRequest,
    IncidentDto,
    IncidentListResponse,
)
from ...services.dependencies import get_incident_service
from ...services.incident_service import IncidentService


router = APIRouter()


@router.post("/", response_model=IncidentDto, status_code=status.HTTP_201_CREATED)
async def create_incident(
    payload: IncidentCreateRequest,
    service: Annotated[IncidentService, Depends(get_incident_service)],
) -> IncidentDto:
    return await service.create_incident(payload)


@router.get("/{incident_id}", response_model=IncidentDto)
async def get_incident(
    incident_id: str,
    service: Annotated[IncidentService, Depends(get_incident_service)],
) -> IncidentDto:
    incident = await service.get_incident(incident_id)
    if not incident:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return incident


@router.get("/", response_model=IncidentListResponse)
async def list_incidents(
    service: Annotated[IncidentService, Depends(get_incident_service)],
) -> IncidentListResponse:
    incidents = await service.list_incidents()
    return IncidentListResponse(items=incidents)

