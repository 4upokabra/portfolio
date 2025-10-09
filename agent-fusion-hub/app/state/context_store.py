"""Context storage abstraction (simplified in-memory store)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(slots=True)
class ContextRecord:
    flow_id: str
    step: int
    content: str


class ContextStore:
    """Provides R/W operations for conversation context."""

    def __init__(self) -> None:
        self._records: Dict[str, List[ContextRecord]] = {}

    async def append(self, record: ContextRecord) -> None:
        self._records.setdefault(record.flow_id, []).append(record)

    async def get_flow_context(self, flow_id: str) -> List[ContextRecord]:
        return list(self._records.get(flow_id, []))

