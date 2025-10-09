"""Research orchestration endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.research import (
    ResearchCreateRequest,
    ResearchDto,
    ResearchStatusResponse,
)
from ...services.dependencies import get_research_service
from ...services.research_service import ResearchService


router = APIRouter()


@router.post("/", response_model=ResearchDto, status_code=status.HTTP_202_ACCEPTED)
async def create_research(
    payload: ResearchCreateRequest,
    service: Annotated[ResearchService, Depends(get_research_service)],
) -> ResearchDto:
    return await service.submit_research(payload)


@router.get("/{research_id}", response_model=ResearchStatusResponse)
async def get_research(
    research_id: str,
    service: Annotated[ResearchService, Depends(get_research_service)],
) -> ResearchStatusResponse:
    result = await service.get_status(research_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Research not found")
    return result

