"""Pipeline models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class PipelineType(str, Enum):
    deployment = "deployment"
    integration = "integration"
    regression = "regression"


class PipelineCreateRequest(BaseModel):
    name: str
    pipeline_type: PipelineType
    stages: list[str]
    metadata: dict[str, Any] = Field(default_factory=dict)


class PipelineDto(PipelineCreateRequest):
    id: str

