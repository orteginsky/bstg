# Architectural Decision Records (ADRs)

# ADR-001: Directed Conditional Probability vs Jaccard Similarity

## Status
Accepted

## Context
Standard skill recommendation tools often compute symmetric similarity metrics such as Jaccard Similarity or Cosine Similarity between skill vectors. However, tech labor market transitions are fundamentally asymmetric. For instance, a developer knowing `Python` frequently transitions into `SQL` or `FastAPI`, but a developer knowing `SQL` does not transition into `Python` at the exact same rate. Symmetric metrics fail to capture technical dependency directionality.

## Decision
We model skill transitions using directed conditional probabilities $P(h_B \mid h_A) = \frac{|f(h_A) \cap f(h_B)|}{|f(h_A)|}$, regularized by Bayesian Laplace smoothing $P_{\text{smoothed}}(h_B \mid h_A)$ and combined dynamically with semantic NLP cosine similarity.

## Consequences
- Transition scores $Z(h_A \to h_B)$ are directed ($Z(h_A \to h_B) \neq Z(h_B \to h_A)$).
- Recommendations preserve career progression feasibility.

---

# ADR-002: Bayesian Empirical Shrinkage vs Arithmetic Mean Salary

## Status
Accepted

## Context
Calculating raw mean salaries for skills or skill intersections with small sample sizes ($|E| < k$) introduces extreme noise and distortion due to outliers (e.g., a single high-paying vacancy for a rare skill).

## Decision
We adopt Bayesian empirical shrinkage estimators for logarithmic salary expectations $\hat{m}(E, k)$ and posterior variance $\hat{\sigma}^2_E$. Small sample estimates shrink smoothly towards the global market prior ($\ln(\tilde{s}_{T_p})$ and $\sigma^2_{T_p}$).

## Consequences
- Robust salary estimates under small sample conditions.
- When sample size $|E| = 0$, $\hat{m}$ gracefully evaluates to the global log prior $\ln(\tilde{s}_{T_p})$ and $\hat{\sigma}^2_E$ to $\sigma^2_{T_p}$.

---

# ADR-003: Pure Math Engine Isolation from Infrastructure

## Status
Accepted

## Context
Coupling mathematical models and domain models with I/O frameworks (SQLAlchemy, FastAPI, Playwright) hinders determinism, scientific reproducibility, and unit testing.

## Decision
All domain entities (`src/domain/`) and application math functions (`src/application/math/`, `src/application/graph_engine.py`, `src/application/optimizer.py`) are strictly pure functions with zero I/O and zero framework dependencies. All mathematical functions rely exclusively on Python standard library (`math`, `heapq`, `typing`) and immutable Pydantic v2 models.

## Consequences
- 100% deterministic test suite execution.
- High execution performance and zero side effects during graph building and route optimization.

---

# ADR-004: Decoupling Domain Models from ORM Persistence Schemas

## Status
Accepted

## Context
Conflating domain entities with ORM database schemas (e.g. SQLAlchemy, SQLModel) forces domain models to include infrastructure concerns like surrogate primary keys, foreign key constraints, table column definitions, and database session state. This violates Clean Architecture and Domain-Driven Design principles, tying mathematical models to persistence implementation choices.

## Decision
Domain models under `src/domain/` strictly represent the business domain and DSM mathematical specifications. They are immutable Pydantic v2 objects (`frozen=True`) using domain-native types (`EmbeddingVector`, `Salary`, `frozenset[str]`, `UncertaintyMetrics`). They contain zero ORM annotations, zero database session logic, and zero SQL dependencies. Any future persistence mechanisms in infrastructure layers must map between Domain Entities, ORM Models, and PostgreSQL records using explicit Mapper patterns.

## Consequences
- Domain logic and mathematical contracts are 100% independent from database schemas and migrations.
- Domain models cannot be corrupted by ORM state mutations or lazy loading side-effects.

---

# ADR-005: Capability-Based Acquisition Abstraction vs Rigid Technology Mandate

## Status
Accepted

## Context
Early project roadmap documentation referenced "Phase 1 - Playwright crawler" as a rigid technology choice. However, reverse engineering of OCC Mundial (`documentation/architecture/adapters/OCC_API.md`) revealed that search pages are Server-Side Rendered (SSR) HTML and detailed vacancy information is accessible via a direct public HTTP JSON endpoint (`https://oferta.occ.com.mx/offer/{job_id}/d/j`). Forcing a headless browser tool (Playwright) when lightweight HTTP GET requests suffice introduces unnecessary compute overhead, slow execution speeds, and complex driver dependencies.

## Decision
We define data acquisition in terms of **capability abstractions** (`JobSource` / `VacancyAcquisitionEngine`) within the Adapter layer rather than rigid technology choices. For Phase 1 (OCC acquisition), direct HTTP client mechanisms (`httpx` / `requests`) will be utilized to fulfill search discovery and JSON offer fetching capabilities. Playwright and browser automation remain available implementation choices under the adapter interface if future platforms or dynamic rendering requirements demand dynamic JavaScript execution.

## Consequences
- Significantly higher crawling throughput and minimal resource usage during Phase 1.
- Clear separation between architectural acquisition capabilities and underlying transport libraries.
- Playwright is no longer a mandatory technology dependency for basic HTTP-accessible platforms.

---

# ADR-006: Decoupling Acquisition Parsing from Generic Canonical Normalization

## Status
Accepted

## Context
Job platforms return raw vacancy data in proprietary formats with internal numeric identifiers (e.g. OCC returning `iwt = 1` for hybrid modality, `icat = 17` for IT category, custom JSON keys `o`, `sk`). Mixing platform-specific field parsing with domain attribute normalization causes tight coupling, making the normalization logic dependent on specific platform scrapers.

## Decision
We enforce a strict two-stage transformation pipeline between raw payloads and domain entities:
1. **Adapter Parsing:** OCC-specific parsers extract raw HTML attributes and JSON fields into `ExtractedJob`, preserving raw internal codes (`iwt`, `icat`), raw strings, and raw payload evidence in JSONL format without domain interpretation.
2. **Application Normalization:** A platform-agnostic normalizer accepts intermediate `ExtractedJob` instances and transforms them into standardized `CanonicalJob` objects. Normalization logic does not know or depend on whether the source was OCC, LinkedIn, or Indeed.

## Consequences
- `ExtractedJob` captures dual evidence (raw internal codes + human-readable labels) without information loss.
- Adding support for new recruitment platforms requires building new acquisition parsers in `adapters/` while reusing 100% of downstream normalization and domain mapping logic.
- Raw statistical evidence is safely preserved in JSONL snapshots for scientific reproducibility.

