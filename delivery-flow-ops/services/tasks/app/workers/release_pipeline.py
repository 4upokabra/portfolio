"""Celery task stubs for release pipelines."""

from __future__ import annotations

from celery import Celery

app = Celery("release_pipeline")


@app.task
def run_stage(release_id: str, stage: str) -> str:
    return f"Release {release_id} executed stage {stage}"

