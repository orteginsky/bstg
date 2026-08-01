import pytest
from src.application.math.probability import (
    calculate_p_conditional,
    calculate_p_smoothed,
    calculate_cosine_similarity,
    calculate_s_hybrid,
)


def test_p_conditional():
    assert calculate_p_conditional(0, 0) == 0.0
    assert calculate_p_conditional(10, 20) == 0.5

    with pytest.raises(ValueError):
        calculate_p_conditional(25, 20)


def test_p_smoothed():
    p_smooth = calculate_p_smoothed(n_cooccurrences=5, n_source=20, total_vacancies=100, epsilon=0.01)
    assert 0.0 < p_smooth < 1.0
    # Expected: (5 + 0.01) / (20 + 0.01 * 100) = 5.01 / 21 = ~0.23857
    assert pytest.approx(p_smooth, rel=1e-3) == 0.23857


def test_cosine_similarity():
    vec_a = (1.0, 0.0, 0.0)
    vec_b = (1.0, 0.0, 0.0)
    # Identical vectors -> Cosine = 1.0 -> Sim_NLP = 0.5 * (1 + 1) = 1.0
    assert pytest.approx(calculate_cosine_similarity(vec_a, vec_b), rel=1e-5) == 1.0

    vec_c = (-1.0, 0.0, 0.0)
    # Opposite vectors -> Cosine = -1.0 -> Sim_NLP = 0.5 * (-1 + 1) = 0.0
    assert pytest.approx(calculate_cosine_similarity(vec_a, vec_c), rel=1e-5) == 0.0


def test_s_hybrid_convergence():
    p_smooth = 0.8
    sim_nlp = 0.2

    # When n = 0, w(n) = 0 -> S_hybrid = Sim_NLP
    assert pytest.approx(calculate_s_hybrid(p_smooth, sim_nlp, n_source=0, k_0=20.0), rel=1e-5) == sim_nlp

    # When n is large (e.g. 2000), w(n) -> 1 -> S_hybrid approaches P_smoothed
    s_hybrid_large = calculate_s_hybrid(p_smooth, sim_nlp, n_source=2000, k_0=20.0)
    assert pytest.approx(s_hybrid_large, rel=1e-2) == p_smooth
