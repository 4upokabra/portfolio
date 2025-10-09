import pytest
from app.models.research import ResearchCreateRequest, ResearchStep
from app.services.research_service import ResearchService


@pytest.mark.asyncio
async def test_submit_research() -> None:
    service = ResearchService()
    payload = ResearchCreateRequest(
        topic="LLM frameworks",
        goals=["compare"],
        steps=[ResearchStep(provider="openai", objective="Summary")],
    )

    dto = await service.submit_research(payload)

    assert dto.id
    status = await service.get_status(dto.id)
    assert status is not None
