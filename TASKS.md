# Task Execution Tracking — BSTG Phase 0

## Status Overview

- [x] **Hito H0 — Domain Layer (`src/domain/`)**
  - [x] Implement `src/domain/value_objects.py` (`EmbeddingVector`, `Salary`, `UncertaintyMetrics`, `CategoryEnum`)
  - [x] Implement `src/domain/skills.py` (`Skill`)
  - [x] Implement `src/domain/vacancies.py` (`JobVacancy`)
  - [x] Implement `src/domain/graph.py` (`SkillEdge`, `SkillGraph`)
  - [x] Target Unit Tests: `tests/test_domain.py` (7/7 passed)

- [x] **Hito H1 — Synthetic Dataset & Loader (`src/mock/`)**
  - [x] Implement `src/mock/generator.py` (Zipf/Log-Normal distributions, seed=42)
  - [x] Generate `src/mock/mock_data.json` (100 vacancies, 30 skills)
  - [x] Implement `load_mock_data(filepath)` loader contract
  - [x] Target Unit Tests: `tests/test_mock_loader.py` (2/2 passed)

- [x] **Hito H2 — Pure Mathematical Engine (`src/application/math/`)**
  - [x] Implement `src/application/math/salary.py` ($\hat{m}$, $\hat{\sigma}^2_E$)
  - [x] Implement `src/application/math/probability.py` ($P$, $P_{\text{smoothed}}$, $\text{Sim}_{\text{NLP}}$, $S_{\text{híbrida}}$)
  - [x] Implement `src/application/math/roi.py` ($\Delta \hat{m}$, $S_{\text{ROI}}$)
  - [x] Implement `src/application/math/metrics.py` ($Z$, $w_{\text{costo}}$, $C$)
  - [x] Implement `src/application/math/uncertainty.py` ($\mathcal{U}_{\text{total}}$)
  - [x] Target Unit Tests: `tests/test_salary.py`, `tests/test_probability.py`, `tests/test_roi.py`, `tests/test_metrics.py` (12/12 passed)

- [x] **Hito H3 — In-Memory Graph Engine (`src/application/graph_engine.py`)**
  - [x] Implement `build_skill_graph()` with all DSM hyperparameters
  - [x] Edge pruning ($Z \ge \tau_{\text{threshold}}$) & `cold_start` tagging
  - [x] Target Unit Tests: `tests/test_graph.py` (2/2 passed)

- [x] **Hito H4 — Path Optimizer (`src/application/optimizer.py`)**
  - [x] Implement `get_next_best_steps()` returning `NextBestStepResult`
  - [x] Implement Dijkstra shortest path solver returning `LearningPathResult`
  - [x] Target Unit Tests: `tests/test_optimizer.py` (3/3 passed)

- [x] **Hito H5 — Statistical Validation & Simulation (`src/application/simulation.py`)**
  - [x] Implement Sensitivity Analysis (alpha, beta, gamma, k0, tau_threshold)
  - [x] Implement Bootstrapping (B=100) & Ablation Study (Models A, B, C, D)
  - [x] Target Integration Tests: `tests/test_simulation.py` (4/4 passed)

- [x] **Final Deliverable Report**
  - [x] Generate `documentation/Execution_and_Test_Report_v1.md`
