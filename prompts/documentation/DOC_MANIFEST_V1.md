Act as a Principal Software Architect, Documentation Engineer, and AI Engineering Lead.

# OBJECTIVE

Your mission is to generate the document:

documentation/MANIFEST.md

The MANIFEST is NOT a project status report.

It is the master index of the project's documentation.

Its purpose is to help both developers and future AI agents quickly understand:

- how the documentation is organized,
- which document should be read first,
- where each specification is located,
- which documents are considered authoritative,
- and how every document relates to the software architecture.

The MANIFEST must become the primary entry point to the documentation.

------------------------------------------------------------
REPOSITORY TO ANALYZE
------------------------------------------------------------

Inspect every Markdown document contained in the repository.

Do not assume a fixed directory structure.

Instead classify documents according to their actual purpose.

Pay special attention to:

Root documents

documentation/

traceability/

prompts/

Do not analyze source code except when needed to understand documentation references.

------------------------------------------------------------
ANALYSIS TO PERFORM
------------------------------------------------------------

Before writing the MANIFEST, inspect every documentation file and determine:

1. Its purpose.

2. Its category.

3. Whether it is normative or informative.

4. Whether it is a Single Source of Truth.

5. Which documents depend on it.

6. Which documents it references.

7. Whether it belongs to a documentation sequence.

8. Whether it has an associated prompt.

Do not invent relationships.

Only report relationships supported by repository evidence.

------------------------------------------------------------
STRUCTURE OF MANIFEST.md
------------------------------------------------------------

# 1. Purpose

Explain the purpose of the MANIFEST.

Clarify that it is the master index of the documentation.

------------------------------------------------------------

# 2. Documentation Architecture

Describe how the documentation is organized.

Group documents into categories such as:

- Architecture
- Mathematics
- Adapter Specifications
- Audits
- Implementation Guides
- Traceability
- Prompts
- Project Management

Include a short description of each category.

------------------------------------------------------------

# 3. Documentation Tree

Generate a tree representation of the documentation hierarchy.

Use the current repository structure.

------------------------------------------------------------

# 4. Reading Order

Recommend the order in which a new developer or AI agent should read the documentation.

Explain the rationale for each step.

------------------------------------------------------------

# 5. Single Sources of Truth

Identify every document that defines authoritative specifications.

For each document explain what it governs.

Examples include architectural specifications, mathematical models, API specifications, or data contracts.

------------------------------------------------------------

# 6. Documentation Catalog

Create a table containing every documentation file.

Include:

- Document
- Location
- Purpose
- Category
- Status (if available)
- Version (if available)
- Single Source of Truth (Yes/No)

------------------------------------------------------------

# 7. Documentation Dependencies

Summarize the dependency relationships between the major documents.

Provide a high-level dependency graph.

Do not invent dependencies.

------------------------------------------------------------

# 8. Prompt Traceability

For every document that has a corresponding prompt, identify:

- Prompt file
- Generated document
- Relationship status

If no prompt exists, explicitly indicate:

UNKNOWN

or

NOT REGISTERED

------------------------------------------------------------

# 9. Documentation Coverage

Assess the documentation itself.

Indicate:

- Well documented areas.
- Areas lacking documentation.
- Documents without clear ownership.
- Missing traceability.
- Missing implementation specifications.

------------------------------------------------------------

# 10. Maintenance Guidelines

Provide recommendations for keeping the documentation synchronized as the project evolves.

Include conventions for:

- creating new documents,
- versioning,
- registering prompts,
- preserving traceability,
- and maintaining consistency.

------------------------------------------------------------
RULES
------------------------------------------------------------

Do not modify existing documents.

Do not generate new architecture.

Do not change existing specifications.

Do not infer undocumented functionality.

Everything must be based on repository evidence.

Whenever uncertainty exists, explicitly state:

NOT VERIFIED FROM REPOSITORY

UNKNOWN

NO EVIDENCE FOUND

The generated MANIFEST.md must become the canonical entry point for understanding the repository documentation.