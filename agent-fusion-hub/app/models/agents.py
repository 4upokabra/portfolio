"""Agent-related data models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class AgentRole(str, Enum):
    """Predefined agent roles."""

    researcher = "researcher"
    writer = "writer"
    reviewer = "reviewer"
    planner = "planner"


class AgentCreateRequest(BaseModel):
    """Payload for registering an agent."""

    name: str = Field(..., examples=["deepseek-researcher"])
    display_name: str
    description: str
    role: AgentRole
    capabilities: list[str] = Field(default_factory=list)
    config: dict[str, Any] = Field(default_factory=dict)


class AgentDto(AgentCreateRequest):
    """Agent representation returned via API."""

    id: str

