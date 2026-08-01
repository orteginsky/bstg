import math


def calculate_p_conditional(n_cooccurrences: int, n_source: int) -> float:
    """
    Calculates empirical directed conditional probability P(h_B | h_A) without smoothing.
    DSM formula §3: P(h_B | h_A) = |f(h_A) cap f(h_B)| / |f(h_A)|
    """
    if n_source == 0:
        return 0.0
    if n_cooccurrences < 0 or n_source < 0 or n_cooccurrences > n_source:
        raise ValueError(
            f"Invalid co-occurrence parameters: n_cooccurrences={n_cooccurrences}, n_source={n_source}"
        )
    return n_cooccurrences / n_source


def calculate_p_smoothed(
    n_cooccurrences: int,
    n_source: int,
    total_vacancies: int,
    epsilon: float = 0.01,
) -> float:
    """
    Calculates directed Laplace-smoothed probability P_smoothed(h_B | h_A).
    DSM formula §3.1-3.2:
    P_smoothed = ( |f(h_A) cap f(h_B)| + epsilon ) / ( |f(h_A)| + epsilon * N )
    """
    if total_vacancies <= 0:
        raise ValueError(f"Total vacancies N must be > 0, got {total_vacancies}")

    numerator = n_cooccurrences + epsilon
    denominator = n_source + epsilon * total_vacancies
    return numerator / denominator


def calculate_cosine_similarity(
    vec_a: tuple[float, ...], vec_b: tuple[float, ...]
) -> float:
    """
    Calculates bounded NLP cosine similarity Sim_NLP(h_A, h_B) in [0, 1].
    DSM formula §3.3: Sim_NLP = 0.5 * ( (e_A . e_B) / (||e_A||_2 ||e_B||_2) + 1 )
    """
    if len(vec_a) != len(vec_b):
        raise ValueError(f"Vector dimension mismatch: {len(vec_a)} vs {len(vec_b)}")
    if len(vec_a) == 0:
        raise ValueError("Vector dimensions must be >= 1")

    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))

    if norm_a == 0.0 or norm_b == 0.0:
        return 0.5  # Neutral cosine similarity for zero vectors

    raw_cosine = dot / (norm_a * norm_b)
    # Clamp raw cosine to [-1, 1] for numerical stability
    clamped_cosine = max(-1.0, min(1.0, raw_cosine))

    sim_nlp = 0.5 * (clamped_cosine + 1.0)
    # Clamp to [0, 1]
    return max(0.0, min(1.0, sim_nlp))


def calculate_s_hybrid(
    p_smoothed: float, sim_nlp: float, n_source: int, k_0: float = 20.0
) -> float:
    """
    Combines empirical and semantic probabilities with weight w(n).
    DSM formula §3.4:
    w(n) = n / (n + k_0)
    S_hybrid = w(n) * P_smoothed + (1 - w(n)) * Sim_NLP
    """
    if n_source < 0:
        raise ValueError(f"Sample size n_source must be >= 0, got {n_source}")

    w_n = n_source / (n_source + k_0)
    return w_n * p_smoothed + (1.0 - w_n) * sim_nlp
