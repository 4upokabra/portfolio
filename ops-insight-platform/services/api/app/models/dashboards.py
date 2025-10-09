"""Dashboard models."""

from typing import Any

from pydantic import BaseModel, Field


class DashboardCreateRequest(BaseModel):
    name: str
    description: str | None = None
    widgets: list[dict[str, Any]] = Field(default_factory=list)


class DashboardDto(DashboardCreateRequest):
    id: str

