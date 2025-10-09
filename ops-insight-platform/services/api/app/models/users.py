"""User models."""

from pydantic import BaseModel, EmailStr


class UserCreateRequest(BaseModel):
    email: EmailStr
    full_name: str
    role: str


class UserDto(UserCreateRequest):
    id: str

