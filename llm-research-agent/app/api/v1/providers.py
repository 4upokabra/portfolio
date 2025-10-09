"""LLM providers metadata endpoints."""

from fastapi import APIRouter

from ...models.providers import ProviderDto


router = APIRouter()


@router.get("/", response_model=list[ProviderDto])
async def list_providers() -> list[ProviderDto]:
    return [
        ProviderDto(name="deepseek", capabilities=["research", "analysis"]),
        ProviderDto(name="openai", capabilities=["reasoning", "coding"]),
        ProviderDto(name="gemini", capabilities=["multimodal"]),
    ]

