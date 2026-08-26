# MANIFEST.md — Master Documentation Index

> **System:** Bayesian Skill Transition Graph (BSTG)  
> **Layer:** Master Governance & Navigation  
> **Specification Version:** 1.0.0  
> **Status:** Operational  
> **Last Update:** August 2026  

---

# 1. Purpose

This document serves as the **Master Index** and canonical entry point for all documentation assets across the **Bayesian Skill Transition Graph (BSTG)** repository.

The primary purpose of the MANIFEST is to provide software architects, human software engineers, and AI coding agents with a structured roadmap of the repository's intellectual property. It establishes:

1. **Hierarchy & Organization:** How the project's documentation is categorized and structured.
2. **Onboarding Sequence:** The deterministic reading order for understanding the architecture from mathematical roots to operational code.
3. **Single Sources of Truth (SSoT):** Which documents hold authoritative status and govern specific system layers.
4. **Complete Catalog:** A verified inventory of all 29 Markdown files in the repository.
5. **Dependency Topology:** How changes in authoritative specifications propagate downstream.
6. **Prompt Lineage:** Traceability linking synthesized documents to source AI prompt artifacts.
7. **Coverage Assessment:** Evaluation of documentation completeness, gaps, and maintenance policies.

---

# 2. Documentation Architecture

The BSTG repository documentation is organized into eight functional categories designed to enforce Clean Architecture, Domain-Driven Design (DDD), and mathematical rigor:

```
                                  ┌───────────────────────────┐
                                  │   Project Management      │
                                  │  (AGENTS.md, DECISIONS)   │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │  Mathematics (DSM.md)     │
                                  └─────────────┬─────────────┘
                                                │
                 ┌──────────────────────────────┼──────────────────────────────┐
                 ▼                              ▼                              ▼
  ┌─────────────────────────────┐┌─────────────────────────────┐┌─────────────────────────────┐
  │ Architecture Specifications ││   Adapter Specifications    ││  Milestone Implementations  │
  │   (H0_DOMAIN_DESIGN.md)     ││ (DATA_CONTRACTS, OCC_API)   ││         (H1 - H5)           │
  └──────────────┬──────────────┘└──────────────┬──────────────┘└──────────────┬──────────────┘
                 │                              │                              │
                 └──────────────────────────────┼──────────────────────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │   Audits & Verification   │
                                  └─────────────┬─────────────┘
                                                │
                                                ▼
                                  ┌───────────────────────────┐
                                  │ Traceability & Governance │
                                  │   (INDEX, DEPENDENCIES)   │
                                  └───────────────────────────┘
```

### 2.1 Category Descriptions

1. **Architecture:** Core specifications defining domain boundaries, entities, immutability contracts, Clean Architecture rules, and Architectural Decision Records (ADRs).
2. **Mathematics:** The mathematical engine source of truth (`DSM.md`) and milestone specifications (`H1`–`H5`) governing empirical salary estimation, conditional probabilities, graph construction, path optimization, and Monte Carlo validation.
3. **Adapter Specifications:** Specifications governing interactions with external platforms, reverse engineered API endpoints, and multi-platform crawler data contracts (`DATA_CONTRACTS.md`, `OCC_API.md`).
4. **Audits:** Verification reports evaluating mathematical conformance, architectural decoupling, test suite coverage, and remediation history.
5. **Implementation Guides:** Operational and environment setup guides (e.g., PostgreSQL initialization and troubleshooting).
6. **Traceability:** Governance matrices establishing cross-document dependency graphs, path indexes, and AI prompt lineage.
7. **Prompts:** Source AI prompt artifacts saved in `prompts/` that generated specification, status, and architecture documents.
8. **Project Management:** High-level project status reports, task checklists, contributor guides, and repository overviews (`AGENTS.md`, `PROJECT_STATUS.md`, `TASKS.md`, `README.md`).

---

# 3. Documentation Tree

The complete documentation hierarchy reflecting the physical repository structure is presented below:

