"""Channel domain models."""

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class ChannelType(str, Enum):
    telegram = "telegram"
    slack = "slack"


class ChannelCreateRequest(BaseModel):
    external_id: str
    title: str
    channel_type: ChannelType
    filters: dict[str, Any] = Field(default_factory=dict)
    notify_users: list[str] = Field(default_factory=list)


class ChannelDto(ChannelCreateRequest):
    id: str

