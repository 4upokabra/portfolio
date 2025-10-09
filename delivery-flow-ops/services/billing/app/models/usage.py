"""Billing usage models."""

from pydantic import BaseModel


class UsageRecord(BaseModel):
    team: str
    release_id: str
    cost: float

