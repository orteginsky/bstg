import math
import pytest
from src.mock.loader import load_mock_data
from src.application.graph_engine import build_skill_graph
from src.application.optimizer import get_next_best_steps, find_optimal_path


def test_get_next_best_steps_python():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    graph = build_skill_graph(vacancies, skills, tau_threshold=0.01)

    top5 = get_next_best_steps(graph, "python", top_k=5)
    assert len(top5) <= 5
    assert len(top5) > 0

    # Ensure ranking is strictly descending by Score Z
    z_scores = [item.score_z for item in top5]
    assert z_scores == sorted(z_scores, reverse=True)


def test_dijkstra_pathfinding_accuracy():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    graph = build_skill_graph(vacancies, skills, tau_threshold=0.01)

    # Solve path from python -> aws
    result = find_optimal_path(graph, "python", "aws")
    assert result is not None
    assert result.source_skill_id == "python"
    assert result.target_skill_id == "aws"
    assert len(result.steps) > 1

    # Mathematical equivalence check: sum(-ln(Z_i)) == -ln(prod(Z_i))
    sum_cost = result.total_accumulated_cost
    prod_z = result.total_accumulated_score_z
    expected_cost = -math.log(prod_z)

    assert pytest.approx(sum_cost, abs=1e-5) == expected_cost


def test_unreachable_or_invalid_node():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    graph = build_skill_graph(vacancies, skills)

    res = find_optimal_path(graph, "non_existent_skill", "aws")
    assert res is None
