"""Provider metadata models."""

from pydantic import BaseModel


class ProviderDto(BaseModel):
    name: str
    capabilities: list[str]

