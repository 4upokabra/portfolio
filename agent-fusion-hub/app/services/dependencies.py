"""Dependency providers for services."""

from functools import lru_cache

from .agent_service import AgentService
from .flow_service import FlowService


@lru_cache(maxsize=1)
def get_agent_service() -> AgentService:
    return AgentService()


@lru_cache(maxsize=1)
def get_flow_service() -> FlowService:
    return FlowService()

