"""Metric service (in-memory stub)."""

from __future__ import annotations

from typing import Dict, List

from ..models.metrics import MetricDto


class MetricService:
    def __init__(self) -> None:
        self._metrics: Dict[str, MetricDto] = {}

    async def upsert(self, metric: MetricDto) -> None:
        self._metrics[metric.name] = metric

    async def list_metrics(self) -> List[MetricDto]:
        return list(self._metrics.values())

