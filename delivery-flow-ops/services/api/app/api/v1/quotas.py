"""Quota management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.quotas import QuotaCreateRequest, QuotaDto, QuotaUsageUpdate
from ...services.quota_service import QuotaService
from ...services.dependencies import get_quota_service


router = APIRouter()


@router.post("/", response_model=QuotaDto, status_code=status.HTTP_201_CREATED)
async def create_quota(
    payload: QuotaCreateRequest,
    service: Annotated[QuotaService, Depends(get_quota_service)],
) -> QuotaDto:
    return await service.create_quota(payload)


@router.get("/{quota_id}", response_model=QuotaDto)
async def get_quota(
    quota_id: str,
    service: Annotated[QuotaService, Depends(get_quota_service)],
) -> QuotaDto:
    quota = await service.get_quota(quota_id)
    if not quota:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Quota not found")
    return quota


@router.post("/{quota_id}/usage", response_model=QuotaDto)
async def update_quota_usage(
    quota_id: str,
    payload: QuotaUsageUpdate,
    service: Annotated[QuotaService, Depends(get_quota_service)],
) -> QuotaDto:
    return await service.update_usage(quota_id, payload)

