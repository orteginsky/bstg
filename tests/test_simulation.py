import pytest
from src.mock.loader import load_mock_data
from src.application.simulation import (
    run_sensitivity_analysis,
    run_bootstrapping,
    run_ablation_study,
    run_full_simulation_suite,
)


def test_sensitivity_analysis():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    sens_results = run_sensitivity_analysis(vacancies, skills)

    assert len(sens_results) > 0
    for item in sens_results:
        assert item.total_edges > 0
        assert 0.0 <= item.graph_density <= 1.0
        assert -1.0 <= item.spearman_rank_correlation <= 1.0


def test_bootstrapping_reproducibility():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    boot1 = run_bootstrapping(vacancies, skills, n_bootstraps=20, seed=42)
    boot2 = run_bootstrapping(vacancies, skills, n_bootstraps=20, seed=42)

    assert len(boot1) == len(boot2)
    for b1, b2 in zip(boot1, boot2):
        assert b1.edge_key == b2.edge_key
        assert pytest.approx(b1.mean_z, rel=1e-5) == b2.mean_z
        assert pytest.approx(b1.std_error_z, rel=1e-5) == b2.std_error_z
        assert 0.0 <= b1.persistence_ratio <= 1.0


def test_ablation_study():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    ablation = run_ablation_study(vacancies, skills, source_skill="python")

    assert len(ablation) == 4
    model_names = [a.model_name for a in ablation]
    assert "Model A (Pure Frequency)" in model_names
    assert "Model D (Full BSTG)" in model_names

    for model in ablation:
        assert len(model.top_recommendations) > 0


def test_full_simulation_suite_integration():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    report = run_full_simulation_suite(vacancies, skills)

    assert len(report.sensitivity_results) > 0
    assert len(report.bootstrap_results) > 0
    assert len(report.ablation_results) == 4
