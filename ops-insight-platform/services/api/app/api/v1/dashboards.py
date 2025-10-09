"""Dashboard configuration endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.dashboards import DashboardCreateRequest, DashboardDto
from ...services.dashboard_service import DashboardService
from ...services.dependencies import get_dashboard_service


router = APIRouter()


@router.post("/", response_model=DashboardDto, status_code=status.HTTP_201_CREATED)
async def create_dashboard(
    payload: DashboardCreateRequest,
    service: Annotated[DashboardService, Depends(get_dashboard_service)],
) -> DashboardDto:
    return await service.create_dashboard(payload)


@router.get("/{dashboard_id}", response_model=DashboardDto)
async def get_dashboard(
    dashboard_id: str,
    service: Annotated[DashboardService, Depends(get_dashboard_service)],
) -> DashboardDto:
    dashboard = await service.get_dashboard(dashboard_id)
    if not dashboard:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dashboard not found")
    return dashboard


@router.get("/", response_model=list[DashboardDto])
async def list_dashboards(
    service: Annotated[DashboardService, Depends(get_dashboard_service)],
) -> list[DashboardDto]:
    return await service.list_dashboards()

