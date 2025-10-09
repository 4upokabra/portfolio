from __future__ import annotations
from typing import Any

def fetch_logs(limit: int = 10) -> list[dict[str, Any]]:
    return [{"message": "Error: disk full", "level": "error"} for _ in range(limit)]
