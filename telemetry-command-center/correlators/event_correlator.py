from __future__ import annotations
from typing import Iterable

def correlate(events: Iterable[dict[str, str]]) -> dict[str, str]:
    return {"summary": f"Correlated {len(list(events))} events"}
