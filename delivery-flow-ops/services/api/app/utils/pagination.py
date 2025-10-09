"""Pagination helpers."""

from typing import Generic, Sequence, TypeVar

T = TypeVar("T")


class Page(Generic[T]):
    def __init__(self, items: Sequence[T], total: int, limit: int, offset: int) -> None:
        self.items = list(items)
        self.total = total
        self.limit = limit
        self.offset = offset

