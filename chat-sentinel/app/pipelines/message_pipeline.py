"""Message processing pipeline (stub)."""

from __future__ import annotations

from typing import Any

from ..core.logging import get_logger


log = get_logger(__name__)


async def process_message(message: dict[str, Any]) -> dict[str, Any]:
    """Normalize message and return structured event."""

    log.debug("Processing message: %s", message.get("id"))
    return {
        "id": message.get("id"),
        "content": message.get("text"),
        "channel_id": message.get("channel_id"),
        "metadata": message,
    }

