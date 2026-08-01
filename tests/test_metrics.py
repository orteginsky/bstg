import math
import pytest
from src.application.math.metrics import (
    calculate_score_z,
    calculate_transition_cost,
    calculate_edge_confidence,
)


def test_score_z_and_transition_cost():
    s_hybrid = 0.5
    s_roi = 0.6
    score_z = calculate_score_z(s_hybrid, s_roi, alpha=1.0, beta=1.5)
    assert 0.0 < score_z < 1.0

    cost = calculate_transition_cost(score_z)
    assert cost > 0.0
    assert pytest.approx(cost, rel=1e-5) == -math.log(score_z)


def test_edge_confidence():
    conf = calculate_edge_confidence(n_source=20, sigma_hat_squared_intersection=0.1, k_c=15.0, mu_sigma=0.5)
    assert 0.0 < conf <= 1.0

    with pytest.raises(ValueError):
        calculate_edge_confidence(n_source=-5, sigma_hat_squared_intersection=0.1)
