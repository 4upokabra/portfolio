"""Agent registry endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...services.agent_service import AgentService
from ...services.dependencies import get_agent_service
from ...models.agents import AgentCreateRequest, AgentDto


router = APIRouter()


@router.post("/", response_model=AgentDto, status_code=status.HTTP_201_CREATED)
async def register_agent(
    payload: AgentCreateRequest,
    agent_service: Annotated[AgentService, Depends(get_agent_service)],
) -> AgentDto:
    """Register new agent persona."""

    return await agent_service.register_agent(payload)


@router.get("/{agent_id}", response_model=AgentDto)
async def get_agent(
    agent_id: str,
    agent_service: Annotated[AgentService, Depends(get_agent_service)],
) -> AgentDto:
    """Retrieve agent description."""

    agent = await agent_service.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")
    return agent


@router.get("/", response_model=list[AgentDto])
async def list_agents(agent_service: Annotated[AgentService, Depends(get_agent_service)]) -> list[AgentDto]:
    """List all registered agents."""

    return await agent_service.list_agents()

