"""Research domain models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class ResearchStatus(str, Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"


class ResearchStep(BaseModel):
    provider: str
    objective: str
    parameters: dict[str, Any] = Field(default_factory=dict)


class ResearchCreateRequest(BaseModel):
    topic: str
    goals: list[str]
    steps: list[ResearchStep]
    metadata: dict[str, Any] = Field(default_factory=dict)


class ResearchDto(ResearchCreateRequest):
    id: str
    status: ResearchStatus


class ResearchStatusResponse(BaseModel):
    id: str
    status: ResearchStatus
    progress: float = Field(ge=0.0, le=1.0)
    summary: str | None = None
    result_url: str | None = None

