import math


def calculate_delta_m_hat(m_hat_intersection: float, m_hat_source: float) -> float:
    """
    Calculates expected logarithmic salary increase delta_m_hat(h_A, h_B).
    DSM formula §4.1:
    delta_m_hat = m_hat(f({h_A, h_B})) - m_hat(f(h_A))
    """
    return m_hat_intersection - m_hat_source


def calculate_s_roi(delta_m_hat: float, gamma: float = 3.0) -> float:
    """
    Maps salary delta to bounded sigmoidal factor S_ROI in (0, 1).
    DSM formula §4.2:
    S_ROI(h_A, h_B; gamma) = 1 / (1 + exp(-gamma * delta_m_hat))
    """
    exponent = -gamma * delta_m_hat
    # Prevent overflow in exp
    if exponent > 700:
        return 1e-9
    if exponent < -700:
        return 1.0 - 1e-9

    val = 1.0 / (1.0 + math.exp(exponent))
    # Clamp to (1e-9, 1 - 1e-9)
    return max(1e-9, min(1.0 - 1e-9, val))
