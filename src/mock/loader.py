from datetime import datetime
import json
import os

from src.domain.value_objects import CategoryEnum, EmbeddingVector, Salary
from src.domain.skills import Skill
from src.domain.vacancies import JobVacancy
from src.mock.generator import generate_mock_data


def load_mock_data(
    filepath: str = "src/mock/mock_data.json",
) -> tuple[list[JobVacancy], list[Skill]]:
    """
    Public contract to load and deserialize the synthetic mock dataset.
    If the file does not exist, it automatically triggers deterministic dataset generation.
    """
    if not os.path.exists(filepath):
        return generate_mock_data(output_path=filepath, seed=42)

    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    skills: list[Skill] = []
    for s_dict in data["skills"]:
        emb = EmbeddingVector(vector=tuple(s_dict["embedding"]))
        skill = Skill(
            id=s_dict["id"],
            name=s_dict["name"],
            category=CategoryEnum(s_dict["category"]),
            embedding=emb,
        )
        skills.append(skill)

    vacancies: list[JobVacancy] = []
    for v_dict in data["vacancies"]:
        sal = Salary(
            amount=float(v_dict["salary"]["amount"]),
            currency=v_dict["salary"].get("currency", "USD"),
        )
        posted_dt = (
            datetime.fromisoformat(v_dict["posted_date"])
            if "posted_date" in v_dict
            else datetime.now()
        )
        vacancy = JobVacancy(
            id=v_dict["id"],
            title=v_dict["title"],
            company=v_dict["company"],
            salary=sal,
            skill_ids=frozenset(v_dict["skill_ids"]),
            location=v_dict.get("location", "Remote"),
            experience_level=v_dict.get("experience_level", "Mid"),
            posted_date=posted_dt,
        )
        vacancies.append(vacancy)

    return vacancies, skills
