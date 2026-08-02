# PROMPT_TRACEABILITY.md — Prompt Lineage & AI Traceability Map

> **System:** Bayesian Skill Transition Graph (BSTG)  
> **Layer:** Traceability & Governance  
> **Specification Version:** 1.0.0  
> **Status:** Operational  
> **Last Update:** August 2026  

---

# 1. Purpose

This document provides complete **prompt lineage traceability** for all documentation, specification, audit, and architecture assets in the BSTG repository.

As an AI-driven scientific software engineering project, BSTG artifacts are synthesized through structured AI prompts. This matrix records the exact prompt sources, local file paths, preservation states, and coverage levels for every document. Where source prompts were not persisted in the repository at creation time, they are explicitly marked as `UNKNOWN` in compliance with strict audit non-invention policies.

---

# 2. Prompt Traceability Matrix

| Generated Document | Prompt Used | Prompt Path | Status | Coverage | Notes |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **`AGENTS.md`** | Operational Rules & Agent Directives Prompt | `UNKNOWN` | Missing | UNKNOWN | Core operational rulebook for AI agents. Prompt file not preserved in `prompts/`. |
| **`DECISIONS.md`** | Architecture Decision Records (ADR) Prompt | `UNKNOWN` | Missing | UNKNOWN | ADR compilation. Prompt file not preserved in `prompts/`. |
| **`PROJECT_STATUS.md`** | Master Status & Milestone Tracking Prompt | `UNKNOWN` | Missing | UNKNOWN | Status dashboard for Phase 0. Prompt file not preserved. |
| **`README.md`** | Repository Introduction & Overview Prompt | `UNKNOWN` | Missing | UNKNOWN | Main project README. Prompt file not preserved. |
| **`TASKS.md`** | Task Checklist Generation Prompt | `UNKNOWN` | Missing | UNKNOWN | Task checklist. Prompt file not preserved. |
| **`DSM.md`** | Mathematical Specification (DSM v1.1.0) Prompt | `UNKNOWN` | Missing | UNKNOWN | Mathematical source of truth. Original synthesis prompt not saved in `prompts/`. |
| **`H0_DOMAIN_DESIGN.md`** | Domain Design & Pydantic Immutability Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H0 design doc. Prompt file not saved in `prompts/`. |
| **`DATA_CONTRACTS.md` (v1.0.0)** | HTML Data Contracts Specification Prompt | `UNKNOWN` | Missing | UNKNOWN | Original HTML data contracts prompt. Not saved. |
| **`DATA_CONTRACTS.md` (v2.0.0-draft)** | Data Contracts Re-architecture Prompt | `prompts/implementation/plan de accion_v1.md` | Preserved | Full | Prompt directive for Architecture Freeze & multi-platform contracts. |
| **`OCC_API.md`** | OCC Reverse Engineering Directives Prompt | `prompts/implementation/plan de accion_v1.md` | Preserved | Partial | Directives contained within `plan de accion_v1.md`. |
| **`Audit_Report_v1.md`** | Architecture & Math Re-Audit Prompt | `UNKNOWN` | Missing | UNKNOWN | Post-remediation audit report. Prompt not preserved. |
| **`Complete_Spec_Audit.md`** | Complete Specification Conformance Audit Prompt | `UNKNOWN` | Missing | UNKNOWN | Exhaustive line-by-line DSM audit report. Prompt not preserved. |
| **`Execution_and_Test_Report.md`** | Test Suite Verification & Execution Report Prompt | `UNKNOWN` | Missing | UNKNOWN | Phase 0 30/30 test pass report. Prompt not preserved. |
| **`H0_ORM_Decoupling_Audit.md`** | Domain vs ORM Decoupling Audit Prompt | `UNKNOWN` | Missing | UNKNOWN | Decoupling audit report. Prompt not preserved. |
| **`PostgreSQL_Guide.md`** | Debian PostgreSQL Setup & Troubleshooting Prompt | `UNKNOWN` | Missing | UNKNOWN | Database initialization guide. Prompt not preserved. |
| **`H1_SYNTHETIC_DATASET.md`** | Synthetic Dataset Generator Spec Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H1 specification. Prompt not preserved. |
| **`H2_MATHEMATICAL_ENGINE.md`** | Pure Math Calculation Engine Spec Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H2 specification. Prompt not preserved. |
| **`H3_GRAPH_ENGINE.md`** | Directed Graph Builder Spec Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H3 specification. Prompt not preserved. |
| **`H4_PATH_OPTIMIZER.md`** | Learning Path Optimizer Spec Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H4 specification. Prompt not preserved. |
| **`H5_STATISTICAL_VALIDATION.md`**| Statistical Simulation & Validation Spec Prompt | `UNKNOWN` | Missing | UNKNOWN | Milestone H5 specification. Prompt not preserved. |
| **`documentation/MANIFEST.md`**| None (Empty File) | `UNKNOWN` | Missing | None | Empty file (0 bytes). |
| **`prompts/README.md`** | None (Empty File) | `UNKNOWN` | Missing | None | Empty file (0 bytes). |
| **`DOCUMENT_INDEX.md`** | Master Index & Documentation Inventory Prompt | In-Session Prompt | Preserved | Full | Current prompt session log. |
| **`DOCUMENT_DEPENDENCIES.md`**| Document Dependency Graph & Matrix Prompt | In-Session Prompt | Preserved | Full | Current prompt session log. |
| **`PROMPT_TRACEABILITY.md`** | Prompt Lineage & Governance Map Prompt | In-Session Prompt | Preserved | Full | Current prompt session log. |

