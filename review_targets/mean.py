"""Small statistics helpers used by the reporting pipeline."""

from typing import Iterable


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of *values*.

    Raises:
        ValueError: if *values* is empty.
    """
    items = list(values)
    if not items:
        raise ValueError("mean() requires at least one value")
    return sum(items) / len(items)
