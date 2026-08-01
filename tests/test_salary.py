import math
import pytest
from src.application.math.salary import calculate_m_hat, calculate_sigma_hat_squared


def test_calculate_m_hat_empty_sample():
    # When |E| = 0, returns log(s_tilde)
    m_hat = calculate_m_hat([], global_median_salary=45000.0, k=10.0)
    assert pytest.approx(m_hat, rel=1e-5) == math.log(45000.0)


def test_calculate_m_hat_shrinkage():
    salaries = [50000.0, 60000.0]
    global_median = 45000.0
    m_hat = calculate_m_hat(salaries, global_median_salary=global_median, k=10.0)

    # Sample log mean is higher, but shrinkage towards prior lowers it slightly
    sample_log_mean = (math.log(50000) + math.log(60000)) / 2.0
    prior_log = math.log(global_median)

    assert prior_log < m_hat < sample_log_mean


def test_calculate_sigma_hat_squared_empty_and_single():
    global_var = 0.35
    # |E| = 0 -> returns global_log_variance
    assert calculate_sigma_hat_squared([], global_log_variance=global_var) == global_var

    # |E| = 1 -> sample var = 0, returns global_log_variance
    assert calculate_sigma_hat_squared([50000.0], global_log_variance=global_var) == global_var


def test_calculate_sigma_hat_squared_sample():
    salaries = [40000.0, 45000.0, 50000.0]
    global_var = 0.35
    sigma2 = calculate_sigma_hat_squared(salaries, global_log_variance=global_var, k_v=5.0)

    assert sigma2 > 0.0
