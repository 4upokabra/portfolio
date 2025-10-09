"""Async worker simulating release execution."""

from __future__ import annotations

import asyncio
from typing import Any

from ..core.logging import get_logger
from ..services.dependencies import get_release_service
from ..models.releases import ReleaseStatus, ReleaseStatusUpdate


log = get_logger(__name__)
release_service = get_release_service()


async def execute_release(release_id: str, stages: list[str]) -> None:
    """Simulate release execution through stages."""

    log.info("Executing release %s", release_id)
    for stage in stages:
        await asyncio.sleep(0.1)
        log.debug("Release %s stage %s completed", release_id, stage)
    await release_service.update_status(
        release_id,
        ReleaseStatusUpdate(status=ReleaseStatus.completed, notes="Auto execution completed"),
    )

