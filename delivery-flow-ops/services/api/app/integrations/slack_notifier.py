"""Slack notification stub."""

from __future__ import annotations

from ..core.logging import get_logger


log = get_logger(__name__)


async def notify_release(release_id: str, status: str) -> None:
    log.info("[Slack] Release %s status: %s", release_id, status)

