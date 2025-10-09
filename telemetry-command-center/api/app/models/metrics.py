"""Metric models."""

from typing import Any

from pydantic import BaseModel, Field


class MetricDto(BaseModel):
    name: str
    value: float
    labels: dict[str, Any] = Field(default_factory=dict)

