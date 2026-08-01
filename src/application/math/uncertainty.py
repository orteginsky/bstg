from src.domain.value_objects import UncertaintyMetrics


def build_uncertainty_metrics(
    n_source: int,
    sigma_hat_squared: float,
    sim_nlp: float,
    k_0: float = 20.0,
) -> UncertaintyMetrics:
    """
    Constructs the UncertaintyMetrics value object U = <U_freq, U_sal, U_sem>.
    DSM §2 formulas:
    U_freq = 1.0 - n / (n + k_0)
    U_sal = hat_sigma^2
    U_sem = 1.0 - Sim_NLP
    """
    if n_source < 0:
        n_source = 0

    u_freq = max(0.0, min(1.0, 1.0 - n_source / (n_source + k_0)))
    u_sal = max(0.0, sigma_hat_squared)
    u_sem = max(0.0, min(1.0, 1.0 - sim_nlp))

    return UncertaintyMetrics(u_freq=u_freq, u_sal=u_sal, u_sem=u_sem)
