"""Iteration helpers shared by the export jobs."""

from typing import Iterator, Sequence, TypeVar

T = TypeVar("T")


def chunked(items: Sequence[T], size: int) -> Iterator[Sequence[T]]:
    """Yield successive chunks of at most *size* items.

    Raises:
        ValueError: if *size* is not positive.
    """
    if size <= 0:
        raise ValueError("size must be positive")
    for start in range(0, len(items), size):
        yield items[start:start + size]
