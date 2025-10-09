"""Context store for research flow."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass(slots=True)
class ContextFragment:
    research_id: str
    step: int
    content: str


class ContextStore:
    def __init__(self) -> None:
        self._fragments: Dict[str, List[ContextFragment]] = {}

    async def append(self, fragment: ContextFragment) -> None:
        self._fragments.setdefault(fragment.research_id, []).append(fragment)

    async def get(self, research_id: str) -> List[ContextFragment]:
        return list(self._fragments.get(research_id, []))

