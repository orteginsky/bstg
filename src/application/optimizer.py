import heapq
import math
from pydantic import BaseModel, ConfigDict, Field

from src.domain.graph import SkillEdge, SkillGraph


class PathStep(BaseModel):
    """Single step in an optimal learning trajectory."""
    model_config = ConfigDict(frozen=True)

    step_number: int = Field(..., description="Chronological step index starting at 0")
    skill_id: str = Field(..., description="Skill ID at this step")
    skill_name: str = Field(..., description="Human readable skill name")
    edge_taken: SkillEdge | None = Field(default=None, description="Edge taken to reach this step (None for step 0)")


class LearningPathResult(BaseModel):
    """Result object for shortest-path route optimization."""
    model_config = ConfigDict(frozen=True)

    source_skill_id: str = Field(..., description="Origin skill ID")
    target_skill_id: str = Field(..., description="Destination target skill ID")
    steps: list[PathStep] = Field(..., description="Ordered list of steps from origin to destination")
    total_accumulated_score_z: float = Field(..., description="Composite product score: prod(Z_i)")
    total_accumulated_cost: float = Field(..., description="Additive cost sum: sum(-ln(Z_i))")
    total_expected_salary_delta: float = Field(..., description="Sum of expected salary deltas sum(delta_m_hat_i)")
    average_confidence: float = Field(..., description="Average edge confidence along the path")
    contains_cold_start_nodes: bool = Field(..., description="Flag indicating if any transition used sparse data")


class NextBestStepResult(BaseModel):
    """Result object for immediate local horizon recommendations (1-step)."""
    model_config = ConfigDict(frozen=True)

    target_id: str = Field(..., description="Recommended successor skill ID")
    target_name: str = Field(..., description="Recommended successor skill name")
    score_z: float = Field(..., description="Multivariable Score Z")
    expected_salary_delta: float = Field(..., description="Expected logarithmic salary delta")
    confidence: float = Field(..., description="Quantitative edge confidence C")
    s_roi: float = Field(..., description="Sigmoidal ROI factor S_ROI")
    is_cold_start: bool = Field(..., description="Cold start flag (|f(h_A)| < k_0)")


def get_next_best_steps(
    graph: SkillGraph, source_skill_id: str, top_k: int = 5
) -> list[NextBestStepResult]:
    """
    Returns the top K immediate outgoing skill transitions sorted by Score Z.
    """
    out_edges = graph.get_out_edges(source_skill_id)
    sorted_edges = sorted(out_edges, key=lambda e: e.score_z, reverse=True)

    results: list[NextBestStepResult] = []
    for edge in sorted_edges[:top_k]:
        target_node = graph.get_node(edge.target_id)
        results.append(
            NextBestStepResult(
                target_id=edge.target_id,
                target_name=target_node.name,
                score_z=edge.score_z,
                expected_salary_delta=edge.delta_m_hat,
                confidence=edge.confidence,
                s_roi=edge.s_roi,
                is_cold_start=edge.cold_start,
            )
        )
    return results


def find_optimal_path(
    graph: SkillGraph, source_skill_id: str, target_skill_id: str
) -> LearningPathResult | None:
    """
    Solves for the optimal learning path using Dijkstra's algorithm over additive costs w_cost = -ln(Z).
    Guarantees mathematical equivalence sum(-ln Z_i) = -ln(prod Z_i).
    """
    if source_skill_id not in graph.nodes or target_skill_id not in graph.nodes:
        return None

    if source_skill_id == target_skill_id:
        src_node = graph.get_node(source_skill_id)
        step_0 = PathStep(step_number=0, skill_id=source_skill_id, skill_name=src_node.name, edge_taken=None)
        return LearningPathResult(
            source_skill_id=source_skill_id,
            target_skill_id=target_skill_id,
            steps=[step_0],
            total_accumulated_score_z=1.0,
            total_accumulated_cost=0.0,
            total_expected_salary_delta=0.0,
            average_confidence=1.0,
            contains_cold_start_nodes=False,
        )

    # Dijkstra priority queue: (cumulative_cost, current_node_id)
    distances: dict[str, float] = {node_id: float("inf") for node_id in graph.nodes}
    distances[source_skill_id] = 0.0

    parents: dict[str, tuple[str, SkillEdge]] = {}
    pq: list[tuple[float, str]] = [(0.0, source_skill_id)]

    visited: set[str] = set()

    while pq:
        current_cost, u = heapq.heappop(pq)

        if u == target_skill_id:
            break

        if u in visited:
            continue
        visited.add(u)

        for edge in graph.get_out_edges(u):
            v = edge.target_id
            new_cost = current_cost + edge.transition_cost

            if new_cost < distances[v]:
                distances[v] = new_cost
                parents[v] = (u, edge)
                heapq.heappush(pq, (new_cost, v))

    if distances[target_skill_id] == float("inf"):
        return None  # Unreachable

    # Reconstruct path backwards
    path_edges: list[SkillEdge] = []
    curr = target_skill_id
    while curr in parents:
        prev_node, edge_taken = parents[curr]
        path_edges.append(edge_taken)
        curr = prev_node

    path_edges.reverse()

    # Build PathStep sequence
    steps: list[PathStep] = []
    src_node = graph.get_node(source_skill_id)
    steps.append(PathStep(step_number=0, skill_id=source_skill_id, skill_name=src_node.name, edge_taken=None))

    total_cost = 0.0
    accumulated_log_z = 0.0
    total_salary_delta = 0.0
    confidences: list[float] = []
    has_cold_start = False

    for idx, edge in enumerate(path_edges, start=1):
        target_node = graph.get_node(edge.target_id)
        steps.append(PathStep(step_number=idx, skill_id=edge.target_id, skill_name=target_node.name, edge_taken=edge))
        
        total_cost += edge.transition_cost
        accumulated_log_z += math.log(edge.score_z)
        total_salary_delta += edge.delta_m_hat
        confidences.append(edge.confidence)
        if edge.cold_start:
            has_cold_start = True

    total_z_product = math.exp(accumulated_log_z)
    avg_confidence = sum(confidences) / len(confidences) if confidences else 1.0

    return LearningPathResult(
        source_skill_id=source_skill_id,
        target_skill_id=target_skill_id,
        steps=steps,
        total_accumulated_score_z=total_z_product,
        total_accumulated_cost=total_cost,
        total_expected_salary_delta=total_salary_delta,
        average_confidence=avg_confidence,
        contains_cold_start_nodes=has_cold_start,
    )
