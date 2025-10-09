"""Release management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.releases import ReleaseCreateRequest, ReleaseDto, ReleaseStatusUpdate
from ...services.release_service import ReleaseService
from ...services.dependencies import get_release_service


router = APIRouter()


@router.post("/", response_model=ReleaseDto, status_code=status.HTTP_201_CREATED)
async def create_release(
    payload: ReleaseCreateRequest,
    service: Annotated[ReleaseService, Depends(get_release_service)],
) -> ReleaseDto:
    return await service.create_release(payload)


@router.get("/{release_id}", response_model=ReleaseDto)
async def get_release(
    release_id: str,
    service: Annotated[ReleaseService, Depends(get_release_service)],
) -> ReleaseDto:
    release = await service.get_release(release_id)
    if not release:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Release not found")
    return release


@router.post("/{release_id}/status", response_model=ReleaseDto)
async def update_release_status(
    release_id: str,
    payload: ReleaseStatusUpdate,
    service: Annotated[ReleaseService, Depends(get_release_service)],
) -> ReleaseDto:
    return await service.update_status(release_id, payload)

