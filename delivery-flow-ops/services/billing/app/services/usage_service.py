"""Usage aggregation service."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from ..models.usage import UsageRecord


@dataclass
class UsageSummary:
    team: str
    total_cost: float


class UsageService:
    def __init__(self) -> None:
        self._records: Dict[str, float] = {}

    def add_record(self, record: UsageRecord) -> None:
        self._records.setdefault(record.team, 0.0)
        self._records[record.team] += record.cost

    def summarize(self, team: str) -> UsageSummary:
        return UsageSummary(team=team, total_cost=self._records.get(team, 0.0))

