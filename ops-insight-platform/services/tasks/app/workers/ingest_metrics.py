from __future__ import annotations
from celery import Celery

app = Celery("ops_insight_tasks")


@app.task
def ingest(metric: str, value: float) -> str:
    return f"Ingested {metric}={value}"
