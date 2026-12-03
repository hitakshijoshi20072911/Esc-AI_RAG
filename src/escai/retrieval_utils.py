from __future__ import annotations

import re

import numpy as np

TOKEN_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.casefold())


def reciprocal_rank_fusion(rankings: dict[str, list[int]], k: int = 60) -> dict[int, float]:
    if k < 1:
        raise ValueError("RRF k must be positive")
    scores: dict[int, float] = {}
    for ranked_indices in rankings.values():
        for rank, document_index in enumerate(ranked_indices, start=1):
            scores[document_index] = scores.get(document_index, 0.0) + 1.0 / (k + rank)
    return scores


def minmax(values: np.ndarray) -> np.ndarray:
    if values.size == 0:
        return values.astype(np.float32)
    low, high = float(values.min()), float(values.max())
    if np.isclose(low, high):
        return np.ones_like(values, dtype=np.float32)
    return ((values - low) / (high - low)).astype(np.float32)


def mmr_select(
    candidate_indices: list[int],
    relevance_scores: dict[int, float],
    vectors: np.ndarray,
    top_k: int,
    lambda_param: float = 0.7,
) -> list[int]:
    """MMR with normalized relevance and cosine similarity on normalized embeddings."""
    if not 0.0 <= lambda_param <= 1.0:
        raise ValueError("lambda_param must be between 0 and 1")
    if top_k < 1:
        raise ValueError("top_k must be positive")
    remaining = list(dict.fromkeys(candidate_indices))
    selected: list[int] = []
    while remaining and len(selected) < top_k:
        best_index: int | None = None
        best_score = -float("inf")
        for index in remaining:
            relevance = relevance_scores.get(index, 0.0)
            redundancy = 0.0
            if selected:
                redundancy = max(float(np.dot(vectors[index], vectors[chosen])) for chosen in selected)
            score = lambda_param * relevance - (1.0 - lambda_param) * redundancy
            if score > best_score:
                best_score, best_index = score, index
        assert best_index is not None
        selected.append(best_index)
        remaining.remove(best_index)
    return selected
