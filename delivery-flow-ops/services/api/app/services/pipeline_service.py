"""Pipeline service (in-memory stub)."""

from __future__ import annotations

import uuid
from typing import Dict, List, Optional

from ..core.logging import get_logger
from ..models.pipelines import PipelineCreateRequest, PipelineDto
from ..monitoring.metrics import pipelines_total


log = get_logger(__name__)


class PipelineService:
    def __init__(self) -> None:
        self._pipelines: Dict[str, PipelineDto] = {}

    async def create_pipeline(self, payload: PipelineCreateRequest) -> PipelineDto:
        pipeline_id = str(uuid.uuid4())
        pipeline = PipelineDto(id=pipeline_id, **payload.model_dump())
        self._pipelines[pipeline_id] = pipeline
        pipelines_total.inc()
        log.info("Pipeline %s created (%s stages)", pipeline_id, len(payload.stages))
        return pipeline

    async def get_pipeline(self, pipeline_id: str) -> Optional[PipelineDto]:
        return self._pipelines.get(pipeline_id)

    async def list_pipelines(self) -> List[PipelineDto]:
        return list(self._pipelines.values())

