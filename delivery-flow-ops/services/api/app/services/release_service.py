"""Release service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, Optional

from ..core.logging import get_logger
from ..models.releases import ReleaseCreateRequest, ReleaseDto, ReleaseStatus, ReleaseStatusUpdate
from ..monitoring.metrics import releases_total
from ..integrations.slack_notifier import notify_release


log = get_logger(__name__)


class ReleaseService:
    def __init__(self) -> None:
        self._releases: Dict[str, ReleaseDto] = {}

    async def create_release(self, payload: ReleaseCreateRequest) -> ReleaseDto:
        release_id = str(uuid.uuid4())
        release = ReleaseDto(id=release_id, **payload.model_dump())
        self._releases[release_id] = release
        releases_total.inc()
        await notify_release(release_id, release.status.value)
        log.info("Release %s created for pipeline %s", release_id, payload.pipeline_id)
        return release

    async def get_release(self, release_id: str) -> Optional[ReleaseDto]:
        return self._releases.get(release_id)

    async def update_status(self, release_id: str, payload: ReleaseStatusUpdate) -> ReleaseDto:
        release = self._releases.get(release_id)
        if not release:
            raise ValueError("Release not found")
        release.status = payload.status
        if payload.notes:
            release.metadata["notes"] = payload.notes
        await notify_release(release_id, release.status.value)
        log.info("Release %s status updated to %s", release_id, payload.status.value)
        return release

