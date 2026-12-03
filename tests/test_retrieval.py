import numpy as np

from escai.retrieval_utils import mmr_select, reciprocal_rank_fusion


def test_rrf_combines_and_rewards_consensus():
    scores = reciprocal_rank_fusion({"bm25": [1, 2], "dense": [2, 1]}, k=60)
    assert scores[1] == scores[2]
    assert scores[1] > 0


def test_mmr_returns_unique_candidates():
    vectors = np.asarray([[1.0, 0.0], [0.99, 0.01], [0.0, 1.0]], dtype=np.float32)
    scores = {0: 1.0, 1: 0.95, 2: 0.8}
    selected = mmr_select([0, 1, 2], scores, vectors, top_k=2, lambda_param=0.5)
    assert len(selected) == 2
    assert len(set(selected)) == 2
    assert selected == [0, 2]