```
bstg/
├── AGENTS.md
├── DECISIONS.md
├── PROJECT_STATUS.md
├── README.md
├── TASKS.md
├── documentation/
│   ├── MANIFEST.md
│   ├── architecture/
│   │   ├── DATA_CONTRACTS.md
│   │   ├── DSM.md
│   │   ├── H0_DOMAIN_DESIGN.md
│   │   └── adapters/
│   │       ├── OCC_API.md
│   │       └── PHASE1_CRAWLER_ARCHITECTURE.md
│   ├── audits/
│   │   ├── Audit_Report_v1.md
│   │   ├── Complete_Specification_Conformance_Audit.md
│   │   ├── Execution_and_Test_Report_v1.md
│   │   └── H0_Domain_ORM_Decoupling_Audit_Report.md
│   ├── implementation/
│   │   └── PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md
│   └── mathematics/
│       ├── H1_SYNTHETIC_DATASET.md
│       ├── H2_MATHEMATICAL_ENGINE.md
│       ├── H3_GRAPH_ENGINE.md
│       ├── H4_PATH_OPTIMIZER.md
│       └── H5_STATISTICAL_VALIDATION.md
├── prompts/
│   ├── README.md
│   ├── audits/
│   │   ├── prompt_to_PROJECT_STATUS_V1.md
│   │   └── prompt_to_PROJECT_STATUS_V2.md
│   ├── documentation/
│   │   ├── DOC_MANIFEST_V1.md
│   │   └── proyect_context.md
│   └── implementation/
│       └── plan de accion_v1.md
└── traceability/
    ├── DOCUMENT_DEPENDENCIES.md
    ├── DOCUMENT_INDEX.md
    └── PROMPT_TRACEABILITY.md
```

---

# 4. Reading Order

To ensure full contextual comprehension without violating architectural constraints, new developers and AI coding agents MUST read the documentation in the following deterministic sequence:

