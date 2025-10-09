"""Prometheus metrics endpoint."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, CollectorRegistry, Counter, generate_latest


registry = CollectorRegistry()
incidents_ingested = Counter(
    "tcc_incidents_ingested_total",
    "Total incidents ingested",
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

