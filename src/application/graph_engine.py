import math
import numpy as np

from src.domain.skills import Skill
from src.domain.vacancies import JobVacancy
from src.domain.graph import SkillEdge, SkillGraph

from src.application.math.salary import calculate_m_hat, calculate_sigma_hat_squared
from src.application.math.probability import (
    calculate_p_conditional,
    calculate_p_smoothed,
    calculate_cosine_similarity,
    calculate_s_hybrid,
)
from src.application.math.roi import calculate_delta_m_hat, calculate_s_roi
from src.application.math.metrics import (
    calculate_score_z,
    calculate_transition_cost,
    calculate_edge_confidence,
)
from src.application.math.uncertainty import build_uncertainty_metrics


def build_skill_graph(
    vacancies: list[JobVacancy],
    skills: list[Skill],
    k: float = 10.0,
    k_v: float = 5.0,
    k_0: float = 20.0,
    k_c: float = 15.0,
    mu_sigma: float = 0.5,
    epsilon: float = 0.01,
    gamma: float = 3.0,
    alpha: float = 1.0,
    beta: float = 1.5,
    tau_threshold: float = 0.05,
) -> SkillGraph:
    """
    Constructs the Bayesian Skill Transition Graph G_BSTG = (V, E, W_Z, C) deterministically.
    Orchestrates pure math engine functions without mutating state.
    """
    total_vacancies = len(vacancies)
    if total_vacancies == 0:
        raise ValueError("Cannot build SkillGraph from an empty vacancy list.")

    # 1. Map Skills and Index Support Sets f(h_i)
    skills_dict: dict[str, Skill] = {s.id: s for s in skills}
    
    # Map vacancy ID to its salary amount
    vacancy_salary_map: dict[str, float] = {v.id: v.salary.amount for v in vacancies}
    all_salaries = list(vacancy_salary_map.values())
    
    # Global median salary
    global_median_salary = float(np.median(all_salaries))
    
    # Global log variance
    log_salaries = [math.log(s) for s in all_salaries]
    mean_log_salary = sum(log_salaries) / total_vacancies
    if total_vacancies > 1:
        global_log_variance = sum((x - mean_log_salary) ** 2 for x in log_salaries) / (total_vacancies - 1)
    else:
        global_log_variance = 0.35

    # Index support set f(h_i): set of vacancy IDs containing skill h_i
    support_map: dict[str, set[str]] = {s_id: set() for s_id in skills_dict}
    for v in vacancies:
        for s_id in v.skill_ids:
            if s_id in support_map:
                support_map[s_id].add(v.id)

    edges_dict: dict[tuple[str, str], SkillEdge] = {}

    # 2. Pairwise Edge Construction for all h_A != h_B
    skill_ids = list(skills_dict.keys())
    for source_id in skill_ids:
        source_skill = skills_dict[source_id]
        f_source = support_map[source_id]
        n_source = len(f_source)
        source_salaries = [vacancy_salary_map[v_id] for v_id in f_source]

        # Calculate m_hat for source skill f(h_A)
        m_hat_source = calculate_m_hat(
            salaries=source_salaries,
            global_median_salary=global_median_salary,
            k=k,
        )

        for target_id in skill_ids:
            if source_id == target_id:
                continue

            target_skill = skills_dict[target_id]
            f_target = support_map[target_id]
            
            # Co-occurrence intersection f({h_A, h_B})
            f_intersection = f_source.intersection(f_target)
            n_cooccurrences = len(f_intersection)
            intersection_salaries = [vacancy_salary_map[v_id] for v_id in f_intersection]

            # Mathematical engine evaluations
            m_hat_intersection = calculate_m_hat(
                salaries=intersection_salaries,
                global_median_salary=global_median_salary,
                k=k,
            )

            sigma_hat_squared_intersection = calculate_sigma_hat_squared(
                salaries=intersection_salaries,
                global_log_variance=global_log_variance,
                k_v=k_v,
            )

            p_cond = calculate_p_conditional(
                n_cooccurrences=n_cooccurrences,
                n_source=n_source,
            )

            p_smooth = calculate_p_smoothed(
                n_cooccurrences=n_cooccurrences,
                n_source=n_source,
                total_vacancies=total_vacancies,
                epsilon=epsilon,
            )

            sim_nlp = calculate_cosine_similarity(
                vec_a=source_skill.embedding.vector,
                vec_b=target_skill.embedding.vector,
            )

            s_hybrid = calculate_s_hybrid(
                p_smoothed=p_smooth,
                sim_nlp=sim_nlp,
                n_source=n_source,
                k_0=k_0,
            )

            delta_m_hat = calculate_delta_m_hat(
                m_hat_intersection=m_hat_intersection,
                m_hat_source=m_hat_source,
            )

            s_roi = calculate_s_roi(
                delta_m_hat=delta_m_hat,
                gamma=gamma,
            )

            score_z = calculate_score_z(
                s_hybrid=s_hybrid,
                s_roi=s_roi,
                alpha=alpha,
                beta=beta,
            )

            # Pruning threshold filter
            if score_z < tau_threshold:
                continue

            transition_cost = calculate_transition_cost(score_z=score_z)

            confidence = calculate_edge_confidence(
                n_source=n_source,
                sigma_hat_squared_intersection=sigma_hat_squared_intersection,
                k_c=k_c,
                mu_sigma=mu_sigma,
            )

            uncertainty = build_uncertainty_metrics(
                n_source=n_source,
                sigma_hat_squared=sigma_hat_squared_intersection,
                sim_nlp=sim_nlp,
                k_0=k_0,
            )

            cold_start = bool(n_source < k_0)

            edge = SkillEdge(
                source_id=source_id,
                target_id=target_id,
                p_conditional=p_cond,
                p_smoothed=p_smooth,
                sim_nlp=sim_nlp,
                s_hybrid=s_hybrid,
                delta_m_hat=delta_m_hat,
                s_roi=s_roi,
                score_z=score_z,
                transition_cost=transition_cost,
                confidence=confidence,
                uncertainty=uncertainty,
                sample_size=n_source,
                cold_start=cold_start,
            )

            edges_dict[(source_id, target_id)] = edge

    return SkillGraph(
        nodes=skills_dict,
        edges=edges_dict,
        total_vacancies_analyzed=total_vacancies,
        global_median_salary=global_median_salary,
    )
