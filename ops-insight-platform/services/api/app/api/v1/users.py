"""User management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.users import UserCreateRequest, UserDto
from ...services.dependencies import get_user_service
from ...services.user_service import UserService


router = APIRouter()


@router.post("/", response_model=UserDto, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: UserCreateRequest,
    service: Annotated[UserService, Depends(get_user_service)],
) -> UserDto:
    return await service.create_user(payload)


@router.get("/{user_id}", response_model=UserDto)
async def get_user(
    user_id: str,
    service: Annotated[UserService, Depends(get_user_service)],
) -> UserDto:
    user = await service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=list[UserDto])
async def list_users(
    service: Annotated[UserService, Depends(get_user_service)],
) -> list[UserDto]:
    return await service.list_users()

