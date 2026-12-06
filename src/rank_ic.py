"""Dependency-free Spearman Rank IC for cross-sectional factor tests."""

from __future__ import annotations

import math
from collections.abc import Iterable


def _average_ranks(values: list[float]) -> list[float]:
    """Return 1-based ranks, assigning tied values their average rank."""
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        average_rank = (start + 1 + end) / 2
        for position in range(start, end):
            ranks[order[position]] = average_rank
        start = end
    return ranks


def _pearson(xs: list[float], ys: list[float]) -> float:
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    denominator = math.sqrt(
        sum((x - mean_x) ** 2 for x in xs)
        * sum((y - mean_y) ** 2 for y in ys)
    )
    if denominator == 0:
        raise ValueError("Rank IC is undefined when either series is constant")
    return numerator / denominator


def rank_ic(
    factor: Iterable[float | None],
    forward_return: Iterable[float | None],
) -> float:
    """Compute Spearman correlation between factor values and forward returns.

    Pairs containing ``None`` or NaN are ignored. At least two valid pairs are
    required, and neither ranked series may be constant.
    """
    pairs = [
        (float(x), float(y))
        for x, y in zip(factor, forward_return, strict=True)
        if x is not None
        and y is not None
        and not math.isnan(float(x))
        and not math.isnan(float(y))
    ]
    if len(pairs) < 2:
        raise ValueError("at least two valid pairs are required")

    factor_ranks = _average_ranks([pair[0] for pair in pairs])
    return_ranks = _average_ranks([pair[1] for pair in pairs])
    return _pearson(factor_ranks, return_ranks)
