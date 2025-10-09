"""Google Sheets export stub."""

from __future__ import annotations

from typing import Sequence

from ..core.logging import get_logger


log = get_logger(__name__)


async def export_incidents_to_sheets(incidents: Sequence[dict[str, str]]) -> None:
    """Simulate export by logging payload."""

    log.info("Exporting %s incidents to Google Sheets", len(incidents))

