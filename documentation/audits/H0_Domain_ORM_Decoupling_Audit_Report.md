# Domain vs ORM Decoupling Architectural Compliance Audit Report

**Project:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Audit Target:** Milestones H0–H5 Implementation & H0 Documentation  
**Auditor Role:** Lead Software Architect, Principal AI Developer, Software Auditor  
**Date:** July 31, 2026  
**Overall Verdict:** **PASS**

---

# 1. Documentation Update

The **Domain Model Independence** principle was successfully integrated into [H0_DOMAIN_DESIGN.md](file:///home/ortega/Documentos/bstg/documentation/H0_DOMAIN_DESIGN.md) under **Section 1: Principios de Arquitectura & Reglas de Diseño** (lines 17–40).

### Summary of Documentation Update:
* Explicitly clarifies that models under `src/domain/` represent the business domain and DSM mathematical specifications ($h \in H_p$, $t \in T_p$, $e \in E$, $\mathcal{G}_{\text{BSTG}}$).
* Formally states that domain models are **NOT ORM entities** and must **NEVER** be interpreted or shaped as a relational database schema.
* Establishes that future infrastructure layers will introduce dedicated persistence models (ORM Models) responsible for mapping between Domain Entities, ORM Models, and PostgreSQL Records via explicit Mapper patterns.
* Enforces zero coupling between the Domain Layer and persistence frameworks (`SQLAlchemy`, `SQLModel`, `Peewee`, `PostgreSQL`, database schemas, migrations, or database session logic).

---

# 2. Compliance Matrix

| Layer / Audit Area | Files Audited | Status | Findings Summary |
| :--- | :--- | :---: | :--- |
| **Area A: Domain Layer** | `src/domain/value_objects.py`<br>`src/domain/skills.py`<br>`src/domain/vacancies.py`<br>`src/domain/graph.py` | **COMPLIANT** | 100% Pydantic v2 immutable models (`frozen=True`). Zero ORM, database, or SQL imports. |
| **Area B: Application Layer** | `src/application/math/*.py`<br>`src/application/graph_engine.py`<br>`src/application/optimizer.py`<br>`src/application/simulation.py` | **COMPLIANT** | Pure business & mathematical logic operating exclusively in-memory. Zero database or framework coupling. |
| **Area C: H0 Consistency** | `JobVacancy`, `Skill`, `SkillGraph`, `SkillEdge` | **COMPLIANT** | Entities use domain-native types (`Salary`, `EmbeddingVector`, `frozenset[str]`, `UncertaintyMetrics`). No SQL PKs, FKs, or Column definitions. |
| **Area D: H1 Synthetic Dataset** | `src/mock/generator.py`<br>`src/mock/loader.py` | **COMPLIANT** | `load_mock_data()` deserializes synthetic JSON into pure Domain Entities (`JobVacancy`, `Skill`). |
| **Area E: H2 Math Engine** | `src/application/math/*.py` | **COMPLIANT** | All estimators ($\hat{m}$, $\hat{\sigma}^2_E$, $P_{\text{smoothed}}$, $\text{Sim}_{\text{NLP}}$, $S_{\text{ROI}}$, $Z$) operate purely on primitive numbers and domain Value Objects. |
| **Area F: H3 Graph Engine** | `src/application/graph_engine.py` | **COMPLIANT** | `build_skill_graph()` constructs $\mathcal{G}_{\text{BSTG}}$ 100% in-memory from domain collections. Zero DB queries. |
| **Area G: H4 Path Optimizer** | `src/application/optimizer.py` | **COMPLIANT** | `get_next_best_steps()` and `find_optimal_path()` accept in-memory `SkillGraph` and return immutable DTOs (`LearningPathResult`, `NextBestStepResult`). |
| **Area H: H5 Statistical Validation** | `src/application/simulation.py`<br>`tests/test_*.py` | **COMPLIANT** | Parameter sensitivity, bootstrapping ($B=100$), ablation models (A–D), and all 30 tests run in-memory without PostgreSQL. |
| **Area I: ADR Documentation** | `DECISIONS.md` | **COMPLIANT** | `DECISIONS.md` documents ADR-001 through ADR-004, including explicit ADR-004 for Domain vs ORM model decoupling. |

---

# 3. Evidence

### Area A & C — Domain Layer Purity & Model Shaping
* **[value_objects.py:L14](file:///home/ortega/Documentos/bstg/src/domain/value_objects.py#L14)**: `EmbeddingVector` uses `ConfigDict(frozen=True)` and encapsulates $\mathbb{R}^{128}$ projection tuple without SQL array column types.
* **[value_objects.py:L40](file:///home/ortega/Documentos/bstg/src/domain/value_objects.py#L40)**: `Salary` uses `ConfigDict(frozen=True)` and provides domain property `log_amount`.
* **[skills.py:L7](file:///home/ortega/Documentos/bstg/src/domain/skills.py#L7)**: `Skill` entity uses domain slug ID (`id: str`), `CategoryEnum`, and `EmbeddingVector`. Contains zero database primary key column decorators or ORM metadata.
* **[vacancies.py:L7](file:///home/ortega/Documentos/bstg/src/domain/vacancies.py#L7)**: `JobVacancy` uses `frozenset[str]` for $x(t)$ skill set representation, preserving set algebra semantics rather than relational join table mappings.
* **[graph.py:L6](file:///home/ortega/Documentos/bstg/src/domain/graph.py#L6)**: `SkillEdge` incorporates mathematical evidence metrics (`UncertaintyMetrics`, `score_z`, `transition_cost`, `cold_start: bool`) without foreign key database constraints or ORM relationships.

### Area B & E — Pure Application Math Engine
* **[salary.py:L4](file:///home/ortega/Documentos/bstg/src/application/math/salary.py#L4)**: `calculate_m_hat()` and `calculate_sigma_hat_squared()` rely strictly on standard library `math` and Python floats, handling $|E| \le 1$ edge cases smoothly.
* **[probability.py:L4](file:///home/ortega/Documentos/bstg/src/application/math/probability.py#L4)**: `calculate_p_smoothed()`, `calculate_cosine_similarity()`, and `calculate_s_hybrid()` perform pure mathematical probability smoothing without database session or query contexts.

### Area D — Synthetic Dataset Conversion (Hito H1)
* **[loader.py:L11-L47](file:///home/ortega/Documentos/bstg/src/mock/loader.py#L11-L47)**: `load_mock_data(filepath)` explicitly instantiates and returns `tuple[list[JobVacancy], list[Skill]]` (Domain Entities), guaranteeing that synthetic datasets enter the system as validated domain aggregates.

### Area F & G — In-Memory Graph Engine & Optimizer (Hitos H3 & H4)
* **[graph_engine.py:L26-L150](file:///home/ortega/Documentos/bstg/src/application/graph_engine.py#L26-L150)**: `build_skill_graph()` takes domain lists `list[JobVacancy]` and `list[Skill]`, performing in-memory support map indexing $f(h_i)$ and pairwise co-occurrence calculations with zero I/O operations.
* **[optimizer.py:L41-L150](file:///home/ortega/Documentos/bstg/src/application/optimizer.py#L41-L150)**: `get_next_best_steps()` and `find_optimal_path()` accept an in-memory `SkillGraph` domain aggregate, running Dijkstra shortest-path calculations using Python's native `heapq` and returning immutable Pydantic DTOs (`NextBestStepResult`, `LearningPathResult`).

### Area H — Statistical Validation & Tests (Hito H5)
* **[simulation.py:L40-L160](file:///home/ortega/Documentos/bstg/src/application/simulation.py#L40-L160)**: Simulation suite executes sensitivity parameter sweeps, $B=100$ bootstrap resamples, and ablation studies directly against in-memory graph objects.
* **[tests/](file:///home/ortega/Documentos/bstg/tests/)**: All 9 test modules (`test_domain.py`, `test_mock_loader.py`, `test_salary.py`, `test_probability.py`, `test_roi.py`, `test_metrics.py`, `test_graph.py`, `test_optimizer.py`, `test_simulation.py`) execute completely in memory without requiring a running PostgreSQL server or database connection string.

### Area I — Architectural Decision Records
* **[DECISIONS.md:L53-L68](file:///home/ortega/Documentos/bstg/DECISIONS.md#L53-L68)**: Logged **ADR-004: Decoupling Domain Models from ORM Persistence Schemas**, documenting that domain models strictly represent DSM specifications and contain zero ORM annotations.

---

# 4. Violations

No violations detected.

The codebase strictly adheres to Clean Architecture, Domain-Driven Design, and the newly clarified Domain vs ORM decoupling principle.

---

# 5. Overall Verdict

**PASS**

### Justification:
1. **Documentation Integrity:** [H0_DOMAIN_DESIGN.md](file:///home/ortega/Documentos/bstg/documentation/H0_DOMAIN_DESIGN.md) was updated with the exact *Domain Model Independence* principle.
2. **Domain Layer Purity:** All models under `src/domain/` are 100% immutable Pydantic v2 objects using domain-native data structures (`frozenset[str]`, `EmbeddingVector`, `Salary`, `UncertaintyMetrics`). There are zero ORM imports, zero table column annotations, zero SQL primary/foreign keys, and zero database dependencies.
3. **Application & Math Engine Isolation:** `src/application/` operates strictly in memory using pure functions and native Python algorithms (`heapq`, `math`, `numpy`).
4. **ADR Consistency:** `DECISIONS.md` explicitly includes ADR-004 establishing the decoupling between Domain Entities and ORM Persistence Models.
5. **Test Determinism:** All 30 unit and integration tests pass cleanly in the local `.venv` environment without infrastructure requirements.
