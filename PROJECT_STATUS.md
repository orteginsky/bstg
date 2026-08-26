# Project Status & Execution Baseline

> **Authoritative Canonical Project Memory & Onboarding Baseline for AI Agents**  
> **Repository:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
> **Audit Date:** August 2026  
> **Status:** Phase 0 Math Engine Verified (100% Tests Passing) & Phase 1 Crawler Architecture Frozen  
> **Single Source of Truth (Math):** [DSM.md](file:///home/ortega/Documentos/bstg/documentation/architecture/DSM.md)  
> **Single Source of Truth (Rules & Architecture):** [AGENTS.md](file:///home/ortega/Documentos/bstg/AGENTS.md), [DECISIONS.md](file:///home/ortega/Documentos/bstg/DECISIONS.md) & [PHASE1_CRAWLER_ARCHITECTURE.md](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md)

---

## 1. Concrete Engineering Baseline

### 1.1 Implemented & Verified
The following modules are 100% implemented in Python 3.13 and backed by 30 passing automated tests in `tests/`:

1. **Pure Domain Models (`src/domain/`)**:
   - `skills.py`: `Skill` entity model (Pydantic v2 `ConfigDict(frozen=True)`). Verified in `tests/test_domain.py`.
   - `vacancies.py`: `JobVacancy` entity model (`frozen=True`, using `frozenset[str]` for immutable skill sets). Verified in `tests/test_domain.py`.
   - `graph.py`: `SkillEdge` (Value Object / Struct adhering strictly to DSM v1.1.0-Fase0 math contract) and `SkillGraph` (Domain Aggregate with in-memory adjacency queries). Verified in `tests/test_domain.py` and `tests/test_graph.py`.
   - `value_objects.py`: `EmbeddingVector` (L2 norm, dot product, bounded cosine similarity), `Salary` (positive amount validation, log salary computation), `UncertaintyMetrics` ($\mathcal{U}_{\text{freq}}, \mathcal{U}_{\text{sal}}, \mathcal{U}_{\text{sem}}$), and `CategoryEnum`. Verified in `tests/test_domain.py`.

2. **Pure Mathematical Engine (`src/application/math/`)**:
   - `salary.py`: Empirical log salary expectation $\hat{m}(E, k)$ and piecewise posterior log variance $\hat{\sigma}^2_E$. Verified in `tests/test_salary.py`.
   - `probability.py`: Directed conditional probability $P(h_B \mid h_A)$, Laplace-smoothed transition probability $P_{\text{smoothed}}$, bounded cosine similarity $\text{Sim}_{\text{NLP}}$, and hybrid transition score $S_{\text{híbrida}}$. Verified in `tests/test_probability.py`.
   - `roi.py`: Log salary delta $\Delta \hat{m}$ and sigmoidal ROI factor $S_{\text{ROI}}(\gamma)$. Verified in `tests/test_roi.py`.
   - `metrics.py`: Directed multivariable score $Z(\alpha, \beta)$, additive log-cost transformation $w_{\text{costo}} = -\ln Z$, and edge confidence $C(h_A \to h_B)$. Verified in `tests/test_metrics.py`.
   - `uncertainty.py`: Tripartite uncertainty builder `build_uncertainty_metrics`. Verified in `tests/test_metrics.py`.

3. **Graph Builder, Path Optimizer & Simulation (`src/application/`)**:
   - `graph_engine.py`: `build_skill_graph` (in-memory graph builder, co-occurrence indexation $f(h_i)$, pruning by $\tau_{\text{threshold}}$, `cold_start` tagging). Verified in `tests/test_graph.py`.
   - `optimizer.py`: `find_optimal_path` (Dijkstra shortest path algorithm over $w_{\text{costo}} = -\ln Z$) and `get_next_best_steps` (single-step local horizon ranking). Verified in `tests/test_optimizer.py`.
   - `simulation.py`: `run_sensitivity_analysis` ($\alpha, \beta, \gamma, k_0, \tau$), `run_bootstrapping` ($B=100$ Monte Carlo resamples), and `run_ablation_study` (Models A–D). Verified in `tests/test_simulation.py`.

4. **Synthetic Data Generator & Loader (`src/mock/`)**:
   - `generator.py`: `generate_mock_data` (reproducible Zipfian skill distribution and Log-Normal salaries with `seed=42`). Verified in `tests/test_mock_loader.py`.
   - `loader.py`: `load_mock_data` (Pydantic v2 JSON deserializer loading `mock_data.json`). Verified in `tests/test_mock_loader.py`.

### 1.2 Specified but Unimplemented
The following architectural components are documented in specifications but have **zero underlying Python code** in `src/`:

1. **Acquisition Adapters (`src/adapters/crawler/`) [0% Code Implemented]**:
   - Specified in `DATA_CONTRACTS.md`, `OCC_API.md`, and `PHASE1_CRAWLER_ARCHITECTURE.md`.
   - Missing modules: `SearchResult` discovery parser, `RawJobResource` snapshot manager, `OCCExtractedJob` raw parser, and platform-agnostic `CanonicalJob` normalizer.
2. **Repository Domain Mappers (`src/adapters/repositories/`) [0% Code Implemented]**:
   - Specified in `DATA_CONTRACTS.md` and `H0_DOMAIN_DESIGN.md`.
   - Missing module: `CanonicalJob` $\to$ `JobVacancy` domain entity mapper.
3. **Database ORM Persistence (`src/infrastructure/database/`) [0% Code Implemented]**:
   - Specified in `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md` and DECISIONS.md (ADR-004).
   - Missing modules: SQLAlchemy ORM models, Alembic migrations, PostgreSQL connection pool, and repository implementations.
4. **REST API Service Layer (`src/infrastructure/web/`) [0% Code Implemented]**:
   - Target for Phase 3. Missing modules: FastAPI routers, OpenAPI schemas, dependency injection container.

### 1.3 Architectural & Technical Debt
1. **Module Import Environment Dependency (Minor Technical Debt)**:
   - Executing `pytest` or `.venv/bin/pytest` directly without explicit `PYTHONPATH=.` fails with `ModuleNotFoundError: No module named 'src'` because the root package is not installed in editable mode (`pip install -e .` or `pyproject.toml` configuration missing).
   - *Workaround:* Run tests explicitly using `PYTHONPATH=. .venv/bin/pytest`.
2. **Reverse Dependencies on Prompt Files**:
   - Historical audit prompts in `prompts/` reference superseded documents. Prompt files should be treated as immutable historical logs.

---

## 2. Specification & Documentation Hygiene

### 2.1 Single Sources of Truth (SSoT)
The following specifications are the authoritative, non-negotiable single sources of truth for their respective repository layers. In case of disagreement between code/secondary docs and an SSoT, **the SSoT takes precedence**:

| System Layer | Authoritative Specification File | Governed Surface | Status |
| :--- | :--- | :--- | :---: |
| **Mathematical Engine** | [`documentation/architecture/DSM.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DSM.md) | All math equations, estimators, variance, ROI, Dijkstra cost formulas, and hyperparameters. | **Frozen (v1.1.0-Fase0)** |
| **Engineering Governance** | [`AGENTS.md`](file:///home/ortega/Documentos/bstg/AGENTS.md) | Clean Architecture layer rules, domain immutability, zero I/O in domain, testing standards. | **Active** |
| **Architectural Decisions** | [`DECISIONS.md`](file:///home/ortega/Documentos/bstg/DECISIONS.md) | Historical ADRs (ADR-001 through ADR-006), capability-based acquisition, adapter decoupling. | **Active** |
| **Pure Domain Schema** | [`documentation/architecture/H0_DOMAIN_DESIGN.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/H0_DOMAIN_DESIGN.md) | `src/domain/` Pydantic v2 entities, value objects, domain aggregates, `frozenset` usage. | **Approved** |
| **Pipeline Data Contracts** | [`documentation/architecture/DATA_CONTRACTS.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DATA_CONTRACTS.md) | `SearchResult`, `RawJobResource`, `ExtractedJob`, `OCCExtractedJob`, `CanonicalJob` schemas. | **Draft (v2.0.0-draft)** |
| **OCC Platform API** | [`documentation/architecture/adapters/OCC_API.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/OCC_API.md) | Reverse-engineered OCC endpoints, SSR HTML cards, JSON offer parameters (`ipo`, `iapo`). | **Draft (v0.1.0)** |
| **Phase 1 Acquisition Architecture** | [`documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md) | Acquisition lifecycle, RAW HTML/JSON preservation, HTTP 4xx retry matrix, normalizer design. | **Approved (v1.0.0)** |
| **Document Dependency Topology** | [`traceability/DOCUMENT_DEPENDENCIES.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_DEPENDENCIES.md) | Inter-document dependency DAG, directional coupling levels, change impact matrix. | **Operational (v1.0.0)** |
| **Master Index & Navigation** | [`documentation/MANIFEST.md`](file:///home/ortega/Documentos/bstg/documentation/MANIFEST.md) | Complete 30-document inventory, reading order sequence, governance taxonomy. | **Operational (v1.0.0)** |

### 2.2 Pruning & Archiving Candidates
To streamline AI agent context windows and eliminate document clutter, the following files are recommended for archiving or cleanup:

1. **`prompts/README.md`**: 0-byte placeholder file. Recommend populating with guidelines or deleting.
2. **`prompts/architecture/prueba.md`**: Temporary testing prompt file. Recommend archiving to `prompts/archive/`.
3. **`prompts/documentation/proyect_context.md`**: Obsolete prompt context snippet. Recommend archiving to `prompts/archive/`.
4. **`prompts/audits/prompt_to_PROJECT_STATUS_V1.md`**: Superseded by V2/V3 audit directives. Recommend archiving to `prompts/audits/archive/`.
5. **`prompts/audits/prompt_to_PROJECT_STATUS_V2.md`**: Superseded by V3 audit directive. Recommend archiving to `prompts/audits/archive/`.
6. **`documentation/audits/Audit_Report_v1.md`**: Redundant audit report overlapping with `Complete_Specification_Conformance_Audit.md`. Recommend archiving to `documentation/audits/archive/`.

---

## 3. Actionable Next Milestone (Sprint Backlog)

The immediate next milestone is **Phase 1 — Directed Web Crawler (`src/adapters/crawler/`)**. Below is the vertical, ordered task backlog required to implement the Phase 1 acquisition pipeline:

- [ ] **Task 1: Package Structure & Data Contract DTOs**
  - *Description:* Create `src/adapters/` and `src/adapters/crawler/` packages. Define Pydantic v2 data DTOs (`SearchResult`, `RawJobResource`, `ExtractedJob`, `OCCExtractedJob`, `CanonicalJob`) conforming strictly to `DATA_CONTRACTS.md`.
  - *Inputs:* `documentation/architecture/DATA_CONTRACTS.md`, `documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md`.
  - *Target Files:* `src/adapters/__init__.py`, `src/adapters/crawler/__init__.py`, `src/adapters/crawler/contracts.py`, `tests/test_crawler_contracts.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_crawler_contracts.py`

- [ ] **Task 2: OCC HTML Search Discovery Parser**
  - *Description:* Implement `OCCSearchParser` to parse OCC SSR HTML search result pages, extract `div[data-id]` job card IDs, handle pagination links, and output `SearchResult` objects. Preserve raw HTML payloads as `RawJobResource` (`resource_type="html_page"`).
  - *Inputs:* `documentation/architecture/adapters/OCC_API.md`, `PHASE1_CRAWLER_ARCHITECTURE.md`.
  - *Target Files:* `src/adapters/crawler/occ_search.py`, `tests/test_occ_search.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_occ_search.py`

- [ ] **Task 3: OCC JSON Offer Fetcher & RAW Snapshot Storage**
  - *Description:* Implement `OCCOfferFetcher` using lightweight HTTP client (`httpx` / `requests`). Fetch offer details from `https://oferta.occ.com.mx/offer/{job_id}/d/j?ipo=41&iapo=1`, enforce HTTP 4xx conservative retry matrix with exponential backoff, and save raw JSON responses to JSONL snapshot files.
  - *Inputs:* `DATA_CONTRACTS.md`, `OCC_API.md`, `PHASE1_CRAWLER_ARCHITECTURE.md`.
  - *Target Files:* `src/adapters/crawler/occ_fetcher.py`, `tests/test_occ_fetcher.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_occ_fetcher.py`

- [ ] **Task 4: OCC Offer Parser & Extracted Job Adapter**
  - *Description:* Implement `OCCOfferParser` to convert `RawJobResource` JSON bodies into `OCCExtractedJob` instances, retaining internal codes (`iwt`, `icat`, `iscat`) alongside raw text attributes without domain interpretation.
  - *Inputs:* `OCC_API.md`, `PHASE1_CRAWLER_ARCHITECTURE.md`, `DATA_CONTRACTS.md`.
  - *Target Files:* `src/adapters/crawler/occ_parser.py`, `tests/test_occ_parser.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_occ_parser.py`

- [ ] **Task 5: Platform-Agnostic Application Normalizer**
  - *Description:* Implement `JobNormalizer` in `src/application/normalizer.py`. Transform `OCCExtractedJob` / `ExtractedJob` into `CanonicalJob`. Map work modalities (`OnSite`, `Hybrid`, `Remote`), clean salary range bounds, resolve skill aliases, and compute data quality score (`quality_score`). Ensure zero OCC-specific conditional code inside normalizer.
  - *Inputs:* `PHASE1_CRAWLER_ARCHITECTURE.md`, `DATA_CONTRACTS.md`.
  - *Target Files:* `src/application/normalizer.py`, `tests/test_normalizer.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_normalizer.py`

- [ ] **Task 6: Repository Domain Mapper**
  - *Description:* Implement `DomainVacancyMapper` to map a valid `CanonicalJob` instance into an immutable `JobVacancy` domain entity (`src/domain/vacancies.py`).
  - *Inputs:* `H0_DOMAIN_DESIGN.md`, `DATA_CONTRACTS.md`.
  - *Target Files:* `src/adapters/repositories/domain_mapper.py`, `tests/test_domain_mapper.py`.
  - *Verification Command:* `PYTHONPATH=. .venv/bin/pytest tests/test_domain_mapper.py`

---

## 4. AI Agent Context Protocol

To onboard an AI coding agent to begin executing **Task 1** of Phase 1 implementation without exceeding context limits or introducing hallucinations, load exclusively the following minimal file set:

1. **[`AGENTS.md`](file:///home/ortega/Documentos/bstg/AGENTS.md)** — Architectural guidelines, Clean Architecture constraints, Pydantic v2 immutability rules, and coding standards.
2. **[`PROJECT_STATUS.md`](file:///home/ortega/Documentos/bstg/PROJECT_STATUS.md)** (This document) — Baseline status, test execution commands, and Phase 1 sprint backlog.
3. **[`documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md)** — Master architecture for Phase 1 acquisition, Clean Architecture layer boundaries, and component responsibilities.
4. **[`documentation/architecture/DATA_CONTRACTS.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DATA_CONTRACTS.md)** — Schema specifications for `SearchResult`, `RawJobResource`, `ExtractedJob`, `OCCExtractedJob`, and `CanonicalJob`.
5. **[`documentation/architecture/adapters/OCC_API.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/OCC_API.md)** — OCC endpoint definitions, query parameters, and JSON response structure.
6. **[`src/domain/vacancies.py`](file:///home/ortega/Documentos/bstg/src/domain/vacancies.py)** — Target domain entity (`JobVacancy`) structure.
