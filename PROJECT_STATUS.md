# Project Status Checkpoint — BSTG

> **Authoritative Canonical Project Memory & Onboarding Document for AI Agents**  
> **Repository:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
> **Last Audit Date:** July 31, 2026  
> **Status:** Phase 0 Completed (100% Verified & Tested)  
> **Single Source of Truth (Math):** [DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md)  
> **Single Source of Truth (Rules & Architecture):** [AGENTS.md](file:///home/ortega/Documentos/bstg/AGENTS.md) & [DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md)

---

# 1 Executive Summary

The **Bayesian Skill Transition Graph (BSTG)** is a research-grade probabilistic recommendation engine designed to model the technology labor market as a directed skill transition graph ($\mathcal{G}_{\text{BSTG}}$). Unlike standard job portals that only provide static vacancy matching or symmetric skill similarity (e.g. Jaccard / Cosine), BSTG formulates career progression as a directed, multi-objective graph optimization problem. It calculates the **Next Best Skill** and computes optimal multi-step learning trajectories that maximize expected economic return (salary growth) while preserving technical transition feasibility and accounting for sample uncertainty.

Mathematically, the system integrates Bayesian empirical salary shrinkage ($\hat{m}$), posterior combined variance ($\hat{\sigma}^2_E$), Laplace-smoothed directed conditional transition probabilities ($P_{\text{smoothed}}$), NLP embedding-based semantic similarity ($\text{Sim}_{\text{NLP}}$), a hybrid dynamic evidence weight ($S_{\text{híbrida}}$), sigmoidal ROI factors ($S_{\text{ROI}}$), directed multivariable transition scores ($Z \in (0, 1)$), quantitative edge confidence metrics ($C \in (0, 1]$), and a formal additive log-cost transformation ($w_{\text{costo}} = -\ln Z$) enabling exact Dijkstra shortest-path pathfinding.

As of July 31, 2026, **Phase 0 (Local Simulation & Mathematical Engine)** is **100% complete and fully verified**. The domain layer is 100% decoupled from ORM/database dependencies, built with immutable Pydantic v2 entities. All 30 unit and integration tests across 9 test files execute deterministically with 100% pass rate in Python 3.13.5 (`.venv`). The full statistical validation suite—comprising parameter sensitivity sweeps, $B=100$ Monte Carlo bootstrap resamples, and 4-model ablation studies—has been executed and documented.

The overall repository maturity is **Phase 0 Production-Ready**. The mathematical core is complete, freeze-approved, and mathematically traceable. The repository is ready to transition to **Phase 1 (Directed Web Crawler)**.

---

# 2 Current Development Phase

* **Current Phase:** Phase 0 — Local Simulation
* **Current Milestone:** [H5 — Statistical Validation & Simulation](file:///home/ortega/Documentos/bstg/documentation/H5_STATISTICAL_VALIDATION.md) (Completed)
* **Last Completed Milestone:** Hito H5 (Statistical Validation & Simulation, audited and documented in [Execution_and_Test_Report_v1.md](file:///home/ortega/Documentos/bstg/documentation/Execution_and_Test_Report_v1.md) and [Complete_Specification_Conformance_Audit.md](file:///home/ortega/Documentos/bstg/documentation/Complete_Specification_Conformance_Audit.md))
* **Next Recommended Milestone:** **Phase 1 — Directed Web Crawler (Playwright Integration)**

---

# 3 Repository Status

| Folder Path | Purpose | Implementation Status | Completion % (Phase Scope) |
| :--- | :--- | :--- | :---: |
| `/` (Root) | Core project rules ([AGENTS.md](file:///home/ortega/Documentos/bstg/AGENTS.md)), architecture decisions ([DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md)), README, task tracking ([TASKS.md](file:///home/ortega/Documentos/bstg/TASKS.md)), and dependencies ([requirements.txt](file:///home/ortega/Documentos/bstg/requirements.txt)). | Complete for Phase 0. | 100% |
| `documentation/` | Mathematical specification ([DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md)), milestone design docs (H0–H5), conformance audits, execution reports, and PostgreSQL setup guide. | Complete & Frozen for Phase 0. | 100% |
| `src/domain/` | Pure Domain entities ([Skill](file:///home/ortega/Documentos/bstg/src/domain/skills.py), [JobVacancy](file:///home/ortega/Documentos/bstg/src/domain/vacancies.py)), aggregate ([SkillGraph](file:///home/ortega/Documentos/bstg/src/domain/graph.py)), edge ([SkillEdge](file:///home/ortega/Documentos/bstg/src/domain/graph.py)), and value objects ([Salary](file:///home/ortega/Documentos/bstg/src/domain/value_objects.py), [EmbeddingVector](file:///home/ortega/Documentos/bstg/src/domain/value_objects.py), [UncertaintyMetrics](file:///home/ortega/Documentos/bstg/src/domain/value_objects.py)). | Complete, Pure, & Immutable. | 100% |
| `src/application/` | Pure mathematical estimators ([math/](file:///home/ortega/Documentos/bstg/src/application/math/)), in-memory graph builder ([graph_engine.py](file:///home/ortega/Documentos/bstg/src/application/graph_engine.py)), path optimizer ([optimizer.py](file:///home/ortega/Documentos/bstg/src/application/optimizer.py)), and simulation engine ([simulation.py](file:///home/ortega/Documentos/bstg/src/application/simulation.py)). | Complete, Tested, & Deterministic. | 100% |
| `src/mock/` | Synthetic dataset generator ([generator.py](file:///home/ortega/Documentos/bstg/src/mock/generator.py)), mock JSON data (`mock_data.json`), and public loader contract ([loader.py](file:///home/ortega/Documentos/bstg/src/mock/loader.py)). | Complete & Reproducible (`seed=42`). | 100% |
| `tests/` | 9 automated test suites testing domain invariants, loaders, pure math, graph construction, Dijkstra optimization, sensitivity analysis, bootstrapping, and ablation models. | Complete (30/30 tests passing). | 100% |

---

# 4 Milestone Progress

| Milestone | Description | Status | Evidence |
| :--- | :--- | :---: | :--- |
| **H0** | **Domain Layer & Value Objects:** Definition of `Skill`, `JobVacancy`, `SkillEdge`, `SkillGraph`, and Value Objects (`EmbeddingVector`, `Salary`, `UncertaintyMetrics`) with strict domain/ORM decoupling. | **COMPLETE** | [src/domain/](file:///home/ortega/Documentos/bstg/src/domain/), [tests/test_domain.py](file:///home/ortega/Documentos/bstg/tests/test_domain.py), [H0_DOMAIN_DESIGN.md](file:///home/ortega/Documentos/bstg/documentation/H0_DOMAIN_DESIGN.md), [H0_Domain_ORM_Decoupling_Audit_Report.md](file:///home/ortega/Documentos/bstg/documentation/H0_Domain_ORM_Decoupling_Audit_Report.md) |
| **H1** | **Synthetic Dataset & Loader:** Zipfian/Log-Normal generator with fixed seed 42 (100 vacancies, 30 skills) and public deserializer `load_mock_data()`. | **COMPLETE** | [src/mock/generator.py](file:///home/ortega/Documentos/bstg/src/mock/generator.py), [src/mock/loader.py](file:///home/ortega/Documentos/bstg/src/mock/loader.py), [tests/test_mock_loader.py](file:///home/ortega/Documentos/bstg/tests/test_mock_loader.py), [H1_SYNTHETIC_DATASET.md](file:///home/ortega/Documentos/bstg/documentation/H1_SYNTHETIC_DATASET.md) |
| **H2** | **Pure Mathematical Engine:** Implementation of $\hat{m}, \hat{\sigma}^2_E, P(h_B \mid h_A), P_{\text{smoothed}}, \text{Sim}_{\text{NLP}}, S_{\text{híbrida}}, \Delta \hat{m}, S_{\text{ROI}}, Z, w_{\text{costo}}, C, \mathcal{U}$. | **COMPLETE** | [src/application/math/](file:///home/ortega/Documentos/bstg/src/application/math/), [tests/test_salary.py](file:///home/ortega/Documentos/bstg/tests/test_salary.py), [test_probability.py](file:///home/ortega/Documentos/bstg/tests/test_probability.py), [test_roi.py](file:///home/ortega/Documentos/bstg/tests/test_roi.py), [test_metrics.py](file:///home/ortega/Documentos/bstg/tests/test_metrics.py), [H2_MATHEMATICAL_ENGINE.md](file:///home/ortega/Documentos/bstg/documentation/H2_MATHEMATICAL_ENGINE.md) |
| **H3** | **In-Memory Graph Engine:** In-memory graph builder `build_skill_graph()` with co-occurrence indexation $f(h_i)$, pruning threshold $\tau_{\text{threshold}}$, and `cold_start` tagging. | **COMPLETE** | [src/application/graph_engine.py](file:///home/ortega/Documentos/bstg/src/application/graph_engine.py), [tests/test_graph.py](file:///home/ortega/Documentos/bstg/tests/test_graph.py), [H3_GRAPH_ENGINE.md](file:///home/ortega/Documentos/bstg/documentation/H3_GRAPH_ENGINE.md) |
| **H4** | **Path Optimizer:** Single-step local recommendation `get_next_best_steps()` and Dijkstra DAG solver `find_optimal_path()` returning immutable DTOs (`LearningPathResult`, `NextBestStepResult`). | **COMPLETE** | [src/application/optimizer.py](file:///home/ortega/Documentos/bstg/src/application/optimizer.py), [tests/test_optimizer.py](file:///home/ortega/Documentos/bstg/tests/test_optimizer.py), [H4_PATH_OPTIMIZER.md](file:///home/ortega/Documentos/bstg/documentation/H4_PATH_OPTIMIZER.md) |
| **H5** | **Statistical Validation & Simulation:** Parameter sensitivity sweeps ($\alpha, \beta, \gamma, k_0, \tau$), $B=100$ Monte Carlo bootstrapping, and Ablation Study across Models A–D. | **COMPLETE** | [src/application/simulation.py](file:///home/ortega/Documentos/bstg/src/application/simulation.py), [tests/test_simulation.py](file:///home/ortega/Documentos/bstg/tests/test_simulation.py), [H5_STATISTICAL_VALIDATION.md](file:///home/ortega/Documentos/bstg/documentation/H5_STATISTICAL_VALIDATION.md), [Execution_and_Test_Report_v1.md](file:///home/ortega/Documentos/bstg/documentation/Execution_and_Test_Report_v1.md) |

---

# 5 Architecture Status

| Architectural Component | Status | Description & Layer Location |
| :--- | :---: | :--- |
| **Clean Architecture** | **Implemented** | Strict dependency direction enforced: Infrastructure $\to$ Adapters $\to$ Application $\to$ Domain. Zero backward dependencies. |
| **Domain-Driven Design (DDD)** | **Implemented** | Immutable Entities (`Skill`, `JobVacancy`), Value Objects (`Salary`, `EmbeddingVector`, `UncertaintyMetrics`), and Domain Aggregates (`SkillGraph`, `SkillEdge`). |
| **Pure Domain Layer** | **Implemented** | `src/domain/` is 100% infrastructure-free, framework-free, and ORM-free. Models use Pydantic v2 `ConfigDict(frozen=True)` and native `frozenset[str]`. |
| **Application Layer** | **Implemented** | Pure mathematical estimators in `src/application/math/`, graph builder in `graph_engine.py`, Dijkstra pathfinding in `optimizer.py`, and simulation engine in `simulation.py`. |
| **Adapters Layer** | **Planned** | Reserved for future Playwright web scraping adapters (`src/adapters/crawler/`) and database repository implementations (`src/adapters/repositories/`). |
| **Infrastructure Layer** | **Planned** | Reserved for future FastAPI dependency injection, database pooling, and configuration management (`src/infrastructure/`). |
| **Persistence (SQLAlchemy / PostgreSQL)** | **Not Started** | Prohibited in Phase 0. Schema DDL guide drafted in [PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md](file:///home/ortega/Documentos/bstg/documentation/PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md) for Phase 2. |
| **Directed Web Crawler (Playwright)** | **Not Started** | Prohibited in Phase 0. Target for Phase 1 implementation. |
| **NLP Embeddings Pipeline** | **Implemented (In-Memory Mock)** | Vector operations (L2 norm, dot product, bounded cosine similarity) implemented in `EmbeddingVector` and `generator.py`. Live NLP transformer model planned for Phase 1. |
| **Graph Engine** | **Implemented** | `build_skill_graph()` constructs $\mathcal{G}_{\text{BSTG}}$ in memory with pruning by $\tau_{\text{threshold}}$ and `cold_start` tagging. |
| **Recommendation Engine** | **Implemented** | Dijkstra shortest-path pathfinding over $w_{\text{costo}} = -\ln Z$ and local horizon ranking (`get_next_best_steps`). |

---

# 6 Mathematical Implementation Status

Every mathematical component defined in [DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md) has been audited for implementation, documentation, and automated test coverage:

| Mathematical Topic | Implemented | Documented | Tested | Location & Code Symbol |
| :--- | :---: | :---: | :---: | :--- |
| **DSM Specification (v1.1.0-Fase0)** | Yes | Yes | Yes | [DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md) |
| **Log Salary Prior ($\mu_0 = \ln(\tilde{s}_{T_p})$)** | Yes | Yes | Yes | `salary.py:calculate_m_hat` |
| **Bayesian Log Salary Estimator ($\hat{m}(E, k)$)** | Yes | Yes | Yes | `salary.py:calculate_m_hat` |
| **Sample Log Variance ($v(E)$)** | Yes | Yes | Yes | `salary.py:calculate_sigma_hat_squared` |
| **Piecewise Posterior Variance ($\hat{\sigma}^2_E$)** | Yes | Yes | Yes | `salary.py:calculate_sigma_hat_squared` |
| **Directed Conditional Probability ($P(h_B \mid h_A)$)** | Yes | Yes | Yes | `probability.py:calculate_p_conditional` |
| **Laplace Smoothed Probability ($P_{\text{smoothed}}$)** | Yes | Yes | Yes | `probability.py:calculate_p_smoothed` |
| **Bounded Cosine Similarity ($\text{Sim}_{\text{NLP}}$)** | Yes | Yes | Yes | `probability.py:calculate_cosine_similarity` |
| **Evidence Weight & Hybrid Score ($S_{\text{híbrida}}$)** | Yes | Yes | Yes | `probability.py:calculate_s_hybrid` |
| **Expected Log Salary Delta ($\Delta \hat{m}$)** | Yes | Yes | Yes | `roi.py:calculate_delta_m_hat` |
| **Sigmoidal ROI Factor ($S_{\text{ROI}}(\gamma)$)** | Yes | Yes | Yes | `roi.py:calculate_s_roi` |
| **Directed Multivariable Score ($Z(\alpha, \beta)$)** | Yes | Yes | Yes | `metrics.py:calculate_score_z` |
| **Additive Transition Cost ($w_{\text{costo}} = -\ln Z$)** | Yes | Yes | Yes | `metrics.py:calculate_transition_cost` |
| **Edge Confidence Metric ($C(h_A \to h_B)$)** | Yes | Yes | Yes | `metrics.py:calculate_edge_confidence` |
| **Tripartite Uncertainty Decomposition ($\mathcal{U}$)** | Yes | Yes | Yes | `uncertainty.py:build_uncertainty_metrics` |
| **Graph Construction & Edge Pruning ($\tau_{\text{threshold}}$)** | Yes | Yes | Yes | `graph_engine.py:build_skill_graph` |
| **Dijkstra Shortest Path Optimization ($C^*$)** | Yes | Yes | Yes | `optimizer.py:find_optimal_path` |
| **Local Horizon Recommendation (`get_next_best_steps`)** | Yes | Yes | Yes | `optimizer.py:get_next_best_steps` |
| **Topological Sensitivity Analysis** | Yes | Yes | Yes | `simulation.py:run_sensitivity_analysis` |
| **Monte Carlo Bootstrapping ($B=100$)** | Yes | Yes | Yes | `simulation.py:run_bootstrapping` |
| **Ablation Study (Models A, B, C, D)** | Yes | Yes | Yes | `simulation.py:run_ablation_study` |

---

# 7 Testing Status

* **Total Test Files:** 9 test files in `tests/`
* **Total Executed Tests:** 30 unit and integration tests
* **Test Pass Rate:** **100% (30/30 passed)**
* **Python Environment:** Python 3.13.5 (`.venv`)
* **Determinism & Seed Policy:** 100% deterministic. All stochastic operations rely strictly on `seed=42` (`generator.py`, `simulation.py`).
* **Estimated Mathematical Test Coverage:** **100%**

### Summary of Test Files:

1. [tests/test_domain.py](file:///home/ortega/Documentos/bstg/tests/test_domain.py) (7 tests): Validates embedding norms/dot products, salary positivity, uncertainty taxonomy, entity immutability, `JobVacancy` set constraints, self-loop rejection, and `SkillGraph` queries.
2. [tests/test_mock_loader.py](file:///home/ortega/Documentos/bstg/tests/test_mock_loader.py) (2 tests): Verifies generator reproducibility under `seed=42`, Pydantic deserialization contract, and Zipf frequency distribution.
3. [tests/test_salary.py](file:///home/ortega/Documentos/bstg/tests/test_salary.py) (4 tests): Tests $\hat{m}$ log prior fallback when $|E|=0$, empirical shrinkage towards prior, and $\hat{\sigma}^2_E$ fallback to global variance when $|E| \le 1$.
4. [tests/test_probability.py](file:///home/ortega/Documentos/bstg/tests/test_probability.py) (4 tests): Tests $P(h_B \mid h_A)$, Laplace smoothing bounds, cosine similarity mapping $[-1, 1] \to [0, 1]$, and $S_{\text{híbrida}}$ asymptotic convergence.
5. [tests/test_roi.py](file:///home/ortega/Documentos/bstg/tests/test_roi.py) (2 tests): Tests log salary delta $\Delta \hat{m}$, $S_{\text{ROI}}$ symmetry at $\Delta \hat{m}=0 \implies 0.5$, and strict monotonicity.
6. [tests/test_metrics.py](file:///home/ortega/Documentos/bstg/tests/test_metrics.py) (2 tests): Tests multivariable score $Z \in (0, 1)$, additive cost $w_{\text{costo}} = -\ln Z > 0$, and edge confidence $C \in (0, 1]$.
7. [tests/test_graph.py](file:///home/ortega/Documentos/bstg/tests/test_graph.py) (2 tests): Tests full graph construction on 100 vacancies & 30 skills, directed asymmetry $Z(A \to B) \neq Z(B \to A)$, and `cold_start` tagging.
8. [tests/test_optimizer.py](file:///home/ortega/Documentos/bstg/tests/test_optimizer.py) (3 tests): Tests `get_next_best_steps` ranking, Dijkstra pathfinding mathematical equivalence ($\sum -\ln Z_i = -\ln \prod Z_i$), and unreachable node handling.
9. [tests/test_simulation.py](file:///home/ortega/Documentos/bstg/tests/test_simulation.py) (4 tests): Tests parameter sensitivity sweeps, $B=100$ bootstrap statistical reproducibility, Ablation models A–D ranking analysis, and the end-to-end integration suite.

* **Known Missing Tests:** None for Phase 0 math engine. Integration tests for Playwright crawler (Phase 1) and PostgreSQL persistence (Phase 2) will be created when those phases begin.

---

# 8 Architectural Decisions (ADR Summary)

Below is a concise summary of all Architectural Decision Records logged in [DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md):

* **ADR-001: Directed Conditional Probability vs Jaccard Similarity**  
  Rejects traditional symmetric similarity metrics (Jaccard, Cosine) for skill transitions in favor of directed conditional probabilities $P(h_B \mid h_A) = \frac{|f(h_A) \cap f(h_B)|}{|f(h_A)|}$, regularized by Laplace smoothing and combined with NLP semantic proximity. This guarantees that transition scores are inherently directed ($Z(h_A \to h_B) \neq Z(h_B \to h_A)$), capturing real labor market progression dynamics.

* **ADR-002: Bayesian Empirical Shrinkage vs Arithmetic Mean Salary**  
  Rejects raw mean salaries due to high sensitivity to small sample noise ($|E| < k$). Adopts Bayesian empirical shrinkage estimators for log salary expectations $\hat{m}(E, k)$ and posterior combined variance $\hat{\sigma}^2_E$. When sample size is zero ($|E|=0$), $\hat{m}$ smoothly evaluates to the global log salary prior $\mu_0 = \ln(\tilde{s}_{T_p})$ and $\hat{\sigma}^2_E$ to global market variance $\sigma^2_{T_p}$.

* **ADR-003: Pure Math Engine Isolation from Infrastructure**  
  Mandates that all domain entities (`src/domain/`) and application mathematical modules (`src/application/math/`, `graph_engine.py`, `optimizer.py`) remain pure functions with zero I/O, zero side effects, and zero framework dependencies (no SQLAlchemy, FastAPI, Playwright, or external DB libraries). Relies exclusively on Python's standard library (`math`, `heapq`, `typing`) and immutable Pydantic v2 models, guaranteeing 100% deterministic test execution and high computational performance.

* **ADR-004: Decoupling Domain Models from ORM Persistence Schemas**  
  Strictly separates domain entities from relational database ORM models. Domain models under `src/domain/` represent pure mathematical abstractions ($h \in H_p$, $t \in T_p$, $e \in E$, $\mathcal{G}_{\text{BSTG}}$) using domain-native types (`EmbeddingVector`, `Salary`, `frozenset[str]`, `UncertaintyMetrics`). They contain zero ORM annotations, foreign keys, or database column decorators. Future infrastructure layers (Phase 2) will introduce separate ORM models and explicit Mapper patterns to translate between PostgreSQL records and Domain Entities.

---

# 9 Important Invariants

Future AI agents working on this codebase **MUST strictly preserve** the following architectural and mathematical invariants derived across [AGENTS.md](file:///home/ortega/Documentos/bstg/AGENTS.md), [DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md), and [DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md):

1. **Clean Architecture Dependency Direction:** Dependencies strictly point inward (`Infrastructure` $\to$ `Adapters` $\to$ `Application` $\to$ `Domain`). Business logic MUST NOT exist outside `application/` or `domain/`.
2. **Mathematical Single Source of Truth:** `docs/DSM.md` (or `documentation/DSM.md`) is the absolute mathematical source of truth. If implementation and documentation disagree, **DSM always wins**. Formulas must never be simplified or re-interpreted.
3. **Domain & Math Purity (Zero I/O):** `src/domain/` and `src/application/math/` MUST remain pure in-memory Python code with zero I/O, zero database drivers, and zero web framework imports.
4. **Domain Immutability:** Domain entities and Value Objects MUST use Pydantic v2 with `ConfigDict(frozen=True)` and remain immutable after construction.
5. **Skill Set Semantics (`frozenset`):** Skill collections in domain entities MUST use `frozenset[str]` instead of `list[str]` to preserve set algebra operations ($f(S) = \bigcap_{h \in S} f(h)$).
6. **Domain Model Independence from ORM Schemas:** Domain models are NOT ORM models (ADR-004). Never add SQL decorators, primary key column annotations, or database session state to domain models.
7. **No Self-Loops in Skill Graph:** Self-loops are strictly forbidden in `SkillEdge` ($h_A \neq h_B$).
8. **Strict Metric Bounding & Positive Costs:** Transition scores $Z$ must be strictly bounded in $(0, 1)$, and additive transition costs $w_{\text{costo}} = -\ln Z$ must be strictly positive ($> 0$).
9. **Zero-Sample Boundary Fallbacks:**
   * If sample size $|E| = 0$, $\hat{m}(E, k)$ MUST fall back to the global log salary prior $\mu_0 = \ln(\tilde{s}_{T_p})$.
   * If sample size $|E| \le 1$, posterior combined variance $\hat{\sigma}^2_E$ MUST fall back to the global market variance $\sigma^2_{T_p}$.
10. **Hyperparameter Integrity:** All 10 global hyperparameters ($\alpha, \beta, \gamma, k, k_v, \epsilon, k_0, k_c, \mu_{\sigma}, \tau_{\text{threshold}}$) defined in DSM §9 must propagate explicitly without silent hardcoding or parameter drift.
11. **Deterministic Scientific Reproducibility:** All stochastic procedures (mock data generation, bootstrapping resamples, simulations) MUST accept and fix the random seed (`seed=42`).

---

# 10 Remaining Roadmap

The remaining development phases of the BSTG project are structured sequentially according to [README.md](file:///home/ortega/Documentos/bstg/README.md) and project planning:

### Phase 1 — Directed Web Crawler (Next Milestone)
* **Goal:** Build an automated data ingestion pipeline to scrape real tech job postings from market platforms (e.g. OCC, LinkedIn).
* **Components:** Playwright crawler engine, HTML parsers, data cleaning/normalization pipeline, NLP skill entity extractor, and embedding generator.
* **Dependencies:** `playwright`, `beautifulsoup4` / `lxml`, NLP transformer / embedding model.

### Phase 2 — Persistence Layer & Database Adapters
* **Goal:** Implement persistent storage for raw vacancies, processed skills, and graph snapshots.
* **Components:** PostgreSQL database setup (using schema defined in [PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md](file:///home/ortega/Documentos/bstg/documentation/PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md)), SQLAlchemy ORM models, Repository Pattern implementations (`src/adapters/repositories/`), explicit Domain-to-ORM Mappers, and migration scripts (Alembic).
* **Dependencies:** `sqlalchemy`, `psycopg2-binary`, `alembic`.

### Phase 3 — REST API & Service Layer
* **Goal:** Expose the BSTG recommendation engine and graph analytics via a high-performance RESTful web API.
* **Components:** FastAPI web framework (`src/infrastructure/web/`), dependency injection container, async service handlers, API request/response DTO schemas, and OpenAPI documentation.
* **Dependencies:** `fastapi`, `uvicorn`, `pydantic`.

### Phase 4 — Interactive Visualization & Dashboard
* **Goal:** Provide an interactive graphical interface for users to visualize career graphs, explore skill paths, and receive personalized recommendations.
* **Components:** Web dashboard (Next.js / Vite / React or interactive visualization library like D3.js / Cytoscape), path simulator UI, and market analytics panel.

---

# 11 Immediate Next Actions

Below is the prioritized, actionable checklist for initiating **Phase 1**:

| Priority | Task Description | Reason | Expected Deliverable |
| :---: | :--- | :--- | :--- |
| **P1** | **Phase 1 Architecture & Crawler Design Plan** | Establish crawler rules, target site schemas, rate limiting, and HTML parsing contracts before writing scraper code. | `documentation/PHASE1_CRAWLER_DESIGN.md` |
| **P2** | **Playwright Infrastructure Setup** | Prepare the crawler adapter directory (`src/adapters/crawler/`) and configure headless Playwright drivers in Python environment. | `src/adapters/crawler/__init__.py` & basic browser launcher harness. |
| **P3** | **HTML Parser & Skill Extraction Pipeline** | Build parsers to extract raw job title, company, salary range, location, and raw skill text from HTML job descriptions. | `src/adapters/crawler/parser.py` with unit tests in `tests/test_crawler_parser.py`. |
| **P4** | **Skill Entity Normalizer Adapter** | Map scraped raw text skills to standard domain `Skill` entities and normalized slug IDs. | `src/adapters/crawler/normalizer.py` mapping raw terms to `src/domain/skills.py`. |

---

# 12 AI Onboarding Instructions

This section contains explicit instructions for future AI agents taking over development or maintenance on this repository.

### Initial Files to Read (In Strict Order):
1. **[PROJECT_STATUS.md](file:///home/ortega/Documentos/bstg/PROJECT_STATUS.md)** (This document — Canonical project memory and current checkpoint).
2. **[README.md](file:///home/ortega/Documentos/bstg/README.md)** (High-level overview and mathematical intuition).
3. **[AGENTS.md](file:///home/ortega/Documentos/bstg/AGENTS.md)** (Operational guidelines, Clean Architecture rules, coding style, phase restrictions).
4. **[DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md)** (Architectural Decision Records ADR-001 through ADR-004).
5. **[documentation/DSM.md](file:///home/ortega/Documentos/bstg/documentation/DSM.md)** (Single Source of Truth for all mathematical equations and hyperparameters).
6. **Milestone Documentation:** [Complete_Specification_Conformance_Audit.md](file:///home/ortega/Documentos/bstg/documentation/Complete_Specification_Conformance_Audit.md) and [Execution_and_Test_Report_v1.md](file:///home/ortega/Documentos/bstg/documentation/Execution_and_Test_Report_v1.md).

### Precedence Rules (In Case of Conflict):
* **Mathematical Equations:** `documentation/DSM.md` **ALWAYS WINS**. Never simplify, modify, or reinterpret formulas defined in DSM.
* **Architectural Boundaries & Layering Rules:** `AGENTS.md` and `DECISIONS.md` **ALWAYS WIN**. Never put database or web framework code in `src/domain/` or `src/application/`.
* **Domain Models vs Database Schemas:** ADR-004 in `DECISIONS.md` **ALWAYS WINS**. Domain models in `src/domain/` must remain pure Pydantic v2 objects and must never contain ORM database decorators.

---

# 13 Repository Health Assessment

| Assessment Category | Assigned Grade | Quantitative Evidence & Rationale |
| :--- | :---: | :--- |
| **Documentation Quality** | **Excellent** | Comprehensive documentation suite including `DSM.md` (v1.1.0), `README.md`, `AGENTS.md`, `DECISIONS.md`, milestone design specifications (H0–H5), audit reports, and test execution reports. |
| **Architecture Consistency** | **Excellent** | 100% compliance with Clean Architecture and DDD principles. Zero circular dependencies, zero framework leaks in pure domain/application layers, and explicit ADR logging. |
| **Mathematical Traceability** | **Excellent** | All 12 DSM mathematical formulas, estimators, boundary conditions, and 10 global hyperparameters mapped 1-to-1 to Python functions and verified by unit tests. |
| **Code Quality** | **Excellent** | 100% typed Python 3.13 code using Pydantic v2 immutable models (`frozen=True`), clean pure functions, and zero global state or hidden side effects. |
| **Test Quality** | **Excellent** | 30 automated tests across 9 test modules with 100% pass rate in Python 3.13.5 (`.venv`). Covers boundary conditions, zero-sample fallbacks, Dijkstra shortest path accuracy, sensitivity analysis, Monte Carlo bootstrapping ($B=100$), and ablation studies. |
| **Maintainability** | **Excellent** | Highly modular codebase with clear layer separation, pure mathematical functions, small single-responsibility files, and high test determinism. |
| **Risk Level** | **Excellent (Low)** | Phase 0 is complete, scientifically validated, and mathematically frozen. No technical debt or unresolved defects detected. |

---

# 14 Final Verdict

### Executive Conclusion:
The **Bayesian Skill Transition Graph (BSTG)** repository is in an **exemplary state of technical health, scientific rigor, and architectural maturity**. Phase 0 (Local Simulation & Mathematical Engine) has achieved **100% completion** across all milestones (H0 through H5), with 100% of mathematical equations fully implemented, 100% of tests passing, and 100% architectural compliance verified.

### Readiness for Next Phase:
The repository is **100% READY** to begin **Phase 1 (Directed Web Crawler)**.

### Exact Recommended Next Milestone:
**Phase 1 — Directed Web Crawler (Playwright Crawler Integration)**
