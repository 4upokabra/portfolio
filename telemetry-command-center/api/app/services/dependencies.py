"""Dependency providers."""

from functools import lru_cache

from .incident_service import IncidentService
from .metric_service import MetricService


@lru_cache(maxsize=1)
def get_incident_service() -> IncidentService:
    return IncidentService()


@lru_cache(maxsize=1)
def get_metric_service() -> MetricService:
    return MetricService()

