"""Channel management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.channels import ChannelCreateRequest, ChannelDto
from ...services.channel_service import ChannelService
from ...services.dependencies import get_channel_service


router = APIRouter()


@router.post("/", response_model=ChannelDto, status_code=status.HTTP_201_CREATED)
async def register_channel(
    payload: ChannelCreateRequest,
    service: Annotated[ChannelService, Depends(get_channel_service)],
) -> ChannelDto:
    return await service.register_channel(payload)


@router.get("/{channel_id}", response_model=ChannelDto)
async def get_channel(
    channel_id: str,
    service: Annotated[ChannelService, Depends(get_channel_service)],
) -> ChannelDto:
    channel = await service.get_channel(channel_id)
    if not channel:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Channel not found")
    return channel


@router.get("/", response_model=list[ChannelDto])
async def list_channels(
    service: Annotated[ChannelService, Depends(get_channel_service)],
) -> list[ChannelDto]:
    return await service.list_channels()

