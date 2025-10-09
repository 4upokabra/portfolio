"""Quota service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, Optional

from ..core.logging import get_logger
from ..models.quotas import QuotaCreateRequest, QuotaDto, QuotaUsageUpdate
from ..monitoring.metrics import quota_usage_gauge


log = get_logger(__name__)


class QuotaService:
    def __init__(self) -> None:
        self._quotas: Dict[str, QuotaDto] = {}

    async def create_quota(self, payload: QuotaCreateRequest) -> QuotaDto:
        quota_id = str(uuid.uuid4())
        quota = QuotaDto(id=quota_id, **payload.model_dump())
        self._quotas[quota_id] = quota
        log.info("Quota %s created for team %s", quota_id, payload.team)
        return quota

    async def get_quota(self, quota_id: str) -> Optional[QuotaDto]:
        return self._quotas.get(quota_id)

    async def update_usage(self, quota_id: str, payload: QuotaUsageUpdate) -> QuotaDto:
        quota = self._quotas.get(quota_id)
        if not quota:
            raise ValueError("Quota not found")
        quota.used = max(quota.used + payload.delta, 0)
        quota_usage_gauge.labels(quota_id=quota_id).set(quota.used)
        log.info("Quota %s usage updated by %s", quota_id, payload.delta)
        return quota

