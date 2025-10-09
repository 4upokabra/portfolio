"""Pipeline management endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from ...models.pipelines import PipelineCreateRequest, PipelineDto
from ...services.pipeline_service import PipelineService
from ...services.dependencies import get_pipeline_service


router = APIRouter()


@router.post("/", response_model=PipelineDto, status_code=status.HTTP_201_CREATED)
async def create_pipeline(
    payload: PipelineCreateRequest,
    service: Annotated[PipelineService, Depends(get_pipeline_service)],
) -> PipelineDto:
    return await service.create_pipeline(payload)


@router.get("/{pipeline_id}", response_model=PipelineDto)
async def get_pipeline(
    pipeline_id: str,
    service: Annotated[PipelineService, Depends(get_pipeline_service)],
) -> PipelineDto:
    pipeline = await service.get_pipeline(pipeline_id)
    if not pipeline:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pipeline not found")
    return pipeline


@router.get("/", response_model=list[PipelineDto])
async def list_pipelines(
    service: Annotated[PipelineService, Depends(get_pipeline_service)],
) -> list[PipelineDto]:
    return await service.list_pipelines()

