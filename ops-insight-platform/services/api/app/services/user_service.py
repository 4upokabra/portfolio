"""User service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..core.logging import get_logger
from ..models.users import UserCreateRequest, UserDto
from ..monitoring.metrics import active_users


log = get_logger(__name__)


class UserService:
    def __init__(self) -> None:
        self._users: Dict[str, UserDto] = {}

    async def create_user(self, payload: UserCreateRequest) -> UserDto:
        user_id = str(uuid.uuid4())
        user = UserDto(id=user_id, **payload.model_dump())
        self._users[user_id] = user
        active_users.inc()
        log.info("User %s created", user_id)
        return user

    async def get_user(self, user_id: str) -> Optional[UserDto]:
        return self._users.get(user_id)

    async def list_users(self) -> List[UserDto]:
        return list(self._users.values())

