import math


def calculate_score_z(
    s_hybrid: float, s_roi: float, alpha: float = 1.0, beta: float = 1.5
) -> float:
    """
    Calculates Directed Multivariable Score Z(h_A -> h_B).
    DSM formula §4.2:
    Z(h_A -> h_B) = [S_hybrid]^alpha * [S_ROI]^beta
    Bounded in (0, 1).
    """
    if s_hybrid <= 0:
        s_hybrid = 1e-9
    if s_roi <= 0:
        s_roi = 1e-9

    z_raw = (s_hybrid**alpha) * (s_roi**beta)
    # Clamp strictly to (1e-9, 1.0 - 1e-9)
    return max(1e-9, min(1.0 - 1e-9, z_raw))


def calculate_transition_cost(score_z: float) -> float:
    """
    Maps Score Z to additive cost w_cost = -ln(Z).
    DSM formula §7.2:
    w_cost(h_A -> h_B) = -ln(Z(h_A -> h_B)) > 0
    """
    if score_z <= 0.0 or score_z >= 1.0:
        raise ValueError(f"Score Z must be strictly in (0, 1), got {score_z}")

    cost = -math.log(score_z)
    return max(1e-6, cost)


def calculate_edge_confidence(
    n_source: int,
    sigma_hat_squared_intersection: float,
    k_c: float = 15.0,
    mu_sigma: float = 0.5,
) -> float:
    """
    Calculates quantitative edge confidence C(h_A -> h_B) in (0, 1].
    DSM formula §5.1:
    C(h_A -> h_B) = ( n / (n + k_c) ) * exp( -mu_sigma * sqrt(hat_sigma^2_intersection) )
    """
    if n_source < 0:
        raise ValueError(f"n_source must be >= 0, got {n_source}")
    if sigma_hat_squared_intersection < 0:
        sigma_hat_squared_intersection = 0.0

    sample_factor = n_source / (n_source + k_c)
    variance_penalty = math.exp(-mu_sigma * math.sqrt(sigma_hat_squared_intersection))
    conf = sample_factor * variance_penalty
    return max(1e-9, min(1.0, conf))
