"""Prometheus metrics endpoint."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, CollectorRegistry, generate_latest


registry = CollectorRegistry()
incidents_created = Counter(
    "cs_incidents_created_total",
    "Total number of incidents recorded",
    registry=registry,
)
channels_registered = Counter(
    "cs_channels_registered_total",
    "Total number of monitored channels",
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

