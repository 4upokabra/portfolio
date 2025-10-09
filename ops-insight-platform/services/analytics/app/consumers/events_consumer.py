from __future__ import annotations
from typing import Any

def consume_event(event: dict[str, Any]) -> None:
    print(f"Consumed event: {event['type']}")
