from typing import Any
from pydantic import BaseModel, ConfigDict, Field
from src.domain.value_objects import CategoryEnum, EmbeddingVector


class Skill(BaseModel):
    """
    Skill entity in the domain (h in H_p).
    Immutable model.
    """
    model_config = ConfigDict(frozen=True)

    id: str = Field(..., description="Unique skill slug ID (e.g. 'python')")
    name: str = Field(..., description="Human readable name")
    category: CategoryEnum = Field(..., description="Skill category")
    embedding: EmbeddingVector = Field(..., description="NLP embedding vector")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Additional skill metadata")