| Step | Document | Purpose & Technical Rationale |
| :---: | :--- | :--- |
| **1** | [`documentation/MANIFEST.md`](file:///home/ortega/Documentos/bstg/documentation/MANIFEST.md) | **Master Index**: Understand the repository structure, Single Sources of Truth, and governance hierarchy. |
| **2** | [`AGENTS.md`](file:///home/ortega/Documentos/bstg/AGENTS.md) | **Engineering Rulebook**: Learn mandatory operational constraints, Clean Architecture rules, Pydantic v2 immutability, numerical stability requirements, and Phase 0 restrictions. |
| **3** | [`PROJECT_STATUS.md`](file:///home/ortega/Documentos/bstg/PROJECT_STATUS.md) | **Project Checkpoint**: Verify current maturity, Phase 0 completion, active Architecture Freeze state, and Phase 1 objectives. |
| **4** | [`DECISIONS.md`](file:///home/ortega/Documentos/bstg/DECISIONS.md) | **Architecture Decision Records**: Review historical ADRs (ADR-000 to ADR-005) establishing key trade-offs and structural choices. |
| **5** | [`documentation/architecture/DSM.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DSM.md) | **Mathematical Source of Truth**: Internalize core formulations for empirical salary estimation, conditional transition probabilities, Bayesian variance aggregation, ROI edge scoring, and path optimization. |
| **6** | [`documentation/architecture/H0_DOMAIN_DESIGN.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/H0_DOMAIN_DESIGN.md) | **Domain Design Specification**: Examine pure domain entities (`JobVacancy`, `SkillNode`, `SkillEdge`, `TransitionPath`), value objects, and infrastructure decoupling invariants. |
| **7** | [`documentation/architecture/DATA_CONTRACTS.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DATA_CONTRACTS.md) | **Data Contracts Specification**: Understand raw extraction (`RawJobResource`), parsing (`ExtractedJob`), canonicalization (`CanonicalJob`), and domain mapping rules governing multi-platform crawlers. |
| **8** | Milestone Specifications (`H1` ➔ `H5`) | **Module Implementations**: Read `H1_SYNTHETIC_DATASET.md`, `H2_MATHEMATICAL_ENGINE.md`, `H3_GRAPH_ENGINE.md`, `H4_PATH_OPTIMIZER.md`, and `H5_STATISTICAL_VALIDATION.md` in chronological sequence. |
| **9** | Audit Reports Suite | **Quality Verification**: Review `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`, `Execution_and_Test_Report_v1.md`, and `H0_Domain_ORM_Decoupling_Audit_Report.md`. |
| **10**| Traceability Matrices | **Governance Verification**: Consult `DOCUMENT_INDEX.md`, `DOCUMENT_DEPENDENCIES.md`, and `PROMPT_TRACEABILITY.md` when conducting change impact analysis. |

---

# 5. Single Sources of Truth

In accordance with BSTG engineering principles, specific specifications serve as the absolute, non-negotiable **Single Source of Truth (SSoT)** for their respective domain areas. If any code implementation or secondary document conflicts with an SSoT, **the SSoT always wins**.

```
                                  ┌───────────────────────────┐
                                  │      DSM.md (Math)        │
                                  └─────────────┬─────────────┘
                                                │
         ┌──────────────────────────────┼──────────────────────────────┐
         ▼                              ▼                              ▼
┌─────────────────┐            ┌─────────────────┐            ┌─────────────────┐
│   AGENTS.md     │            │H0_DOMAIN_DESIGN │            │ DATA_CONTRACTS  │
│(Coding Rules)   │            │ (Domain Models) │            │ (Data Pipeline) │
└─────────────────┘            └─────────────────┘            └─────────────────┘
```

### 5.1 Authoritative Specifications Matrix

1. **[`documentation/architecture/DSM.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DSM.md) — Mathematical Model SSoT**
   - *Governs:* All mathematical formulations, empirical salary estimators, Bayesian uncertainty aggregation formulas, conditional probability calculations, hybrid edge weight scoring, Z-score formulas, and path optimization equations.
   - *Hierarchy Rule:* Overrides all code, comments, test assertions, or specifications in `documentation/mathematics/`.

2. **[`AGENTS.md`](file:///home/ortega/Documentos/bstg/AGENTS.md) — Engineering & AI Governance SSoT**
   - *Governs:* Clean Architecture layer boundaries, domain immutability rules, Phase 0 local scope constraints, testing rules, coding styles, numerical stability guidelines, and modification policies.
   - *Hierarchy Rule:* Overrides general software engineering preferences or AI default behaviors.

3. **[`DECISIONS.md`](file:///home/ortega/Documentos/bstg/DECISIONS.md) — Architectural Decisions SSoT**
   - *Governs:* Record of historical ADRs (ADR-000 through ADR-005), system boundaries, entity immutability choices, local mock data strategy, and domain/ORM decoupling rules.

4. **[`documentation/architecture/H0_DOMAIN_DESIGN.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/H0_DOMAIN_DESIGN.md) — Pure Domain Schema SSoT**
   - *Governs:* `src/domain/` entity structures, Value Objects, Pydantic v2 immutability, `frozenset` usage for skill collections, and decoupling from database schemas.

5. **[`documentation/architecture/DATA_CONTRACTS.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DATA_CONTRACTS.md) — Acquisition & Normalization SSoT**
   - *Governs:* Pipeline data schemas (`SearchResult`, `RawJobResource`, `ExtractedJob`, `CanonicalJob`), skill transformation contracts, missing data policies (salary NULL handling), and multi-platform adapter interface contracts.

6. **[`documentation/architecture/adapters/OCC_API.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/OCC_API.md) — OCC Platform API SSoT**
   - *Governs:* Reverse engineered OCC Mundial endpoints, query parameter schemas, SSR pagination mechanics, and JSON payload structures for OCC crawlers.

7. **[`PROJECT_STATUS.md`](file:///home/ortega/Documentos/bstg/PROJECT_STATUS.md) — Project State SSoT**
   - *Governs:* Active milestone execution state, completed Phase 0 status, test suite results, and phase transition readiness.

8. **[`traceability/DOCUMENT_DEPENDENCIES.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_DEPENDENCIES.md) — Dependency Graph SSoT**
   - *Governs:* Inter-document dependency relationships, directional coupling, and change impact matrices.

9. **[`traceability/PROMPT_TRACEABILITY.md`](file:///home/ortega/Documentos/bstg/traceability/PROMPT_TRACEABILITY.md) — Prompt Lineage SSoT**
   - *Governs:* Lineage links between AI prompt files in `prompts/` and synthesized documentation artifacts in `documentation/`.

10. **[`documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md) — Phase 1 Acquisition Architecture SSoT**
    - *Governs:* Phase 1 OCC acquisition pipeline architecture, Clean Architecture adapter/application boundary, capability-based acquisition, raw JSONL preservation, HTTP 4xx retry matrix, and normalizer design.

---

# 6. Documentation Catalog

The following table catalogs all **30** Markdown documentation files present in the BSTG repository:

| Document | Location | Purpose | Category | Status | Version | SSoT |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **`AGENTS.md`** | `/` | Operational guide & engineering rulebook for AI agents | Project Management | Active | NOT DOCUMENTED | **Yes** |
| **`DECISIONS.md`** | `/` | Architecture Decision Records (ADRs) | Architecture | Active | NOT DOCUMENTED | **Yes** |
| **`PROJECT_STATUS.md`** | `/` | Master project checkpoint & Phase 0 status report | Project Management | Phase 0 Frozen | NOT DOCUMENTED | **Yes** |
| **`README.md`** | `/` | Repository introduction & onboarding guide | Project Management | Active | NOT DOCUMENTED | No |
| **`TASKS.md`** | `/` | Phase 0 & Phase 1 operational task checklist | Project Management | Active | NOT DOCUMENTED | No |
| **`MANIFEST.md`** | `documentation/` | Master documentation index & architecture roadmap | Governance | Operational | 1.0.0 | **Yes** |
| **`DSM.md`** | `documentation/architecture/` | Mathematical Specification Document | Mathematics | Frozen | 1.1.0-Fase0 | **Yes** |
| **`H0_DOMAIN_DESIGN.md`** | `documentation/architecture/` | Pure domain entities & immutability specification | Architecture | Approved | NOT DOCUMENTED | **Yes** |
| **`DATA_CONTRACTS.md`** | `documentation/architecture/` | Multi-platform pipeline data contracts | Adapter Specifications | Draft | 2.0.0-draft | **Yes** |
| **`OCC_API.md`** | `documentation/architecture/adapters/` | OCC Mundial reverse engineering specs | Adapter Specifications | Draft | 0.1.0 | **Yes** |
| **`PHASE1_CRAWLER_ARCHITECTURE.md`** | `documentation/architecture/adapters/` | Phase 1 OCC acquisition architecture | Adapter Specifications | Approved | 1.0.0 | **Yes** |
| **`Audit_Report_v1.md`** | `documentation/audits/` | Architecture & math re-audit report | Audits | Resolved | 1.1.0 | No |
| **`Complete_Specification_Conformance_Audit.md`** | `documentation/audits/` | Line-by-line DSM conformance audit | Audits | Verified | NOT DOCUMENTED | No |
| **`Execution_and_Test_Report_v1.md`** | `documentation/audits/` | Phase 0 30/30 test suite verification report | Audits | Passed | 1.0 | No |
| **`H0_Domain_ORM_Decoupling_Audit_Report.md`** | `documentation/audits/` | Domain vs ORM decoupling audit report | Audits | Approved | NOT DOCUMENTED | No |
| **`PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`** | `documentation/implementation/` | Debian PostgreSQL setup & DDL troubleshooting | Implementation Guides | Operational | NOT DOCUMENTED | No |
| **`H1_SYNTHETIC_DATASET.md`** | `documentation/mathematics/` | Milestone H1 synthetic dataset specification | Mathematics | Approved | NOT DOCUMENTED | **Yes** |
| **`H2_MATHEMATICAL_ENGINE.md`** | `documentation/mathematics/` | Milestone H2 calculation engine specification | Mathematics | Approved | NOT DOCUMENTED | **Yes** |
| **`H3_GRAPH_ENGINE.md`** | `documentation/mathematics/` | Milestone H3 directed graph engine spec | Mathematics | Approved | NOT DOCUMENTED | **Yes** |
| **`H4_PATH_OPTIMIZER.md`** | `documentation/mathematics/` | Milestone H4 path optimizer specification | Mathematics | Approved | NOT DOCUMENTED | **Yes** |
| **`H5_STATISTICAL_VALIDATION.md`** | `documentation/mathematics/` | Milestone H5 simulation & validation spec | Mathematics | Approved | NOT DOCUMENTED | **Yes** |
| **`README.md`** | `prompts/` | Directory documentation placeholder | Prompts | Placeholder | UNKNOWN | No |
| **`prompt_to_PROJECT_STATUS_V1.md`** | `prompts/audits/` | AI prompt directive for `PROJECT_STATUS.md` v1 | Prompts | Preserved | v1 | No |
| **`prompt_to_PROJECT_STATUS_V2.md`** | `prompts/audits/` | AI prompt directive for `PROJECT_STATUS.md` v2 | Prompts | Preserved | v2 | No |
| **`DOC_MANIFEST_V1.md`** | `prompts/documentation/` | AI prompt directive for `MANIFEST.md` | Prompts | Preserved | V1 | No |
| **`proyect_context.md`** | `prompts/documentation/` | Context prompt for Architecture Freeze | Prompts | Preserved | NOT DOCUMENTED | No |
| **`plan de accion_v1.md`** | `prompts/implementation/` | Implementation prompt for Phase 1 Freeze | Prompts | Preserved | v1 | No |
| **`DOCUMENT_DEPENDENCIES.md`** | `traceability/` | Document dependency graph & impact matrix | Traceability | Operational | 1.0.0 | **Yes** |
| **`DOCUMENT_INDEX.md`** | `traceability/` | Master documentation path index | Traceability | Operational | 1.0.0 | **Yes** |
| **`PROMPT_TRACEABILITY.md`** | `traceability/` | AI prompt lineage traceability map | Traceability | Operational | 1.0.0 | **Yes** |

---

# 7. Documentation Dependencies

The documentation across the BSTG repository forms a strict **Directed Acyclic Graph (DAG)**. Changes flow downward from mathematical roots (`DSM.md`) and operational rulebooks (`AGENTS.md`) into domain models, adapter contracts, milestone specifications, audit reports, and status trackers.

### 7.1 High-Level Dependency Graph

```
                       ┌────────────────────────┐
                       │   AGENTS.md (Rules)    │
                       └───────────┬────────────┘
                                   │
                                   ▼
                       ┌────────────────────────┐
                       │   DSM.md (Math Root)   │
                       └───────────┬────────────┘
                                   │
         ┌─────────────────────────┼─────────────────────────┐
         ▼                         ▼                         ▼
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│H0_DOMAIN_DESIGN │       │ DATA_CONTRACTS  │       │   DECISIONS.md  │
└────────┬────────┘       └────────┬────────┘       └─────────────────┘
         │                         │
         ├────────────────┐        ▼
         ▼                ▼  ┌──────────┐
┌─────────────────┐  ┌───────┴────────┐ │ OCC_API  │
│   H1_SYNTHETIC  │  │  JobVacancy    │ └──────────┘
└────────┬────────┘  │ (Domain Entity)│
         │           └────────────────┘
         ▼
┌─────────────────┐
│ H2_MATH_ENGINE  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ H3_GRAPH_ENGINE │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│H4_PATH_OPTIMIZER│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ H5_STATISTICAL  │
└────────┬────────┘
         │
         ▼
┌──────────────────────────────────────────────────────────┐
│                      AUDIT REPORTS                       │
│  (Audit_Report_v1, Complete_Spec_Audit, Test_Report,     │
│   H0_ORM_Decoupling_Audit)                               │
└────────────────────────────┬─────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────┐
│                    PROJECT_STATUS.md                     │
└──────────────────────────────────────────────────────────┘
```

### 7.2 Dependency & Change Impact Summary

1. **Root Nodes (`DSM.md`, `AGENTS.md`):** Zero upstream dependencies. Modifying `DSM.md` impacts virtually all downstream modules (`H0` through `H5`, `DATA_CONTRACTS.md`, all audits).
2. **Domain Core (`H0_DOMAIN_DESIGN.md`):** Depends on `DSM.md`. Impacts `H1`, `H2`, `H3`, `DATA_CONTRACTS.md`, and decoupling audits.
3. **Adapter Specifications (`DATA_CONTRACTS.md`, `OCC_API.md`):** `DATA_CONTRACTS.md` depends on `H0_DOMAIN_DESIGN.md` and `DSM.md`. `OCC_API.md` depends on `DATA_CONTRACTS.md`.
4. **Milestone Pipeline (`H1` ➔ `H2` ➔ `H3` ➔ `H4` ➔ `H5`):** Sequential dependency chain where each milestone specification builds directly upon the outputs of preceding milestones.
5. **Terminal Nodes (Audit Reports & Checkpoints):** Leaf nodes that consume upstream specifications for compliance verification. Changing an audit report has zero impact on core system specs.

---

# 8. Prompt Traceability

As an AI-driven scientific software engineering repository, BSTG tracks the lineage connecting synthesized documentation assets to source prompt directives.

| Generated Document | Prompt File | Relationship Status | Notes |
| :--- | :--- | :---: | :--- |
| **`documentation/MANIFEST.md`** | `prompts/documentation/DOC_MANIFEST_V1.md` | Preserved | Source prompt file preserved in `prompts/documentation/`. |
| **`PROJECT_STATUS.md`** | `prompts/audits/prompt_to_PROJECT_STATUS_V1.md`<br>`prompts/audits/prompt_to_PROJECT_STATUS_V2.md` | Preserved | Prompts for v1 creation and v2 audit reconstruction preserved. |
| **`DATA_CONTRACTS.md` (v2.0.0-draft)** | `prompts/implementation/plan de accion_v1.md` | Preserved | Phase 1 Architecture Freeze directive preserved in `prompts/implementation/`. |
| **`OCC_API.md`** | `prompts/implementation/plan de accion_v1.md` | Preserved | Directives for OCC reverse engineering preserved within `plan de accion_v1.md`. |
| **`DOCUMENT_INDEX.md`** | In-Session Prompt | Preserved | Generated via active governance session prompt. |
| **`DOCUMENT_DEPENDENCIES.md`**| In-Session Prompt | Preserved | Generated via active governance session prompt. |
| **`PROMPT_TRACEABILITY.md`** | In-Session Prompt | Preserved | Generated via active governance session prompt. |
| **`AGENTS.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`DECISIONS.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`README.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`TASKS.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`DSM.md`** | `UNKNOWN` | NOT REGISTERED | Original synthesis prompt for DSM v1.1.0 was not saved in `prompts/`. |
| **`H0_DOMAIN_DESIGN.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`Audit_Report_v1.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`Complete_Spec_Audit.md`**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`Execution_and_Test_Report.md`**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H0_ORM_Decoupling_Audit.md``**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`PostgreSQL_Guide.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H1_SYNTHETIC_DATASET.md`**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H2_MATHEMATICAL_ENGINE.md`**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H3_GRAPH_ENGINE.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H4_PATH_OPTIMIZER.md`** | `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`H5_STATISTICAL_VALIDATION.md`**| `UNKNOWN` | NOT REGISTERED | Source prompt text was not persisted in `prompts/` at creation time. |
| **`prompts/README.md`** | None | NOT REGISTERED | Placeholder file (0 bytes). |

---

# 9. Documentation Coverage Assessment

An empirical assessment of the repository's documentation health reveals the following strengths, gaps, and risks:

### 9.1 Well-Documented Areas
- **Mathematical Specification (`DSM.md`):** Complete, rigorous mathematical foundation covering empirical salary estimators, Bayesian variance aggregation, and path optimization equations.
- **Phase 0 Implementation & Audits (`H0`–`H5`, Audits):** Exhaustive specification of pure domain entities, graph construction, Dijkstra optimization, unit test verification (30/30 tests), and domain/ORM decoupling audits.
- **Data Acquisition Contracts (`DATA_CONTRACTS.md` v2.0.0-draft):** High-quality schemas for raw job resources, extracted jobs, canonical jobs, and skill normalization.
- **Governance & Traceability (`traceability/`):** Complete path indexing, dependency graph matrix, and prompt lineage map.

### 9.2 Areas Lacking Documentation
- **Playwright Crawler Implementation Specification:** While `DATA_CONTRACTS.md` and `OCC_API.md` establish contracts, the concrete Playwright acquisition worker specification (HTML storage, proxy rotation, error handling) remains in draft phase.
- **PostgreSQL Persistence Adapters (Phase 2):** Database DDL setup is documented in `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`, but SQLAlchemy ORM entity mapping specs do not yet exist.

### 9.3 Placeholder Files & Missing Metadata
- **`prompts/README.md`:** 0-byte placeholder file requiring documentation or populated guidelines.
- **Missing Version Identifiers:** 17 out of 29 Markdown documents lack explicit semantic versioning header blocks.

### 9.4 Unregistered Prompt Lineage
- **Traceability Debt:** 17 out of 29 documents (68%) were synthesized by AI agents whose source prompts were not persisted in `prompts/` at creation time.

---

# 10. Maintenance Guidelines

To keep the documentation synchronized, authoritative, and audit-compliant as the BSTG repository evolves into Phase 1 and beyond, all software architects and AI agents MUST adhere to the following maintenance conventions:

### 10.1 Rules for Creating New Documents
1. **Directory Classification:** Place new documents strictly within their designated functional directory (`documentation/architecture/`, `documentation/audits/`, `documentation/implementation/`, `documentation/mathematics/`, or `traceability/`). Do not pollute the root directory.
2. **Standard Frontmatter Header:** Include a standard metadata header block at the top of every document:
   ```markdown
   > **System:** Bayesian Skill Transition Graph (BSTG)  
   > **Layer:** [Architecture | Mathematics | Adapter | Audit | Implementation | Governance]  
   > **Specification Version:** [x.y.z]  
   > **Status:** [Draft | Operational | Approved | Frozen]  
   > **Last Update:** [Month Year]  
   ```

### 10.2 Versioning & Single Source of Truth Preservation
1. **Semantic Versioning:** Version numbers MUST follow Semantic Versioning (`vMAJOR.MINOR.PATCH`).
2. **Architecture Freeze Policy:** Never modify an SSoT document (e.g., `DSM.md`, `DATA_CONTRACTS.md`) during active implementation without prior architecture review and version increment.
3. **Conflict Resolution:** If a new specification conflicts with `DSM.md`, `DSM.md` takes absolute precedence unless an official mathematical update is approved.

### 10.3 Prompt Registration & Lineage Preservation
1. **Mandatory Prompt Saving:** Prior to executing an AI prompt to synthesize a new document or architecture spec, save the prompt text as a Markdown file in `prompts/` under the matching category subdirectory (e.g., `prompts/architecture/`, `prompts/implementation/`).
2. **Update Traceability Matrix:** Every new generated document MUST be registered in [`traceability/PROMPT_TRACEABILITY.md`](file:///home/ortega/Documentos/bstg/traceability/PROMPT_TRACEABILITY.md) linking it to its saved prompt file.

### 10.4 Maintaining Index Synchronization
1. **Update MANIFEST.md:** Whenever a Markdown file is added, moved, or deprecated, update [`documentation/MANIFEST.md`](file:///home/ortega/Documentos/bstg/documentation/MANIFEST.md), [`traceability/DOCUMENT_INDEX.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_INDEX.md), and [`traceability/DOCUMENT_DEPENDENCIES.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_DEPENDENCIES.md) within the same commit.
