"""Flow management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...services.flow_service import FlowService
from ...services.dependencies import get_flow_service
from ...models.flows import FlowCreateRequest, FlowDto, FlowStatusResponse


router = APIRouter()


@router.post("/", response_model=FlowDto, status_code=status.HTTP_201_CREATED)
async def create_flow(
    payload: FlowCreateRequest,
    flow_service: Annotated[FlowService, Depends(get_flow_service)],
) -> FlowDto:
    """Create a new flow orchestrating agents."""

    return await flow_service.create_flow(payload)


@router.get("/{flow_id}", response_model=FlowStatusResponse)
async def get_flow_status(
    flow_id: str,
    flow_service: Annotated[FlowService, Depends(get_flow_service)],
) -> FlowStatusResponse:
    """Retrieve flow status."""

    flow = await flow_service.get_flow(flow_id)
    if not flow:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Flow not found")
    return flow


@router.post("/{flow_id}/cancel", response_model=FlowStatusResponse)
async def cancel_flow(
    flow_id: str,
    flow_service: Annotated[FlowService, Depends(get_flow_service)],
) -> FlowStatusResponse:
    """Request flow cancellation."""

    return await flow_service.cancel_flow(flow_id)

