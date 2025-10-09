"""Dependency providers."""

from functools import lru_cache

from .pipeline_service import PipelineService
from .release_service import ReleaseService
from .quota_service import QuotaService


@lru_cache(maxsize=1)
def get_pipeline_service() -> PipelineService:
    return PipelineService()


@lru_cache(maxsize=1)
def get_release_service() -> ReleaseService:
    return ReleaseService()


@lru_cache(maxsize=1)
def get_quota_service() -> QuotaService:
    return QuotaService()

