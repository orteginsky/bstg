from pydantic import BaseModel, ConfigDict, Field, model_validator
from src.domain.skills import Skill
from src.domain.value_objects import UncertaintyMetrics


class SkillEdge(BaseModel):
    """
    Directed weighted transition edge e = (h_A -> h_B) in E.
    Immutable value object representing statistical evidence of transition feasibility.
    """
    model_config = ConfigDict(frozen=True)

    source_id: str = Field(..., description="Source skill ID (h_A)")
    target_id: str = Field(..., description="Target skill ID (h_B)")
    p_conditional: float = Field(..., description="Raw conditional probability P(h_B | h_A)")
    p_smoothed: float = Field(..., description="Laplace smoothed probability P_smoothed(h_B | h_A)")
    sim_nlp: float = Field(..., description="NLP semantic cosine similarity in [0, 1]")
    s_hybrid: float = Field(..., description="Hybrid transition score combining empirical and NLP")
    delta_m_hat: float = Field(..., description="Expected logarithmic salary increase")
    s_roi: float = Field(..., description="Sigmoidal ROI factor in (0, 1)")
    score_z: float = Field(..., description="Multivariable Score Z(h_A -> h_B) in (0, 1)")
    transition_cost: float = Field(..., description="Additive cost w_cost = -ln(Z) > 0")
    confidence: float = Field(..., description="Quantitative edge confidence C(h_A -> h_B) in (0, 1]")
    uncertainty: UncertaintyMetrics = Field(..., description="Tripartite uncertainty decomposition")
    sample_size: int = Field(..., description="Sample size |f(h_A)|")
    cold_start: bool = Field(..., description="Flag indicating if sample size |f(h_A)| < k_0")

    @model_validator(mode="after")
    def validate_edge(self) -> "SkillEdge":
        if self.source_id == self.target_id:
            raise ValueError(f"Self-loops are forbidden in SkillEdge: source_id == target_id == '{self.source_id}'")
        if not (0.0 < self.score_z < 1.0):
            raise ValueError(f"Score Z must be strictly bounded in (0, 1), got {self.score_z}")
        if self.transition_cost <= 0.0:
            raise ValueError(f"Transition cost w_cost must be strictly positive (> 0), got {self.transition_cost}")
        return self


class SkillGraph(BaseModel):
    """
    Domain aggregate representing G_BSTG = (V, E, W_Z, C).
    Immutable model.
    """
    model_config = ConfigDict(frozen=True)

    nodes: dict[str, Skill] = Field(..., description="Mapping of skill_id -> Skill")
    edges: dict[tuple[str, str], SkillEdge] = Field(..., description="Mapping of (source_id, target_id) -> SkillEdge")
    total_vacancies_analyzed: int = Field(..., description="Total vacancies N = |T_p|")
    global_median_salary: float = Field(..., description="Global market median salary s_tilde")

    def get_node(self, skill_id: str) -> Skill:
        """Fetch node by skill ID."""
        if skill_id not in self.nodes:
            raise KeyError(f"Skill '{skill_id}' does not exist in graph nodes.")
        return self.nodes[skill_id]

    def get_out_edges(self, source_id: str) -> list[SkillEdge]:
        """Fetch all outgoing directed edges from source_id."""
        return [edge for (src, _), edge in self.edges.items() if src == source_id]

    def get_in_edges(self, target_id: str) -> list[SkillEdge]:
        """Fetch all incoming directed edges to target_id."""
        return [edge for (_, tgt), edge in self.edges.items() if tgt == target_id]

    def get_edge(self, source_id: str, target_id: str) -> SkillEdge | None:
        """Fetch directed edge between source_id and target_id if present."""
        return self.edges.get((source_id, target_id))
