"""Quota models."""

from pydantic import BaseModel, Field


class QuotaCreateRequest(BaseModel):
    team: str
    limit: int = Field(gt=0)
    window_hours: int = Field(gt=0)


class QuotaDto(QuotaCreateRequest):
    id: str
    used: int = 0


class QuotaUsageUpdate(BaseModel):
    delta: int

