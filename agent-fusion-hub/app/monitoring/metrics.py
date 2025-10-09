"""Prometheus metrics endpoint."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, CollectorRegistry, Counter, generate_latest


registry = CollectorRegistry()
flows_created = Counter(
    "afh_flows_created_total",
    "Total number of flows created",
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    """Expose Prometheus metrics."""

    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

