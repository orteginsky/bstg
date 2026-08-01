import random
import numpy as np
from scipy.stats import spearmanr
from pydantic import BaseModel, ConfigDict

from src.domain.vacancies import JobVacancy
from src.domain.skills import Skill
from src.domain.graph import SkillGraph
from src.application.graph_engine import build_skill_graph
from src.application.optimizer import get_next_best_steps


class SensitivityMetrics(BaseModel):
    model_config = ConfigDict(frozen=True)

    param_name: str
    param_value: float
    total_edges: int
    graph_density: float
    spearman_rank_correlation: float


class BootstrapEdgeMetrics(BaseModel):
    model_config = ConfigDict(frozen=True)

    edge_key: tuple[str, str]
    mean_z: float
    std_error_z: float
    ci_95_lower: float
    ci_95_upper: float
    persistence_ratio: float  # Percentage of 100 replicas where edge survived


class AblationModelResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    model_name: str
    top_recommendations: list[str]
    top_scores: list[float]


class SimulationReport(BaseModel):
    model_config = ConfigDict(frozen=True)

    sensitivity_results: list[SensitivityMetrics]
    bootstrap_results: list[BootstrapEdgeMetrics]
    ablation_results: list[AblationModelResult]


def run_sensitivity_analysis(
    vacancies: list[JobVacancy], skills: list[Skill]
) -> list[SensitivityMetrics]:
    """
    Executes parameter sweeps over alpha, beta, gamma, k_0, and tau_threshold.
    """
    baseline_graph = build_skill_graph(vacancies, skills, tau_threshold=0.05)
    num_nodes = len(skills)
    max_possible_edges = num_nodes * (num_nodes - 1)

    # Baseline edge rank for Spearman correlation
    baseline_edge_dict = {k: v.score_z for k, v in baseline_graph.edges.items()}
    sorted_baseline_keys = sorted(baseline_edge_dict.keys())
    baseline_scores = [baseline_edge_dict[k] for k in sorted_baseline_keys]

    results: list[SensitivityMetrics] = []

    # Parameter variations
    variations = [
        ("alpha", 0.5), ("alpha", 1.5), ("alpha", 2.0),
        ("beta", 0.5), ("beta", 1.0), ("beta", 2.0),
        ("gamma", 1.0), ("gamma", 3.0), ("gamma", 5.0),
        ("k_0", 5.0), ("k_0", 20.0), ("k_0", 50.0),
        ("tau_threshold", 0.01), ("tau_threshold", 0.05), ("tau_threshold", 0.15),
    ]

    for p_name, p_val in variations:
        kwargs = {
            "alpha": 1.0, "beta": 1.5, "gamma": 3.0, "k_0": 20.0, "tau_threshold": 0.05
        }
        kwargs[p_name] = p_val
        graph = build_skill_graph(vacancies, skills, **kwargs)

        total_edges = len(graph.edges)
        density = total_edges / max_possible_edges

        # Compute Spearman correlation against baseline for overlapping edges
        scores_var = [graph.edges[k].score_z if k in graph.edges else 0.0 for k in sorted_baseline_keys]
        if len(set(scores_var)) > 1 and len(set(baseline_scores)) > 1:
            corr, _ = spearmanr(baseline_scores, scores_var)
            corr_val = float(corr) if not np.isnan(corr) else 1.0
        else:
            corr_val = 1.0

        results.append(
            SensitivityMetrics(
                param_name=p_name,
                param_value=p_val,
                total_edges=total_edges,
                graph_density=density,
                spearman_rank_correlation=corr_val,
            )
        )

    return results


def run_bootstrapping(
    vacancies: list[JobVacancy],
    skills: list[Skill],
    n_bootstraps: int = 100,
    seed: int = 42,
) -> list[BootstrapEdgeMetrics]:
    """
    Runs B=100 bootstrap resamples with replacement over job vacancies.
    """
    random.seed(seed)
    np.random.seed(seed)

    target_edge_keys = [("python", "sql"), ("python", "fastapi"), ("python", "docker"), ("python", "aws")]

    bootstrap_scores: dict[tuple[str, str], list[float]] = {k: [] for k in target_edge_keys}
    bootstrap_persistence: dict[tuple[str, str], int] = {k: 0 for k in target_edge_keys}

    n_vacancies = len(vacancies)

    for _ in range(n_bootstraps):
        resampled_indices = np.random.choice(n_vacancies, size=n_vacancies, replace=True)
        resampled_vacancies = [vacancies[i] for i in resampled_indices]

        bg = build_skill_graph(resampled_vacancies, skills, tau_threshold=0.01)

        for key in target_edge_keys:
            edge = bg.get_edge(key[0], key[1])
            if edge:
                bootstrap_scores[key].append(edge.score_z)
                bootstrap_persistence[key] += 1
            else:
                bootstrap_scores[key].append(0.0)

    results: list[BootstrapEdgeMetrics] = []
    for key in target_edge_keys:
        scores = np.array(bootstrap_scores[key])
        mean_z = float(np.mean(scores))
        std_err = float(np.std(scores, ddof=1)) if len(scores) > 1 else 0.0
        ci_lower = float(np.percentile(scores, 2.5))
        ci_upper = float(np.percentile(scores, 97.5))
        persistence = float(bootstrap_persistence[key] / n_bootstraps)

        results.append(
            BootstrapEdgeMetrics(
                edge_key=key,
                mean_z=mean_z,
                std_error_z=std_err,
                ci_95_lower=ci_lower,
                ci_95_upper=ci_upper,
                persistence_ratio=persistence,
            )
        )

    return results


def run_ablation_study(
    vacancies: list[JobVacancy], skills: list[Skill], source_skill: str = "python"
) -> list[AblationModelResult]:
    """
    Compares 4 model variants (A: Pure Freq, B: Freq+NLP, C: Freq+Salary, D: Full BSTG).
    """
    models_config = [
        ("Model A (Pure Frequency)", {"alpha": 1.0, "beta": 0.0, "k_0": 0.0001}),
        ("Model B (Frequency + NLP)", {"alpha": 1.0, "beta": 0.0, "k_0": 20.0}),
        ("Model C (Frequency + Salary)", {"alpha": 1.0, "beta": 1.5, "k_0": 0.0001}),
        ("Model D (Full BSTG)", {"alpha": 1.0, "beta": 1.5, "k_0": 20.0}),
    ]

    ablation_results: list[AblationModelResult] = []

    for name, kwargs in models_config:
        graph = build_skill_graph(vacancies, skills, tau_threshold=0.001, **kwargs)
        top5 = get_next_best_steps(graph, source_skill, top_k=5)

        recs = [item.target_id for item in top5]
        scores = [item.score_z for item in top5]

        ablation_results.append(
            AblationModelResult(
                model_name=name,
                top_recommendations=recs,
                top_scores=scores,
            )
        )

    return ablation_results


def run_full_simulation_suite(
    vacancies: list[JobVacancy], skills: list[Skill]
) -> SimulationReport:
    """
    Runs the complete Hito H5 experimental validation suite.
    """
    sens = run_sensitivity_analysis(vacancies, skills)
    boot = run_bootstrapping(vacancies, skills, n_bootstraps=100, seed=42)
    abl = run_ablation_study(vacancies, skills, source_skill="python")

    return SimulationReport(
        sensitivity_results=sens,
        bootstrap_results=boot,
        ablation_results=abl,
    )
