# DOCUMENT_INDEX.md — Master Documentation Index

> **System:** Bayesian Skill Transition Graph (BSTG)  
> **Layer:** Traceability & Governance  
> **Specification Version:** 1.0.0  
> **Status:** Operational  
> **Last Update:** August 2026  

---

# 1. Purpose

This document serves as the **Master Documentation Index** for the **Bayesian Skill Transition Graph (BSTG)** repository. 

It provides a comprehensive inventory of all documentation files, operational guides, mathematical specifications, architectural records, audit reports, and prompt assets stored within the project. Each document is classified by structural location, functional type, versioning state, and primary purpose to ensure complete governance and rapid location of assets.

---

# 2. Document Inventory by Repository Structure

## 2.1 Root Level Documentation (`/`)

### `AGENTS.md`
- **Path:** [`AGENTS.md`](file:///home/ortega/Documentos/bstg/AGENTS.md)
- **Purpose:** Operational guide and engineering rulebook for AI coding agents. Enforces Clean Architecture, domain immutability, mathematical purity, numerical stability, testing rules, and file modification policy.
- **Status:** Operational / Active
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Architecture, Project Management, General

### `DECISIONS.md`
- **Path:** [`DECISIONS.md`](file:///home/ortega/Documentos/bstg/DECISIONS.md)
- **Purpose:** Architecture Decision Records (ADRs). Documents fundamental technical choices including Phase 0 local scope, Clean Architecture layer boundaries, Pydantic v2 immutability, mathematical purity, and domain vs ORM decoupling.
- **Status:** Approved / Active
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Architecture, Project Management

### `PROJECT_STATUS.md`
- **Path:** [`PROJECT_STATUS.md`](file:///home/ortega/Documentos/bstg/PROJECT_STATUS.md)
- **Purpose:** Master status report tracking Phase 0 completion, H0–H5 milestone execution, test coverage, architectural conformance, freeze state, and upcoming Phase 1 acquisition objectives.
- **Status:** Phase 0 Complete / Architecture Freeze
- **Version:** NOT DOCUMENTED
- **Last Update:** July 31, 2026
- **Document Type:** Project Management

### `README.md`
- **Path:** [`README.md`](file:///home/ortega/Documentos/bstg/README.md)
- **Purpose:** Primary repository entry point providing high-level project overview, technical stack, environment setup, execution instructions for tests and simulations, and Phase 0 summary.
- **Status:** Operational
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** General, Project Management

### `TASKS.md`
- **Path:** [`TASKS.md`](file:///home/ortega/Documentos/bstg/TASKS.md)
- **Purpose:** Operational task tracking checklist covering completed Phase 0 implementation steps (H0 through H5), test validations, audits, and planned Phase 1 crawler tasks.
- **Status:** Active
- **Version:** NOT DOCUMENTED
- **Last Update:** July 31, 2026
- **Document Type:** Project Management

---

## 2.2 Architecture Specifications (`documentation/architecture/`)

### `DSM.md`
- **Path:** [`documentation/architecture/DSM.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DSM.md)
- **Purpose:** Mathematical Specification Document (Documento de Especificación Matemática). Defines the core mathematical equations for empirical salary estimation, conditional probabilities, ROI, uncertainty quantification, edge scoring, and path optimization.
- **Status:** Congelado / Aprobado para Implementación
- **Version:** 1.1.0-Fase0
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Architecture

### `H0_DOMAIN_DESIGN.md`
- **Path:** [`documentation/architecture/H0_DOMAIN_DESIGN.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/H0_DOMAIN_DESIGN.md)
- **Purpose:** Formal domain design specification for Milestone H0 (`src/domain/`). Defines pure domain entities, value objects, domain aggregates, immutability rules (Pydantic v2), and decoupling from ORM/infrastructure.
- **Status:** Approved
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Architecture, Implementation

### `DATA_CONTRACTS.md`
- **Path:** [`documentation/architecture/DATA_CONTRACTS.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/DATA_CONTRACTS.md)
- **Purpose:** Official data contracts specification for the multi-platform data acquisition pipeline. Defines schemas for `SearchResult`, `RawJobResource`, `ExtractedJob`, `CanonicalJob`, `JobVacancy`, and skill contracts (`ExtractedSkill`, `CanonicalSkill`, `Domain Skill`).
- **Status:** Draft (Multi-Platform Architecture Freeze)
- **Version:** 2.0.0-draft
- **Last Update:** August 2026
- **Document Type:** Architecture, Adapter, Data Engineering

---

## 2.3 Adapter Specifications (`documentation/architecture/adapters/`)

### `OCC_API.md`
- **Path:** [`documentation/architecture/adapters/OCC_API.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/OCC_API.md)
- **Purpose:** Reverse engineering technical notes for the OCC Mundial platform. Documents publicly observable endpoints, query parameters (`ipo`, `iapo`), SSR search structures, and JSON offer endpoints for data acquisition adapters.
- **Status:** Draft
- **Version:** 0.1.0
- **Last Update:** August 2026
- **Document Type:** Adapter, Architecture

### `PHASE1_CRAWLER_ARCHITECTURE.md`
- **Path:** [`documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md`](file:///home/ortega/Documentos/bstg/documentation/architecture/adapters/PHASE1_CRAWLER_ARCHITECTURE.md)
- **Purpose:** Software architecture specification for Phase 1 OCC data acquisition pipeline. Defines capability-based acquisition, Clean Architecture adapter/application boundary, raw JSONL preservation, HTTP 4xx retry policy, and normalizer design.
- **Status:** Approved / Architecture Freeze (Phase 1)
- **Version:** 1.0.0
- **Last Update:** August 2026
- **Document Type:** Adapter, Architecture

---

## 2.4 Audit Reports (`documentation/audits/`)

### `Audit_Report_v1.md`
- **Path:** [`documentation/audits/Audit_Report_v1.md`](file:///home/ortega/Documentos/bstg/documentation/audits/Audit_Report_v1.md)
- **Purpose:** Architectural re-audit, technical coherence, and mathematical traceability report (Post-Remediation). Evaluates conformance of code implementation against DSM v1.1.0-Fase0 and AGENTS.md rules.
- **Status:** RESUELTO (Resolved)
- **Version:** 1.1.0
- **Last Update:** July 31, 2026
- **Document Type:** Audit

### `Complete_Specification_Conformance_Audit.md`
- **Path:** [`documentation/audits/Complete_Specification_Conformance_Audit.md`](file:///home/ortega/Documentos/bstg/documentation/audits/Complete_Specification_Conformance_Audit.md)
- **Purpose:** Comprehensive specification audit verifying line-by-line mathematical and architectural compliance of `src/` modules against DSM v1.1.0-Fase0.
- **Status:** Verified / 100% Compliant
- **Version:** NOT DOCUMENTED
- **Last Update:** July 31, 2026
- **Document Type:** Audit, Mathematics

### `Execution_and_Test_Report_v1.md`
- **Path:** [`documentation/audits/Execution_and_Test_Report_v1.md`](file:///home/ortega/Documentos/bstg/documentation/audits/Execution_and_Test_Report_v1.md)
- **Purpose:** Execution log and unit/integration test results report for Phase 0 (Milestones H0 through H5). Confirms 100% test pass rate (30/30 tests) and numerical stability verification.
- **Status:** All Milestones Successfully Executed & 100% Tests Passed (30/30)
- **Version:** 1.0
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Audit, Implementation

### `H0_Domain_ORM_Decoupling_Audit_Report.md`
- **Path:** [`documentation/audits/H0_Domain_ORM_Decoupling_Audit_Report.md`](file:///home/ortega/Documentos/bstg/documentation/audits/H0_Domain_ORM_Decoupling_Audit_Report.md)
- **Purpose:** Specific architectural audit confirming complete decoupling between `src/domain/` domain entities and future ORM/persistence adapters, verifying zero external dependency leaks.
- **Status:** Approved / Compliant
- **Version:** NOT DOCUMENTED
- **Last Update:** July 31, 2026
- **Document Type:** Audit, Architecture

---

## 2.5 Implementation Guides (`documentation/implementation/` & Root `documentation/`)

### `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`
- **Path:** [`documentation/implementation/PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`](file:///home/ortega/Documentos/bstg/documentation/implementation/PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md)
- **Purpose:** Step-by-step operational guide for creating, configuring, initializing, and troubleshooting PostgreSQL databases on Debian Linux, including DDL setup and local auth resolution.
- **Status:** Operational Guide
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Implementation, General

### `MANIFEST.md`
- **Path:** [`documentation/MANIFEST.md`](file:///home/ortega/Documentos/bstg/documentation/MANIFEST.md)
- **Purpose:** NOT DOCUMENTED (Empty file — 0 bytes)
- **Status:** EMPTY
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** General

---

## 2.6 Mathematical Milestone Specifications (`documentation/mathematics/`)

### `H1_SYNTHETIC_DATASET.md`
- **Path:** [`documentation/mathematics/H1_SYNTHETIC_DATASET.md`](file:///home/ortega/Documentos/bstg/documentation/mathematics/H1_SYNTHETIC_DATASET.md)
- **Purpose:** Milestone H1 specification. Details the synthetic dataset schema (`mock_data.json`) and generator implementation (`src/mock/generator.py`), including statistical distributions and reproducible random seeds.
- **Status:** Approved / Implemented
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Implementation

### `H2_MATHEMATICAL_ENGINE.md`
- **Path:** [`documentation/mathematics/H2_MATHEMATICAL_ENGINE.md`](file:///home/ortega/Documentos/bstg/documentation/mathematics/H2_MATHEMATICAL_ENGINE.md)
- **Purpose:** Milestone H2 specification. Details pure mathematical functions in `src/application/math/` for empirical salary estimation, variance aggregation, Bayesian uncertainty, conditional probabilities, and ROI edge weights.
- **Status:** Approved / Implemented
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Architecture

### `H3_GRAPH_ENGINE.md`
- **Path:** [`documentation/mathematics/H3_GRAPH_ENGINE.md`](file:///home/ortega/Documentos/bstg/documentation/mathematics/H3_GRAPH_ENGINE.md)
- **Purpose:** Milestone H3 specification. Details graph construction logic in `src/application/graph_engine.py`, defining directed graph nodes (`SkillNode`), directed edges (`SkillEdge`), and graph assembly invariants.
- **Status:** Approved / Implemented
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Architecture

### `H4_PATH_OPTIMIZER.md`
- **Path:** [`documentation/mathematics/H4_PATH_OPTIMIZER.md`](file:///home/ortega/Documentos/bstg/documentation/mathematics/H4_PATH_OPTIMIZER.md)
- **Purpose:** Milestone H4 specification. Details career transition learning path optimization algorithms in `src/application/optimizer.py`, implementing modified Dijkstra pathfinding with ROI and uncertainty constraints.
- **Status:** Approved / Implemented
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Architecture

### `H5_STATISTICAL_VALIDATION.md`
- **Path:** [`documentation/mathematics/H5_STATISTICAL_VALIDATION.md`](file:///home/ortega/Documentos/bstg/documentation/mathematics/H5_STATISTICAL_VALIDATION.md)
- **Purpose:** Milestone H5 specification. Details statistical simulation and validation protocol in `src/application/simulation.py` and unit/integration testing suite in `tests/`.
- **Status:** Approved / Implemented
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Mathematics, Audit

---

## 2.7 Prompt Repository (`prompts/`)

### `prompts/README.md`
- **Path:** [`prompts/README.md`](file:///home/ortega/Documentos/bstg/prompts/README.md)
- **Purpose:** NOT DOCUMENTED (Empty file — 0 bytes)
- **Status:** EMPTY
- **Version:** NOT DOCUMENTED
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Prompt, General

### `prompts/implementation/plan de accion_v1.md`
- **Path:** [`prompts/implementation/plan de accion_v1.md`](file:///home/ortega/Documentos/bstg/prompts/implementation/plan%20de%20accion_v1.md)
- **Purpose:** Direct AI prompt directive for Phase 1 Architecture Freeze. Specifies crawler requirements, handling of missing salary, data contracts, and OCC reverse engineering directives.
- **Status:** Active / Preserved Prompt
- **Version:** v1 (implicit in filename)
- **Last Update:** NOT DOCUMENTED
- **Document Type:** Prompt, Implementation

---

## 2.8 Traceability Documentation Layer (`traceability/`)

### `DOCUMENT_INDEX.md`
- **Path:** [`traceability/DOCUMENT_INDEX.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_INDEX.md)
- **Purpose:** Master index cataloging all project documentation, path maps, purposes, version metadata, and category classifications.
- **Status:** Operational
- **Version:** 1.0.0
- **Last Update:** August 2026
- **Document Type:** Traceability, General

### `DOCUMENT_DEPENDENCIES.md`
- **Path:** [`traceability/DOCUMENT_DEPENDENCIES.md`](file:///home/ortega/Documentos/bstg/traceability/DOCUMENT_DEPENDENCIES.md)
- **Purpose:** Document graph specifying explicit directional dependencies, impacts, coupling levels, hub analysis, leaf nodes, isolated nodes, and cycles across the codebase documentation.
- **Status:** Operational
- **Version:** 1.0.0
- **Last Update:** August 2026
- **Document Type:** Traceability, Architecture

### `PROMPT_TRACEABILITY.md`
- **Path:** [`traceability/PROMPT_TRACEABILITY.md`](file:///home/ortega/Documentos/bstg/traceability/PROMPT_TRACEABILITY.md)
- **Purpose:** AI prompt lineage traceability map linking generated documentation assets to source prompt files, identifying unpreserved prompts, and listing governance recommendations.
- **Status:** Operational
- **Version:** 1.0.0
- **Last Update:** August 2026
- **Document Type:** Traceability, Prompt

---

# 3. Summary Statistics

The following table summarizes the status, versioning, and categorization of all **25** documentation files across the BSTG repository:

| Metric / Classification Category | Count | Detailed Breakdown / Notes |
| :--- | :---: | :--- |
| **Total Documentation Files** | **25** | 22 existing repository documents + 3 traceability layer documents. |
| **Architecture** | **6** | `DSM.md`, `H0_DOMAIN_DESIGN.md`, `DATA_CONTRACTS.md`, `OCC_API.md`, `AGENTS.md`, `DECISIONS.md` |
| **Mathematics** | **7** | `DSM.md`, `H1_SYNTHETIC_DATASET.md`, `H2_MATHEMATICAL_ENGINE.md`, `H3_GRAPH_ENGINE.md`, `H4_PATH_OPTIMIZER.md`, `H5_STATISTICAL_VALIDATION.md`, `Complete_Specification_Conformance_Audit.md` |
| **Adapter** | **2** | `DATA_CONTRACTS.md`, `OCC_API.md` |
| **Audit** | **5** | `Audit_Report_v1.md`, `Complete_Specification_Conformance_Audit.md`, `Execution_and_Test_Report_v1.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `H5_STATISTICAL_VALIDATION.md` |
| **Implementation** | **8** | `H0_DOMAIN_DESIGN.md`, `H1_SYNTHETIC_DATASET.md`, `H2_MATHEMATICAL_ENGINE.md`, `H3_GRAPH_ENGINE.md`, `H4_PATH_OPTIMIZER.md`, `Execution_and_Test_Report_v1.md`, `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`, `plan de accion_v1.md` |
| **Project Management** | **5** | `AGENTS.md`, `DECISIONS.md`, `PROJECT_STATUS.md`, `README.md`, `TASKS.md` |
| **Prompt** | **3** | `prompts/README.md`, `prompts/implementation/plan de accion_v1.md`, `traceability/PROMPT_TRACEABILITY.md` |
| **Traceability** | **3** | `DOCUMENT_INDEX.md`, `DOCUMENT_DEPENDENCIES.md`, `PROMPT_TRACEABILITY.md` |
| **General** | **4** | `README.md`, `AGENTS.md`, `PostgreSQL_Initialization_DDL_Troubleshooting_Guide.md`, `documentation/MANIFEST.md` |
| **Documents Without Version** | **17** | `AGENTS.md`, `DECISIONS.md`, `PROJECT_STATUS.md`, `README.md`, `TASKS.md`, `MANIFEST.md`, `H0_DOMAIN_DESIGN.md`, `Complete_Specification_Conformance_Audit.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `PostgreSQL_..._Guide.md`, `H1`, `H2`, `H3`, `H4`, `H5`, `prompts/README.md`, `plan de accion_v1.md` |
| **Documents Without Status** | **12** | `README.md`, `MANIFEST.md`, `H0_DOMAIN_DESIGN.md`, `Complete_Specification_Conformance_Audit.md`, `H0_Domain_ORM_Decoupling_Audit_Report.md`, `PostgreSQL_..._Guide.md`, `H1`, `H2`, `H3`, `H4`, `H5`, `prompts/README.md` |
| **Documents Without Explicit Purpose** | **2** | `documentation/MANIFEST.md` (empty file), `prompts/README.md` (empty file) |

*Note: Individual documents that bridge multiple domains (e.g., `DSM.md` classified as Mathematics & Architecture) are counted under each relevant category.*
