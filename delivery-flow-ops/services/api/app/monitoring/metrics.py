"""Prometheus metrics for Delivery Flow Ops."""

from fastapi import APIRouter, Response
from prometheus_client import CONTENT_TYPE_LATEST, CollectorRegistry, Counter, Gauge, generate_latest


registry = CollectorRegistry()
pipelines_total = Counter(
    "dfo_pipelines_total",
    "Total number of pipelines registered",
    registry=registry,
)
releases_total = Counter(
    "dfo_releases_total",
    "Total number of releases",
    registry=registry,
)
quota_usage_gauge = Gauge(
    "dfo_quota_usage",
    "Current quota usage by id",
    ["quota_id"],
    registry=registry,
)


metrics_router = APIRouter()


@metrics_router.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(registry), media_type=CONTENT_TYPE_LATEST)

