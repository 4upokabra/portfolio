"""Prometheus metrics endpoint."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, CollectorRegistry, Counter, Gauge, generate_latest


registry = CollectorRegistry()
incidents_total = Counter(
    "oip_incidents_total",
    "Total incidents created",
    registry=registry,
)
dashboards_total = Counter(
    "oip_dashboards_total",
    "Total dashboards created",
    registry=registry,
)
active_users = Gauge(
    "oip_active_users",
    "Number of active users",
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

