import pytest
from src.application.math.roi import calculate_delta_m_hat, calculate_s_roi


def test_delta_m_hat():
    assert pytest.approx(calculate_delta_m_hat(11.0, 10.8), rel=1e-5) == 0.2


def test_s_roi_symmetry_and_monotonicity():
    # When delta_m_hat = 0, S_ROI = 1 / (1 + exp(0)) = 0.5
    assert pytest.approx(calculate_s_roi(0.0, gamma=3.0), rel=1e-5) == 0.5

    # Positive delta -> S_ROI > 0.5
    s_pos = calculate_s_roi(0.2, gamma=3.0)
    assert s_pos > 0.5

    # Negative delta -> S_ROI < 0.5
    s_neg = calculate_s_roi(-0.2, gamma=3.0)
    assert s_neg < 0.5

    # Monotonicity: higher delta -> higher S_ROI
    assert s_pos > s_neg
