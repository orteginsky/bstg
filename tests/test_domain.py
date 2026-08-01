import pytest
from pydantic import ValidationError

from src.domain.value_objects import (
    CategoryEnum,
    EmbeddingVector,
    Salary,
    UncertaintyMetrics,
)
from src.domain.skills import Skill
from src.domain.vacancies import JobVacancy
from src.domain.graph import SkillEdge, SkillGraph


def test_embedding_vector_validations_and_math():
    emb = EmbeddingVector(vector=(0.6, 0.8))
    assert emb.dimension == 2
    assert pytest.approx(emb.norm_2, rel=1e-5) == 1.0

    emb2 = EmbeddingVector(vector=(0.0, 1.0))
    assert pytest.approx(emb.dot_product(emb2), rel=1e-5) == 0.8

    with pytest.raises(ValidationError):
        EmbeddingVector(vector=())

    with pytest.raises(ValidationError):
        EmbeddingVector(vector=(float("nan"), 1.0))


def test_salary_validation():
    s = Salary(amount=45000.0, currency="USD")
    assert s.amount == 45000.0
    assert pytest.approx(s.log_amount, rel=1e-5) == 10.714418

    with pytest.raises(ValidationError):
        Salary(amount=0.0)

    with pytest.raises(ValidationError):
        Salary(amount=-100.0)


def test_uncertainty_metrics_validation():
    u = UncertaintyMetrics(u_freq=0.2, u_sal=0.05, u_sem=0.1)
    assert u.u_freq == 0.2

    with pytest.raises(ValidationError):
        UncertaintyMetrics(u_freq=1.5, u_sal=0.05, u_sem=0.1)


def test_skill_immutability():
    emb = EmbeddingVector(vector=(1.0, 0.0))
    skill = Skill(
        id="python",
        name="Python",
        category=CategoryEnum.PROGRAMMING_LANGUAGE,
        embedding=emb,
    )
    assert skill.id == "python"

    with pytest.raises(ValidationError):
        skill.name = "Python 3"  # Immutable frozen model


def test_vacancy_validation():
    s = Salary(amount=50000.0)
    vacancy = JobVacancy(
        id="vac-1",
        title="Backend Engineer",
        company="TechCorp",
        salary=s,
        skill_ids=frozenset(["python", "sql"]),
    )
    assert "python" in vacancy.skill_ids

    with pytest.raises(ValidationError):
        JobVacancy(
            id="vac-2",
            title="Empty Skills",
            company="TechCorp",
            salary=s,
            skill_ids=frozenset(),
        )


def test_skill_edge_validations():
    u = UncertaintyMetrics(u_freq=0.1, u_sal=0.02, u_sem=0.05)
    edge = SkillEdge(
        source_id="python",
        target_id="fastapi",
        p_conditional=0.4,
        p_smoothed=0.38,
        sim_nlp=0.8,
        s_hybrid=0.5,
        delta_m_hat=0.15,
        s_roi=0.6,
        score_z=0.3,
        transition_cost=1.20397,
        confidence=0.85,
        uncertainty=u,
        sample_size=25,
        cold_start=False,
    )
    assert edge.source_id == "python"

    # Forbid self-loops
    with pytest.raises(ValidationError):
        SkillEdge(
            source_id="python",
            target_id="python",
            p_conditional=0.4,
            p_smoothed=0.38,
            sim_nlp=0.8,
            s_hybrid=0.5,
            delta_m_hat=0.15,
            s_roi=0.6,
            score_z=0.3,
            transition_cost=1.2,
            confidence=0.85,
            uncertainty=u,
            sample_size=25,
            cold_start=False,
        )


def test_skill_graph_aggregate_queries():
    emb = EmbeddingVector(vector=(1.0, 0.0))
    skill_a = Skill(id="python", name="Python", category=CategoryEnum.PROGRAMMING_LANGUAGE, embedding=emb)
    skill_b = Skill(id="fastapi", name="FastAPI", category=CategoryEnum.FRAMEWORK, embedding=emb)

    u = UncertaintyMetrics(u_freq=0.1, u_sal=0.02, u_sem=0.05)
    edge = SkillEdge(
        source_id="python",
        target_id="fastapi",
        p_conditional=0.4,
        p_smoothed=0.38,
        sim_nlp=0.8,
        s_hybrid=0.5,
        delta_m_hat=0.15,
        s_roi=0.6,
        score_z=0.3,
        transition_cost=1.2,
        confidence=0.85,
        uncertainty=u,
        sample_size=25,
        cold_start=False,
    )

    graph = SkillGraph(
        nodes={"python": skill_a, "fastapi": skill_b},
        edges={("python", "fastapi"): edge},
        total_vacancies_analyzed=100,
        global_median_salary=45000.0,
    )

    assert graph.get_node("python").name == "Python"
    assert len(graph.get_out_edges("python")) == 1
    assert len(graph.get_in_edges("fastapi")) == 1
    assert graph.get_edge("python", "fastapi") is not None
    assert graph.get_edge("fastapi", "python") is None
