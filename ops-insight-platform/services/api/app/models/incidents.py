"""Incident models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class IncidentSeverity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class IncidentCreateRequest(BaseModel):
    title: str
    description: str | None = None
    severity: IncidentSeverity = IncidentSeverity.medium
    tags: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)


class IncidentDto(IncidentCreateRequest):
    id: str

