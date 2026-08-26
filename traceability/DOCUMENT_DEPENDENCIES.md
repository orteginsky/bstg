# DOCUMENT_DEPENDENCIES.md — Document Dependency Graph & Impact Matrix

> **System:** Bayesian Skill Transition Graph (BSTG)  
> **Layer:** Traceability & Governance  
> **Specification Version:** 1.0.0  
> **Status:** Operational  
> **Last Update:** August 2026  

---

# 1. Purpose

This document defines the **formal document dependency graph** and **impact matrix** for all documentation assets across the BSTG repository. 

It establishes explicit directional relationships (*Depends on*, *Is referenced by*, *Related to*) justified strictly by empirical evidence found within document contents. This governance graph enables software architects and engineering teams to determine change propagation, evaluate coupling levels, and conduct impact analysis prior to modifying documentation or core system components.

---

# 2. Document Dependency Graph (ASCII Visualization)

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

---

# 3. Individual Document Dependency Specifications

### 3.1 `DSM.md`
- **Depends on:** `NO EVIDENCE FOUND` (Root Mathematical Specification)
- **Is referenced by:** `AGENTS.md`, `DECISIONS.md`, `H0_DOMAIN_DESIGN.md`, `H2_MATHEMATICAL_ENGINE.md`, `H5_STATISTICAL_VALIDATION.md`, `DATA_CONTRACTS.md`, `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`, `Execution_and_Test_Report_v1.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `PROJECT_STATUS.md`, `plan de accion_v1.md`
- **Related to:** `README.md`

### 3.2 `AGENTS.md`
- **Depends on:** `DSM.md` (Explicitly references DSM as mathematical source of truth)
- **Is referenced by:** `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`, `Execution_and_Test_Report_v1.md`
- **Related to:** `DECISIONS.md`

### 3.3 `DECISIONS.md`
- **Depends on:** `DSM.md` (Imforces Phase 0 scope and Clean Architecture decoupling)
- **Is referenced by:** `Complete_Specification_Conformance_Audit.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `PROJECT_STATUS.md`
- **Related to:** `AGENTS.md`, `H0_DOMAIN_DESIGN.md`

