from __future__ import annotations

import math
from collections.abc import Sequence


def precision_at_k(retrieved: Sequence[str], relevant: set[str], k: int) -> float:
    if k < 1:
        raise ValueError("k must be positive")
    selected = list(retrieved[:k])
    return sum(item in relevant for item in selected) / k


def recall_at_k(retrieved: Sequence[str], relevant: set[str], k: int) -> float:
    if k < 1:
        raise ValueError("k must be positive")
    if not relevant:
        return 0.0
    return sum(item in relevant for item in retrieved[:k]) / len(relevant)


def reciprocal_rank(retrieved: Sequence[str], relevant: set[str]) -> float:
    for rank, item in enumerate(retrieved, start=1):
        if item in relevant:
            return 1.0 / rank
    return 0.0


def ndcg_at_k(retrieved: Sequence[str], relevant: set[str], k: int) -> float:
    if k < 1:
        raise ValueError("k must be positive")
    gains = [1.0 if item in relevant else 0.0 for item in retrieved[:k]]
    dcg = sum(gain / math.log2(rank + 1) for rank, gain in enumerate(gains, start=1))
    ideal_hits = min(len(relevant), k)
    ideal = sum(1.0 / math.log2(rank + 1) for rank in range(1, ideal_hits + 1))
    return dcg / ideal if ideal else 0.0


def paper_composite(hallucination_absence: float, doctrine: float, format_compliance: float, relevance: float, consistency: float) -> float:
    """ESCAI paper's reported five-criterion weighting; values must be in [0, 1]."""
    values = (hallucination_absence, doctrine, format_compliance, relevance, consistency)
    if any(not 0.0 <= value <= 1.0 for value in values):
        raise ValueError("All criteria must be between 0 and 1")
    return (
        0.30 * hallucination_absence
        + 0.25 * doctrine
        + 0.20 * format_compliance
        + 0.15 * relevance
        + 0.10 * consistency
    )
