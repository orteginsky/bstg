import pytest
from src.mock.loader import load_mock_data
from src.application.graph_engine import build_skill_graph


def test_build_skill_graph_on_mock_data():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    graph = build_skill_graph(vacancies, skills, tau_threshold=0.05)

    assert len(graph.nodes) == 30
    assert graph.total_vacancies_analyzed == 100
    assert graph.global_median_salary > 0.0
    assert len(graph.edges) > 0

    # Verify no self-loops exist
    for (src, tgt), edge in graph.edges.items():
        assert src != tgt
        assert edge.source_id != edge.target_id
        assert edge.score_z >= 0.05  # Threshold check
        assert edge.transition_cost > 0.0


def test_graph_asymmetry_and_cold_start():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")
    graph = build_skill_graph(vacancies, skills, k_0=20.0, tau_threshold=0.01)

    # Check asymmetry for directed edges Z(A -> B) != Z(B -> A)
    py_sql = graph.get_edge("python", "sql")
    sql_py = graph.get_edge("sql", "python")

    if py_sql and sql_py:
        # Probabilities and Z scores should be asymmetric
        assert py_sql.p_conditional != sql_py.p_conditional or py_sql.sample_size != sql_py.sample_size

    # Check cold_start flagging for small sample nodes
    for (src, tgt), edge in graph.edges.items():
        if edge.sample_size < 20:
            assert edge.cold_start is True
        else:
            assert edge.cold_start is False
