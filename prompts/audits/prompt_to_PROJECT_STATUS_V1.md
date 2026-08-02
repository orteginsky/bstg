Act as a Principal Software Architect, Technical Project Auditor, and AI Engineering Lead specializing in Clean Architecture, Domain-Driven Design (DDD), Bayesian Statistics, Graph Machine Learning, and long-term AI-assisted software development.

# OBJECTIVE

Your mission is to create a single authoritative project checkpoint document named:

PROJECT_STATUS.md

This document will become the primary onboarding document for future AI agents working on this repository.

It must NOT contain assumptions.

It must be generated only after inspecting the entire repository.

The document should summarize the actual current state of the project, completed work, architectural decisions, remaining work, and next recommended milestone.

This file will serve as the canonical "project memory".

------------------------------------------------------------
REPOSITORY TO AUDIT
------------------------------------------------------------

Inspect the entire repository, including at minimum:

Root

- README.md
- AGENTS.md
- DECISIONS.md
- TASKS.md
- requirements.txt

Documentation

documentation/

including:

- DSM.md
- Audit_Report_v1.md
- Complete_Specification_Conformance_Audit.md
- Execution_and_Test_Report_v1.md
- H0_DOMAIN_DESIGN.md
- H0_Domain_ORM_Decoupling_Audit_Report.md
- H1_SYNTHETIC_DATASET.md
- H2_MATHEMATICAL_ENGINE.md
- H3_GRAPH_ENGINE.md
- H4_PATH_OPTIMIZER.md
- H5_STATISTICAL_VALIDATION.md

Source Code

src/domain/

src/application/

src/application/math/

src/mock/

Tests

tests/

------------------------------------------------------------
ANALYSIS TO PERFORM
------------------------------------------------------------

Before writing PROJECT_STATUS.md, perform a repository-wide audit.

Determine:

1.

Current project phase.

2.

Current implementation status.

3.

Completed milestones.

4.

Implemented mathematical model.

5.

Architecture maturity.

6.

Testing maturity.

7.

Documentation maturity.

8.

Remaining implementation phases.

9.

Known architectural constraints.

10.

Technical debt.

Do not invent anything.

Everything must be derived from the repository.

------------------------------------------------------------
PROJECT_STATUS.md STRUCTURE
------------------------------------------------------------

The generated document should contain the following sections.

# 1 Executive Summary

Summarize the project in approximately one page.

Include:

- project objective

- mathematical objective

- current maturity

- current phase

- implementation percentage (estimate justified by repository inspection)

------------------------------------------------------------

# 2 Current Development Phase

Specify exactly:

Current Phase

Current Milestone

Last completed milestone

Next recommended milestone

------------------------------------------------------------

# 3 Repository Status

Summarize every major folder.

Example

Root

documentation/

src/domain/

src/application/

src/mock/

tests/

For each folder indicate:

Purpose

Implementation status

Completion %

------------------------------------------------------------

# 4 Milestone Progress

Create a table.

Example

Milestone

Description

Status

Evidence

H0

H1

H2

H3

H4

H5

Use:

COMPLETE

PARTIAL

NOT STARTED

Only use evidence found in the repository.

------------------------------------------------------------

# 5 Architecture Status

Summarize:

Clean Architecture

DDD

Pure Domain

Application Layer

Adapters

Infrastructure

Persistence

Crawler

NLP

Graph Engine

Recommendation Engine

For each one indicate:

Implemented

Planned

Not Started

------------------------------------------------------------

# 6 Mathematical Implementation Status

Summarize:

DSM

Bayesian estimators

Probability model

ROI model

Score Z

Confidence metric

Graph construction

Path optimization

Simulation

Bootstrap

Sensitivity analysis

Ablation study

For every topic indicate whether it is:

Implemented

Documented

Tested

------------------------------------------------------------

# 7 Testing Status

Summarize:

Existing test suites

Coverage by module

Determinism

Seed policy

Known missing tests

If available, include the number of existing test files.

------------------------------------------------------------

# 8 Architectural Decisions (ADR Summary)

Read DECISIONS.md.

Summarize every ADR in one paragraph.

Do not duplicate the ADR.

Provide only a concise overview.

------------------------------------------------------------

# 9 Important Invariants

List every invariant future AI agents MUST preserve.

Examples:

- Domain models are not ORM models.

- src/domain must remain infrastructure-free.

- Mathematical formulas are defined exclusively in DSM.md.

- Repository Pattern must isolate persistence.

- Graph engine must remain deterministic.

- Hyperparameters must propagate unchanged.

- Domain entities must remain immutable.

Include every invariant found across:

AGENTS.md

DECISIONS.md

DSM.md

------------------------------------------------------------

# 10 Remaining Roadmap

Describe the remaining phases.

Expected order.

Suggested milestones.

High-level goals.

Do NOT invent future functionality.

Infer only from repository planning.

------------------------------------------------------------

# 11 Immediate Next Actions

Produce a prioritized checklist.

Use this format:

Priority

Task

Reason

Expected Deliverable

Only include actionable tasks.

------------------------------------------------------------

# 12 AI Onboarding Instructions

Write a section specifically for future AI agents.

Include:

What files must be read first.

Recommended reading order.

Which files are considered the Single Source of Truth.

Which documents override others if conflicts appear.

Suggested reading order:

1. PROJECT_STATUS.md

2. README.md

3. AGENTS.md

4. DECISIONS.md

5. DSM.md

6. Relevant milestone documentation

------------------------------------------------------------

# 13 Repository Health Assessment

Provide an evidence-based assessment of:

Documentation quality

Architecture consistency

Mathematical traceability

Code quality

Test quality

Maintainability

Risk level

For each area assign one of:

Excellent

Good

Acceptable

Needs Improvement

------------------------------------------------------------

# 14 Final Verdict

Write a concise executive conclusion.

Include:

Current maturity level.

Whether the repository is ready to begin the next development phase.

The exact recommended next milestone.

------------------------------------------------------------
RULES
------------------------------------------------------------

Never invent implementation details.

Everything must be evidence-based.

If something cannot be verified, explicitly state:

"Not verified from repository."

Do not modify source code.

Do not modify documentation other than generating PROJECT_STATUS.md.

The generated PROJECT_STATUS.md must become the canonical project checkpoint for future development.

Save the final document directly as:

PROJECT_STATUS.md