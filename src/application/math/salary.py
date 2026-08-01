import math


def calculate_m_hat(
    salaries: list[float], global_median_salary: float, k: float = 10.0
) -> float:
    """
    Calculates Bayesian logarithmic empirical salary estimate m_hat(E, k).
    DSM formula §2.2:
    m_hat(E, k) = [ sum_{t in E} ln(s(t)) + k * ln(s_tilde_{T_p}) ] / ( |E| + k )
    """
    if global_median_salary <= 0:
        raise ValueError(f"Global median salary must be strictly positive (> 0), got {global_median_salary}")

    log_prior = math.log(global_median_salary)

    n = len(salaries)
    if n == 0:
        return log_prior

    sum_log_salaries = sum(math.log(s) for s in salaries)
    return (sum_log_salaries + k * log_prior) / (n + k)


def calculate_sigma_hat_squared(
    salaries: list[float], global_log_variance: float, k_v: float = 5.0
) -> float:
    """
    Calculates combined posterior salary variance hat_sigma^2_E.
    DSM formula §2.3:
    hat_sigma^2_E = [ (|E| - 1) * v(E) + k_v * sigma^2_{T_p} ] / ( |E| + k_v - 1 )

    Where v(E) is the unbiased sample log variance.
    Edge cases:
    - If |E| == 0 or |E| == 1, returns global_log_variance (sigma^2_{T_p}).
    """
    if global_log_variance < 0:
        raise ValueError(f"Global log variance must be >= 0, got {global_log_variance}")

    n = len(salaries)
    if n <= 1:
        return global_log_variance

    log_salaries = [math.log(s) for s in salaries]
    mean_log = sum(log_salaries) / n
    sample_var = sum((x - mean_log) ** 2 for x in log_salaries) / (n - 1)

    numerator = (n - 1) * sample_var + k_v * global_log_variance
    denominator = n + k_v - 1
    return numerator / denominator
