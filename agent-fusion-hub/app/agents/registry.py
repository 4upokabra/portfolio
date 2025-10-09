"""Agent registry logic (placeholder)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable


@dataclass(slots=True)
class AgentDescriptor:
    id: str
    name: str
    role: str


class AgentRegistry:
    """In-memory registry of active agents."""

    def __init__(self) -> None:
        self._agents: Dict[str, AgentDescriptor] = {}

    def upsert(self, descriptor: AgentDescriptor) -> None:
        self._agents[descriptor.id] = descriptor

    def get(self, agent_id: str) -> AgentDescriptor | None:
        return self._agents.get(agent_id)

    def all(self) -> Iterable[AgentDescriptor]:
        return self._agents.values()

