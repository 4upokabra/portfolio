"""Channel service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..core.logging import get_logger
from ..models.channels import ChannelCreateRequest, ChannelDto
from ..monitoring.metrics import channels_registered


log = get_logger(__name__)


class ChannelService:
    """Manage chat channels and configurations."""

    def __init__(self) -> None:
        self._channels: Dict[str, ChannelDto] = {}

    async def register_channel(self, payload: ChannelCreateRequest) -> ChannelDto:
        channel_id = str(uuid.uuid4())
        channel = ChannelDto(id=channel_id, **payload.model_dump())
        self._channels[channel_id] = channel
        channels_registered.inc()
        log.info("Channel %s registered (%s)", channel_id, payload.channel_type)
        return channel

    async def get_channel(self, channel_id: str) -> Optional[ChannelDto]:
        return self._channels.get(channel_id)

    async def list_channels(self) -> List[ChannelDto]:
        return list(self._channels.values())

