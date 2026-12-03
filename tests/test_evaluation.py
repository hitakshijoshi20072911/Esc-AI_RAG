import pytest

from escai.evaluation import ndcg_at_k, paper_composite, precision_at_k, recall_at_k, reciprocal_rank


def test_retrieval_metrics_known_values():
    retrieved = ["a", "x", "b"]
    relevant = {"a", "b"}
    assert precision_at_k(retrieved, relevant, 2) == 0.5
    assert recall_at_k(retrieved, relevant, 2) == 0.5
    assert reciprocal_rank(retrieved, relevant) == 1.0
    assert 0.0 < ndcg_at_k(retrieved, relevant, 3) <= 1.0


def test_paper_composite_weights_sum_to_one():
    assert paper_composite(1, 1, 1, 1, 1) == pytest.approx(1.0)
    with pytest.raises(ValueError):
        paper_composite(1.1, 1, 1, 1, 1)
