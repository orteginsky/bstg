from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator
from src.domain.value_objects import Salary


class JobVacancy(BaseModel):
    """
    Job vacancy entity in the domain (t in T_p).
    Immutable model with non-empty skill_ids set.
    """
    model_config = ConfigDict(frozen=True)

    id: str = Field(..., description="Vacancy unique identifier")
    title: str = Field(..., description="Job position title")
    company: str = Field(..., description="Hiring company name")
    salary: Salary = Field(..., description="Compensation details")
    skill_ids: frozenset[str] = Field(..., description="Set of required skill IDs x(t)")
    location: str = Field(default="Remote", description="Job location")
    experience_level: str = Field(default="Mid", description="Seniority level")
    posted_date: datetime = Field(default_factory=datetime.now, description="Publication timestamp")

    @field_validator("skill_ids")
    @classmethod
    def validate_non_empty_skills(cls, v: frozenset[str]) -> frozenset[str]:
        if len(v) == 0:
            raise ValueError("Job vacancy skill_ids x(t) cannot be an empty set.")
        return v
