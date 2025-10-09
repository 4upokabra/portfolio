"""Incident models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class IncidentStatus(str, Enum):
    open = "open"
    acknowledged = "acknowledged"
    resolved = "resolved"


class IncidentCreateRequest(BaseModel):
    source: str
    title: str
    description: str | None = None
    severity: str = "medium"
    metadata: dict[str, Any] = Field(default_factory=dict)


class IncidentDto(IncidentCreateRequest):
    id: str
    status: IncidentStatus = IncidentStatus.open

