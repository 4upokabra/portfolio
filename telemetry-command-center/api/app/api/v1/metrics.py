"""Metric listing endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends

from ...services.dependencies import get_metric_service
from ...services.metric_service import MetricService
from ...models.metrics import MetricDto


router = APIRouter()


@router.get("/", response_model=list[MetricDto])
async def list_metrics(
    service: Annotated[MetricService, Depends(get_metric_service)],
) -> list[MetricDto]:
    return await service.list_metrics()

