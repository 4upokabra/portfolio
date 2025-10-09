"""Service for managing agent personas."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..models.agents import AgentCreateRequest, AgentDto
from ..core.logging import get_logger


log = get_logger(__name__)


class AgentService:
    """Manage agent registry in-memory (placeholder for persistent store)."""

    def __init__(self) -> None:
        self._agents: Dict[str, AgentDto] = {}

    async def register_agent(self, payload: AgentCreateRequest) -> AgentDto:
        agent_id = str(uuid.uuid4())
        agent = AgentDto(id=agent_id, **payload.model_dump())
        self._agents[agent_id] = agent
        log.info("Registered agent %s (%s)", agent_id, agent.role)
        return agent

    async def get_agent(self, agent_id: str) -> Optional[AgentDto]:
        return self._agents.get(agent_id)

    async def list_agents(self) -> List[AgentDto]:
        return list(self._agents.values())

