"""Analytics aggregation service."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass
class MetricSnapshot:
    key: str
    value: float


class Aggregator:
    def __init__(self) -> None:
        self._metrics: Dict[str, float] = {}

    def ingest(self, snapshot: MetricSnapshot) -> None:
        self._metrics[snapshot.key] = snapshot.value

    def summarize(self) -> Dict[str, float]:
        return dict(self._metrics)

