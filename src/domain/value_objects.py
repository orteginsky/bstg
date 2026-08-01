from enum import Enum
import math
from typing import Any
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class CategoryEnum(str, Enum):
    """Categories of tech skills."""
    PROGRAMMING_LANGUAGE = "PROGRAMMING_LANGUAGE"
    FRAMEWORK = "FRAMEWORK"
    DATABASE = "DATABASE"
    CLOUD_DEVOPS = "CLOUD_DEVOPS"
    DATA_AI = "DATA_AI"
    TOOL = "TOOL"


class EmbeddingVector(BaseModel):
    """
    Semantic embedding projection of a skill in R^d.
    Immutable value object using a tuple of floats.
    """
    model_config = ConfigDict(frozen=True)

    vector: tuple[float, ...]

    @field_validator("vector")
    @classmethod
    def validate_vector_non_empty_and_valid(cls, v: tuple[float, ...]) -> tuple[float, ...]:
        if len(v) == 0:
            raise ValueError("Embedding vector dimension d must be >= 1.")
        for val in v:
            if math.isnan(val) or math.isinf(val):
                raise ValueError("Embedding vector components must not be NaN or Inf.")
        return v

    @property
    def dimension(self) -> int:
        return len(self.vector)

    @property
    def norm_2(self) -> float:
        return math.sqrt(sum(x * x for x in self.vector))

    def dot_product(self, other: "EmbeddingVector") -> float:
        if self.dimension != other.dimension:
            raise ValueError(
                f"Vector dimension mismatch: {self.dimension} vs {other.dimension}"
            )
        return sum(a * b for a, b in zip(self.vector, other.vector))


class Salary(BaseModel):
    """
    Salary representation for job vacancies.
    """
    model_config = ConfigDict(frozen=True)

    amount: float
    currency: str = "USD"

    @field_validator("amount")
    @classmethod
    def validate_amount_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError(f"Salary amount must be strictly positive (> 0), got {v}")
        if math.isnan(v) or math.isinf(v):
            raise ValueError("Salary amount must not be NaN or Inf")
        return v

    @property
    def log_amount(self) -> float:
        return math.log(self.amount)


class UncertaintyMetrics(BaseModel):
    """
    Taxonomy of uncertainty metrics: U = <U_freq, U_sal, U_sem>.
    """
    model_config = ConfigDict(frozen=True)

    u_freq: float = Field(..., description="Epistemic / Sample frequency uncertainty in [0, 1]")
    u_sal: float = Field(..., description="Aleatoric salary dispersion variance hat_sigma_squared >= 0")
    u_sem: float = Field(..., description="Semantic distance uncertainty 1 - Sim_NLP in [0, 1]")

    @model_validator(mode="after")
    def validate_metrics(self) -> "UncertaintyMetrics":
        if not (0.0 <= self.u_freq <= 1.0 + 1e-9):
            raise ValueError(f"u_freq must be in [0, 1], got {self.u_freq}")
        if self.u_sal < 0.0:
            raise ValueError(f"u_sal variance must be >= 0, got {self.u_sal}")
        if not (-1e-9 <= self.u_sem <= 1.0 + 1e-9):
            raise ValueError(f"u_sem must be in [0, 1], got {self.u_sem}")
        return self