### 3.4 `H0_DOMAIN_DESIGN.md`
- **Depends on:** `DSM.md` (Formally maps mathematical entities $h \in H_p, t \in T_p, e \in E$ to Pydantic models)
- **Is referenced by:** `H1_SYNTHETIC_DATASET.md`, `H2_MATHEMATICAL_ENGINE.md`, `H3_GRAPH_ENGINE.md`, `DATA_CONTRACTS.md`, `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `PROJECT_STATUS.md`
- **Related to:** `DECISIONS.md`

### 3.5 `DATA_CONTRACTS.md`
- **Depends on:** `H0_DOMAIN_DESIGN.md` (Maps `CanonicalJob` into domain entity `JobVacancy`), `DSM.md` (Aligns missing data NULL policy with Bayesian estimators)
- **Is referenced by:** `OCC_API.md`, `plan de accion_v1.md`, `DOCUMENT_INDEX.md`
- **Related to:** `OCC_API.md`

### 3.6 `OCC_API.md`
- **Depends on:** `DATA_CONTRACTS.md` (Normative: Conforms to `RawJobResource` and `ExtractedJob` raw extraction schemas)
- **Is referenced by:** `PHASE1_CRAWLER_ARCHITECTURE.md`, `plan de accion_v1.md`
- **Related to:** `DATA_CONTRACTS.md`

### 3.7 `PHASE1_CRAWLER_ARCHITECTURE.md`
- **Depends on:** `DATA_CONTRACTS.md` (Normative: Schema specs for data acquisition lifecycle), `OCC_API.md` (Conceptual: OCC endpoint structure), `AGENTS.md` (Normative: Clean Architecture boundaries), `DECISIONS.md` (Normative: ADR-005/ADR-006 capability-based acquisition and normalization decoupling)
- **Is referenced by:** `PROJECT_STATUS.md`, `MANIFEST.md`, `DOCUMENT_INDEX.md`
- **Related to:** `DATA_CONTRACTS.md`, `OCC_API.md`

### 3.8 Milestone Sequence (`H1` ➔ `H2` ➔ `H3` ➔ `H4` ➔ `H5`)
- **`H1_SYNTHETIC_DATASET.md`**: Depends on `H0_DOMAIN_DESIGN.md`. Referenced by `H2_MATHEMATICAL_ENGINE.md`, `Audit_Report_v1.md`, `PROJECT_STATUS.md`.
- **`H2_MATHEMATICAL_ENGINE.md`**: Depends on `DSM.md`, `H0_DOMAIN_DESIGN.md`, `H1_SYNTHETIC_DATASET.md`. Referenced by `H3_GRAPH_ENGINE.md`, `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`.
- **`H3_GRAPH_ENGINE.md`**: Depends on `H0_DOMAIN_DESIGN.md`, `H2_MATHEMATICAL_ENGINE.md`. Referenced by `H4_PATH_OPTIMIZER.md`, `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`.
- **`H4_PATH_OPTIMIZER.md`**: Depends on `H3_GRAPH_ENGINE.md`. Referenced by `H5_STATISTICAL_VALIDATION.md`, `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`.
- **`H5_STATISTICAL_VALIDATION.md`**: Depends on `DSM.md`, `H4_PATH_OPTIMIZER.md`. Referenced by `Audit_Report_v1.md`, `Execution_and_Test_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`.

### 3.9 Audit Reports Suite
- **`Audit_Report_v1.md`**: Depends on `DSM.md`, `AGENTS.md`, `H0`–`H5`. Referenced by `PROJECT_STATUS.md`.
- **`Complete_Specification_Conformance_Audit.md`**: Depends on `DSM.md`, `AGENTS.md`, `DECISIONS.md`, `H0`–`H5`. Referenced by `PROJECT_STATUS.md`.
- **`Execution_and_Test_Report_v1.md`**: Depends on `AGENTS.md`, `DSM.md`, `H0`–`H5` implementation. Referenced by `PROJECT_STATUS.md`.
- **`H0_Domain_ORM_Decoupling_Audit_Report.md`**: Depends on `H0_DOMAIN_DESIGN.md`, `DECISIONS.md`, `DSM.md`. Referenced by `PROJECT_STATUS.md`.

### 3.10 Standalone & Governance Documents
- **`PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`**: Depends on `NO EVIDENCE FOUND`. Referenced by `PROJECT_STATUS.md`.
- **`documentation/MANIFEST.md`**: Depends on all architecture, math, audit, and traceability documents (Traceability: Master index & DAG roadmap).
- **`prompts/README.md`**: Empty placeholder file. `NO DEPENDENCIES FOUND`.
- **`prompts/implementation/plan de accion_v1.md`**: Depends on `DSM.md`, `H0`–`H5`, `DATA_CONTRACTS.md`, `OCC_API.md`. Referenced by `PROMPT_TRACEABILITY.md`.

---

# 4. Document Dependency & Impact Matrix

| Document | Depends On (Upstream) | Impacts / Is Referenced By (Downstream) | Coupling Level |
| :--- | :--- | :--- | :---: |
| **`DSM.md`** | None (Root Math Spec) | `AGENTS.md`, `H0_DOMAIN_DESIGN.md`, `H2_MATH_ENGINE`, `H5_STATISTICAL`, `DATA_CONTRACTS.md`, All Audits, `PROJECT_STATUS.md` | **Critical** |
| **`AGENTS.md`** | `DSM.md` | All Audits, Implementation practices, `PHASE1_CRAWLER_ARCHITECTURE.md` | **Critical** |
| **`H0_DOMAIN_DESIGN.md`** | `DSM.md` | `H1`, `H2`, `H3`, `DATA_CONTRACTS.md`, All Audits, `PROJECT_STATUS.md` | **Critical** |
| **`DATA_CONTRACTS.md`** | `H0_DOMAIN_DESIGN.md`, `DSM.md` | `OCC_API.md`, `PHASE1_CRAWLER_ARCHITECTURE.md`, Normalizers, Adapters | **Critical** |
| **`DECISIONS.md`** | `DSM.md` | `H0_DOMAIN_DESIGN.md`, `PHASE1_CRAWLER_ARCHITECTURE.md`, Audits, `PROJECT_STATUS.md` | **Medium** |
| **`OCC_API.md`** | `DATA_CONTRACTS.md` | `PHASE1_CRAWLER_ARCHITECTURE.md`, OCC Adapters, `plan de accion_v1.md` | **Medium** |
| **`PHASE1_CRAWLER_ARCHITECTURE.md`** | `DATA_CONTRACTS.md`, `OCC_API.md`, `AGENTS.md`, `DECISIONS.md` | OCC Crawlers, `src/adapters/crawler/`, Normalizers, `PROJECT_STATUS.md` | **High** |
| **`H1_SYNTHETIC_DATASET.md`**| `H0_DOMAIN_DESIGN.md` | `H2_MATH_ENGINE`, `src/mock/generator.py`, Audits | **Medium** |
| **`H2_MATHEMATICAL_ENGINE.md`**| `DSM.md`, `H0_DOMAIN_DESIGN.md`, `H1` | `H3_GRAPH_ENGINE`, `src/application/math/`, Audits | **Critical** |
| **`H3_GRAPH_ENGINE.md`** | `H0`, `H2_MATH_ENGINE` | `H4_PATH_OPTIMIZER`, `src/application/graph_engine.py`, Audits | **Critical** |
| **`H4_PATH_OPTIMIZER.md`** | `H3_GRAPH_ENGINE` | `H5_STATISTICAL`, `src/application/optimizer.py`, Audits | **Medium** |
| **`H5_STATISTICAL_VALIDATION.md`**| `DSM.md`, `H4_PATH_OPTIMIZER` | `src/application/simulation.py`, `tests/`, Audits | **Medium** |
| **`Audit_Report_v1.md`** | `DSM.md`, `AGENTS.md`, `H0`–`H5` | `PROJECT_STATUS.md` | **Low** |
| **`Complete_Spec_Audit.md`**| `DSM.md`, `AGENTS.md`, `DECISIONS.md`, `H0`–`H5` | `PROJECT_STATUS.md` | **Low** |
| **`Execution_and_Test_Report.md`**| `AGENTS.md`, `H0`–`H5` | `PROJECT_STATUS.md` | **Low** |
| **`H0_ORM_Decoupling_Audit.md`**| `H0_DOMAIN_DESIGN.md`, `DECISIONS.md` | `PROJECT_STATUS.md` | **Low** |
| **`PostgreSQL_Guide.md`** | None | `PROJECT_STATUS.md` | **Low** |
| **`PROJECT_STATUS.md`** | All Milestones & Audits, `PHASE1_CRAWLER_ARCHITECTURE.md` | Development Roadmap | **Medium** |
| **`README.md`** | `DSM.md`, `H0`–`H5` | External Developers / Onboarding | **Low** |
| **`TASKS.md`** | `PROJECT_STATUS.md` | Project Execution Tracking | **Low** |
| **`plan de accion_v1.md`** | `DSM.md`, `DATA_CONTRACTS.md`, `OCC_API.md` | Architecture Freeze Execution | **Medium** |
| **`documentation/MANIFEST.md`**| All repository docs | Governance, Onboarding Roadmap | **Medium** |
| **`prompts/README.md`** | None | None (Empty File) | **Isolated** |

---

# 5. Graph Topology Analysis

## 5.1 Central Hub Documents
The following documents act as **Core Architectural Hubs**. Any modification to these specifications propagates across the entire repository:
1. **`DSM.md`**: The mathematical source of truth. Changes force updates to domain models (`H0`), pure math functions (`H2`), graph construction (`H3`), optimizer (`H4`), validation suite (`H5`), and all audit reports.
2. **`H0_DOMAIN_DESIGN.md`**: The domain entity foundation. Changes break `DATA_CONTRACTS.md`, synthetic data generator (`H1`), graph engine (`H3`), and repository mappers.
3. **`AGENTS.md`**: The architectural governance contract. Changes impact development practices and compliance auditing.
4. **`DATA_CONTRACTS.md`**: The data acquisition interface authority. Decouples crawlers from the domain.

## 5.2 Leaf Documents
The following documents are **Terminal Nodes** (Leafs). They consume upstream specifications but do not impact downstream system contracts:
- `Audit_Report_v1.md`
- `Complete_Specification_Conformance_Audit.md`
- `Execution_and_Test_Report_v1.md`
- `H0_Domain_ORM_Decoupling_Audit_Report.md`
- `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`

## 5.3 Isolated Documents
The following files exhibit **zero incoming or outgoing functional dependencies**:
- `documentation/MANIFEST.md` (0-byte empty file)
- `prompts/README.md` (0-byte empty file)

## 5.4 Cycle Analysis
`NO CYCLES DETECTED`. The dependency graph is a strict **Directed Acyclic Graph (DAG)** flowing cleanly from mathematical specifications (`DSM.md`) ➔ domain design (`H0`) ➔ milestone implementations (`H1`–`H5`) ➔ audit reports ➔ project management summaries (`PROJECT_STATUS.md`).

## 5.5 Redundancy Analysis
- **Audit Reports Overlap**: `Audit_Report_v1.md` and `Complete_Specification_Conformance_Audit.md` perform overlapping audits on DSM v1.1.0-Fase0 conformance. `Complete_Specification_Conformance_Audit.md` represents the exhaustive line-by-line audit.
- **Empty Manifests**: `documentation/MANIFEST.md` and `prompts/README.md` contain 0 bytes and provide no value to repository navigation.
