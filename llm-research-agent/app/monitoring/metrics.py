"""Prometheus metrics endpoint."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, CollectorRegistry, Counter, Gauge, generate_latest


registry = CollectorRegistry()
research_submitted = Counter(
    "lra_research_submitted_total",
    "Total researches submitted",
    registry=registry,
)
research_running = Gauge(
    "lra_research_running",
    "Number of running researches",
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

