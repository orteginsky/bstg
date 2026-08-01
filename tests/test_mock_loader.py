import os
import pytest

from src.mock.generator import generate_mock_data
from src.mock.loader import load_mock_data
from src.domain.skills import Skill
from src.domain.vacancies import JobVacancy


def test_generator_reproducibility(tmp_path):
    file1 = str(tmp_path / "mock1.json")
    file2 = str(tmp_path / "mock2.json")

    vacs1, sks1 = generate_mock_data(output_path=file1, seed=42)
    vacs2, sks2 = generate_mock_data(output_path=file2, seed=42)

    assert len(vacs1) == 100
    assert len(sks1) == 30

    assert [v.id for v in vacs1] == [v.id for v in vacs2]
    assert [v.salary.amount for v in vacs1] == [v.salary.amount for v in vacs2]
    assert [s.embedding.vector for s in sks1] == [s.embedding.vector for s in sks2]


def test_loader_contract():
    vacancies, skills = load_mock_data("src/mock/mock_data.json")

    assert len(vacancies) == 100
    assert len(skills) == 30

    assert isinstance(vacancies[0], JobVacancy)
    assert isinstance(skills[0], Skill)

    # Check Zipf presence: Top skills like 'python' or 'sql' appear frequently
    python_count = sum(1 for v in vacancies if "python" in v.skill_ids)
    assert python_count > 10, f"Expected top skill Python to appear frequently, got {python_count}"

    # Check cold start skills like 'snowflake' or 'scala' appear rarely
    scala_count = sum(1 for v in vacancies if "scala" in v.skill_ids)
    assert scala_count < python_count, "Expected niche skill Scala to have lower frequency than Python"
