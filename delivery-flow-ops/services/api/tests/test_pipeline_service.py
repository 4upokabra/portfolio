"""Tests for PipelineService."""

import pytest

from app.services.pipeline_service import PipelineService
from app.models.pipelines import PipelineCreateRequest, PipelineType


@pytest.mark.asyncio
async def test_create_pipeline() -> None:
    service = PipelineService()

    payload = PipelineCreateRequest(
        name="Deploy API",
        pipeline_type=PipelineType.deployment,
        stages=["tests", "build", "deploy"],
    )

    pipeline = await service.create_pipeline(payload)

    assert pipeline.id
    stored = await service.get_pipeline(pipeline.id)
    assert stored is not None

