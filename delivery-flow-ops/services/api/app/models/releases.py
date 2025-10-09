"""Release models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class ReleaseStatus(str, Enum):
    draft = "draft"
    in_progress = "in_progress"
    completed = "completed"
    failed = "failed"


class ReleaseCreateRequest(BaseModel):
    pipeline_id: str
    version: str
    description: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ReleaseDto(ReleaseCreateRequest):
    id: str
    status: ReleaseStatus = ReleaseStatus.draft


class ReleaseStatusUpdate(BaseModel):
    status: ReleaseStatus
    notes: str | None = None

