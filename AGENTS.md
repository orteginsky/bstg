# AGENTS.md

# Bayesian Skill Transition Graph (BSTG)

> Operational guide for AI coding agents.

This document defines the engineering rules, architectural constraints, and mathematical invariants that **all AI coding agents** must follow when contributing to this repository.

The primary goal of BSTG is **scientific correctness**, not feature velocity.

---

# 1. Project Overview

BSTG (Bayesian Skill Transition Graph) models the technology labor market as a **directed probabilistic graph of skill transitions**.

The system recommends optimal learning paths that maximize expected salary growth while preserving technical feasibility.

The mathematical model is the heart of the project.

Everything else (crawler, database, API, frontend) exists only to support the mathematical engine.

---

# 2. Development Priorities

Whenever implementation decisions conflict, respect the following order.

1. Mathematical correctness
2. Architectural consistency
3. Deterministic behavior
4. Readability
5. Performance

Never sacrifice mathematical correctness to improve performance.

---

# 3. Current Development Phase

Current phase:

**Phase 0 — Local Simulation**

Available data source:

```
mock/mock_data.json
```

Current scope:

- Domain models
- Mathematical engine
- Synthetic dataset
- Graph construction
- Route optimization
- Statistical validation

Forbidden during Phase 0:

- SQLAlchemy
- PostgreSQL
- Playwright
- FastAPI
- HTTP requests
- External APIs

Those belong to future phases.

---

# 4. Clean Architecture

Dependencies always point inward.

```
Infrastructure
        ↓
Adapters
        ↓
Application
        ↓
Domain
```

Never reverse dependency direction.

Business logic MUST NOT exist outside `application/` or `domain/`.

---

# 5. Layer Responsibilities

## domain/

Contains only:

- Entities
- Value Objects
- Domain Models
- Business Rules

Forbidden:

- Database access
- HTTP
- File I/O
- Logging
- Framework imports
- SQLAlchemy
- FastAPI
- Playwright
- Pandas

Domain must remain pure.

---

## application/

Contains:

- Bayesian estimators
- Probability
- ROI
- Graph construction
- Optimization
- Simulation
- Statistical validation

Application may depend only on `domain`.

---

## adapters/

Responsible for translating external systems into domain models.

Examples:

- SQLAlchemy ORM
- Web crawler / HTTP acquisition adapters (e.g. OCC adapter)
- Repository implementations

No business logic.

---

## infrastructure/

Contains:

- FastAPI
- Dependency Injection
- Configuration
- Logging
- Database Pooling

No mathematical logic.

---

# 6. Mathematical Specification

The mathematical source of truth is:

```
docs/DSM.md
```

If implementation and documentation disagree:

**DSM always wins.**

Never reinterpret equations.

Never simplify formulas.

Never replace the mathematical model unless explicitly requested.

---

# 7. Mathematical Principles

The implementation must preserve:

- Bayesian empirical salary estimation
- Directed conditional probabilities
- Hybrid semantic-empirical transition score
- Bayesian uncertainty estimation
- Directed edge scoring
- Route optimization

Alternative metrics must not replace these components.

---

## Numerical Stability

Mathematical robustness is mandatory.

Always:

- Use `math.isclose()` (or equivalent) for floating-point comparisons in tests.
- Avoid direct equality comparisons between floating-point values.
- Clamp probabilities into valid numerical ranges whenever mathematically justified.
- Prefer logarithmic representations when accumulating multiplicative scores.
- Avoid numerical overflow and underflow when computing exponentials.
- Protect against division-by-zero in every estimator.

Numerical stability has priority over micro-optimizations.

---

# 8. Coding Style

Python version:

```
3.13+ (3.13.5)
```

Required:

- Type hints
- Small pure functions
- Explicit return types
- Pydantic v2
- Immutable models

Avoid:

- Global state
- Hidden side effects
- Singleton patterns
- Deep inheritance
- Circular imports

---

## Domain Immutability

Domain integrity is mandatory.

Entities and Value Objects MUST:

- use Pydantic v2
- use `ConfigDict(frozen=True)`
- be immutable after construction

Whenever representing a collection of skills:

Prefer

```
frozenset[str]
```

instead of

```
list[str]
```

unless ordering is mathematically required.

Hashability and immutability are preferred.

---

# 9. Function Design

Prefer many small pure functions over large service classes.

GOOD

```
salary.py

estimate_salary()

combine_variance()

salary_prior()
```

BAD

```
SalaryEngine()

2500 lines
```

Every function should have a single mathematical responsibility.

---

# 10. Testing Philosophy

Every mathematical equation must have dedicated tests.

Tests should verify:

- Boundary conditions
- Empty intersections
- Cold Start
- Small samples
- Large samples
- Monotonicity
- Numerical stability
- Deterministic behavior

Whenever implementing a new equation:

1. Write the tests.
2. Then implement the function.

---

## Deterministic Simulations

All stochastic components MUST be reproducible.

Always:

- fix the random seed (`seed=42`) in tests
- fix the random seed in synthetic dataset generation
- ensure identical outputs across operating systems whenever possible

Scientific reproducibility is mandatory.

---

# 11. Graph Construction

Nodes represent:

- Skills

Edges represent:

Directed transitions.

Each edge should contain:

- source skill
- target skill
- conditional probability
- hybrid score
- expected salary delta
- ROI
- Z score
- uncertainty
- sample size
- ColdStartFlag

Never store only a scalar edge weight.

Edges represent statistical evidence.

---

# 12. Project Scope

Current objective:

Build a mathematically correct recommendation engine.

Do NOT optimize for:

- scalability
- distributed systems
- cloud deployment
- microservices

Those are future concerns.

---

# 13. Future Phases

Phase 1

- Directed Web Crawler (Capability-based acquisition: OCC HTTP / JSON adapter)

Phase 2

- PostgreSQL
- SQLAlchemy

Phase 3

- FastAPI

Phase 4

- Interactive visualization

Do not anticipate future phases unless explicitly instructed.

---

# 14. Before Modifying Code

Always verify:

- Which architectural layer owns this responsibility?
- Does this violate Clean Architecture?
- Does it respect the DSM?
- Is the implementation deterministic?
- Is the implementation numerically stable?
- Can the function remain pure?
- Can this be unit tested independently?

---

# 15. Engineering Principles

Prefer:

- clarity
- determinism
- immutability
- explicitness
- composability
- reproducibility
- scientific correctness

over clever implementations.

Readable mathematical code is preferred over compact code.

---

# 16. Repository Philosophy

BSTG is a scientific software project.

The objective is to build an explainable Bayesian recommendation engine grounded in Graph ML, Bayesian Statistics and NLP.

Scientific validity is more important than feature count.

Every implementation decision should preserve:

- reproducibility
- explainability
- mathematical correctness
- architectural consistency

# 17. Modification Policy

Before modifying any existing file:

- Read the entire file.
- Preserve public APIs unless explicitly instructed otherwise.
- Preserve backward compatibility whenever possible.
- Do not rename files, classes or functions unless requested.
- Avoid introducing new dependencies.
- Prefer extending existing modules over creating new ones.
- If the requested change conflicts with the DSM or this document, stop and explain the conflict instead of making assumptions.