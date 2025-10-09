"""Dependency providers."""

from functools import lru_cache

from .incident_service import IncidentService
from .channel_service import ChannelService


@lru_cache(maxsize=1)
def get_incident_service() -> IncidentService:
    return IncidentService()


@lru_cache(maxsize=1)
def get_channel_service() -> ChannelService:
    return ChannelService()

