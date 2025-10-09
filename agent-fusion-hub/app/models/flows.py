"""Flow orchestration models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class FlowStatus(str, Enum):
    """Current status of a flow."""

    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"
    cancelled = "cancelled"


class FlowStep(BaseModel):
    """Single step in a flow."""

    agent_id: str
    objective: str
    inputs: dict[str, Any] = Field(default_factory=dict)


class FlowCreateRequest(BaseModel):
    """Payload for creating flow."""

    title: str
    description: str | None = None
    steps: list[FlowStep]
    metadata: dict[str, Any] = Field(default_factory=dict)


class FlowDto(BaseModel):
    """Representation of flow."""

    id: str
    title: str
    status: FlowStatus
    steps: list[FlowStep]
    metadata: dict[str, Any]


class FlowStatusResponse(BaseModel):
    """Detailed status information."""

    id: str
    status: FlowStatus
    progress: float = Field(ge=0.0, le=1.0)
    current_step: int | None = None
    result: dict[str, Any] | None = None
    error: str | None = None