---

# 3. AI-Generated Documents with Unpreserved Prompts

The audit identifies that **17 out of 25 documents** (68% of the repository's documentation) were generated by structured AI agent prompts whose source text was **NOT preserved** in the `prompts/` directory at execution time:

1. `AGENTS.md`
2. `DECISIONS.md`
3. `PROJECT_STATUS.md`
4. `README.md`
5. `TASKS.md`
6. `documentation/architecture/DSM.md`
7. `documentation/architecture/H0_DOMAIN_DESIGN.md`
8. `documentation/audits/Audit_Report_v1.md`
9. `documentation/audits/Complete_Specification_Conformance_Audit.md`
10. `documentation/audits/Execution_and_Test_Report_v1.md`
11. `documentation/audits/H0_Domain_ORM_Decoupling_Audit_Report.md`
12. `documentation/implementation/PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`
13. `documentation/mathematics/H1_SYNTHETIC_DATASET.md`
14. `documentation/mathematics/H2_MATHEMATICAL_ENGINE.md`
15. `documentation/mathematics/H3_GRAPH_ENGINE.md`
16. `documentation/mathematics/H4_PATH_OPTIMIZER.md`
17. `documentation/mathematics/H5_STATISTICAL_VALIDATION.md`

### Traceability Risk Analysis
Without preserved source prompts, future engineers cannot re-evaluate the exact initial constraints, prompt personas, or contextual instructions that led to these documents.

---

# 4. Recommendations for Future Prompt Traceability

To ensure 100% prompt reproducibility and auditability in future sytem development phases (Phase 1 through Phase 4), the following rules MUST be adopted:

### Recommendation 1: Mandatory Prompt Commit Policy
Before initiating any AI code or documentation generation task, the prompt string MUST be saved as a markdown file inside `prompts/` under the appropriate category subdirectory:
- `prompts/architecture/`
- `prompts/implementation/`
- `prompts/audits/`
- `prompts/mathematics/`

### Recommendation 2: Standardized Prompt Frontmatter Header
Every prompt saved in `prompts/` MUST include standard metadata YAML frontmatter:
```yaml
---
prompt_id: PRM-2026-08-01
target_document: documentation/architecture/DATA_CONTRACTS.md
author: Lead Software Architect
date: 2026-08-02
agent_model: Gemini 3.6 Flash / Claude 3.5 Sonnet
status: Executed
---
```

### Recommendation 3: Automated Traceability Verification
Integrate a pre-commit check or CI script that validates that any new file generated in `documentation/` has a corresponding prompt file listed in `traceability/PROMPT_TRACEABILITY.md`.

### Recommendation 4: Cleanup of Empty Files
Deprecate or populate 0-byte placeholder files (`prompts/README.md`, `documentation/MANIFEST.md`) to prevent false-positive orphan file flags in automated repository linters.
