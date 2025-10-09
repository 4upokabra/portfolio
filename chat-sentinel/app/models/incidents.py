"""Incident domain models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class SeverityLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class IncidentCreateRequest(BaseModel):
    channel_id: str
    message_id: str
    title: str
    description: str | None = None
    severity: SeverityLevel = SeverityLevel.medium
    tags: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class IncidentDto(IncidentCreateRequest):
    id: str
    status: str = "open"


class IncidentListResponse(BaseModel):
    items: list[IncidentDto]

