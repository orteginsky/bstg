# DATA_CONTRACTS.md

> **Document:** Data Contracts Specification
> **Project:** Bayesian Skill Transition Graph (BSTG)
> **Version:** 1.0.0-draft
> **Status:** Draft (Architecture Freeze)
> **Last Update:** July 2026

---

# 1. Purpose

This document defines the **official data contracts** used throughout the data acquisition pipeline.

The objective is to guarantee that every software component communicates through stable and well-defined interfaces, preventing coupling between the crawler, parser, persistence layer, normalization pipeline and the mathematical engine.

This document is the **Single Source of Truth** for all data structures exchanged outside the Domain Layer.

---

# 2. Scope

This specification covers every transformation performed from the moment a job vacancy is discovered on a recruitment platform until it becomes a Domain Entity consumed by the BSTG mathematical engine.

The pipeline is defined as

```
Recruitment Platform

        │

        ▼

Search Result

        │

        ▼

Raw HTML Snapshot

        │

        ▼

Extracted Job

        │

        ▼

Canonical Job

        │

        ▼

Domain Entity (JobVacancy)

        │

        ▼

Graph Builder

        │

        ▼

BSTG
```

---

# 3. Architectural Principles

The following principles are mandatory.

## 3.1 Immutable Contracts

Every contract SHALL be immutable after creation.

Contracts represent observations, not mutable business objects.

---

## 3.2 One Responsibility

Each contract exists for exactly one stage of the pipeline.

Contracts MUST NOT contain information produced by later stages.

---

## 3.3 Traceability

Every Canonical Job MUST be traceable to

- original HTML
- original URL
- extraction timestamp
- crawler execution

---

## 3.4 Lossless Transformations

Information should never be discarded unless explicitly documented.

Unknown values SHALL remain NULL.

No estimation is performed during extraction.

---

## 3.5 Domain Isolation

The Domain Layer MUST NOT depend on

- HTML
- CSS Selectors
- Playwright
- Selenium
- PostgreSQL
- JSON
- HTTP

Only Canonical Contracts may cross into the Domain Layer.

---

# 4. Pipeline Contracts

The acquisition pipeline is composed of five contracts.

```
SearchResult

↓

RawJobPage

↓

ExtractedJob

↓

CanonicalJob

↓

JobVacancy
```

---

# 5. Contract 1 — SearchResult

## Purpose

Represents one vacancy discovered on the search results page.

It is a lightweight summary.

No parsing or normalization has been performed.

---

## Producer

Crawler

---

## Consumer

Snapshot Downloader

---

## Fields

| Field | Type | Required | Description |
|---------|------|----------|-------------|
| platform | string | Yes | Source platform (OCC) |
| search_url | string | Yes | Search URL |
| external_job_id | string | Yes | Platform identifier |
| title | string | Yes | Vacancy title |
| company | string | No | Company name |
| salary_text | string | No | Salary exactly as displayed |
| location_text | string | No | Raw location |
| published_text | string | No | Relative publication date |
| summary_html | string | Yes | HTML fragment of the search card |

---

## Notes

No information is interpreted.

Everything remains exactly as published.

---

# 6. Contract 2 — RawJobPage

## Purpose

Represents the downloaded job page.

This contract preserves the original evidence.

---

## Producer

Snapshot Downloader

---

## Consumer

Parser

---

## Fields

| Field | Type | Required |
|---------|------|----------|
| external_job_id | string | Yes |
| platform | string | Yes |
| source_url | string | Yes |
| html | string | Yes |
| downloaded_at | datetime | Yes |
| snapshot_path | string | Yes |

---

## Notes

No parsing occurs.

This object is permanent evidence.

---

# 7. Contract 3 — ExtractedJob

## Purpose

Represents information extracted from HTML.

No semantic interpretation has occurred.

---

## Producer

Parser

---

## Consumer

Normalizer

---

## Fields

### Identity

| Field | Required |
|--------|----------|
| external_job_id | Yes |
| source_url | Yes |
| platform | Yes |

### Vacancy

| Field | Required |
|--------|----------|
| title | Yes |
| company_text | No |

### Salary

| Field | Required |
|--------|----------|
| salary_text | No |

Examples

```
$20,000 Mensual

$25,000-$35,000

Salario competitivo

No especificado
```

---

### Classification

| Field |
|--------|
| category_text |
| subcategory_text |

---

### Requirements

| Field |
|--------|
| education_text |
| work_modality_text |
| experience_text |
| contract_type_text |
| schedule_text |

---

### Description

| Field |
|--------|
| description_text |

---

### Raw Skills

| Field |
|--------|
| extracted_skills |

Example

```
[
"Python",
"Python 3",
"Docker",
"AWS",
"Excel"
]
```

---

## Notes

The parser MUST NOT normalize.

---

# 8. Contract 4 — CanonicalJob

## Purpose

Represents a normalized vacancy.

This contract becomes independent from HTML.

---

## Producer

Normalizer

---

## Consumer

Repositories

Domain Layer

---

## Identity

| Field |
|--------|
| external_job_id |
| platform |
| source_url |

---

## Vacancy

| Field |
|--------|
| title |
| company_id |

---

## Salary

| Field |
|--------|
| salary_min |
| salary_max |
| currency |

Unknown salary remains NULL.

No estimation is performed.

---

## Classification

| Field |
|--------|
| category |
| subcategory |

---

## Constraints

| Field |
|--------|
| years_experience |
| education_level |
| work_modality |

---

## Location

| Field |
|--------|
| location_id |

---

## Skills

```
CanonicalSkill[]
```

No aliases remain.

---

## Description

```
description
```

Cleaned plain text.

---

# 9. Contract 5 — JobVacancy

This contract already exists in the Domain Layer.

It is intentionally infrastructure-independent.

The crawler MUST NEVER instantiate Domain Entities directly.

Only CanonicalJob may be transformed into JobVacancy.

---

# 10. Skill Contracts

Skills pass through three stages.

```
RawSkill

↓

CanonicalSkill

↓

Domain Skill
```

---

## 10.1 RawSkill

Exactly as extracted.

Examples

```
Python

PYTHON

Python3

Py3

python 3.11
```

---

## 10.2 CanonicalSkill

Normalized representation.

Examples

```
Python
```

```
PostgreSQL
```

```
Docker
```

---

## 10.3 Domain Skill

Immutable Domain Entity.

Contains

- identifier
- canonical name
- embedding
- metadata

No aliases.

---

# 11. Missing Data Policy

Unknown values SHALL remain NULL.

Examples

```
Salary

Company

Education

Experience

Location
```

Unknown is different from zero.

Unknown is different from empty string.

---

# 12. Quality Rules

Each CanonicalJob SHALL contain quality metadata.

Examples

```
salary_present

company_present

description_present

skills_detected

warnings
```

Warnings never invalidate a vacancy.

Examples

```
Missing salary

No education specified

No detected skills

Very short description
```

---

# 13. Contract Ownership

| Contract | Produced By | Consumed By |
|------------|-------------|-------------|
| SearchResult | Crawler | Snapshot |
| RawJobPage | Snapshot Downloader | Parser |
| ExtractedJob | Parser | Normalizer |
| CanonicalJob | Normalizer | Repository |
| JobVacancy | Repository Mapper | Graph Builder |

---

# 14. Transformation Rules

```
SearchResult
```

↓

No information is interpreted.

↓

```
RawJobPage
```

↓

No parsing.

↓

```
ExtractedJob
```

↓

HTML becomes structured fields.

↓

```
CanonicalJob
```

↓

Normalization.

Alias resolution.

Salary parsing.

Location normalization.

Skill normalization.

↓

```
JobVacancy
```

↓

Pure Domain Entity.

---

# 15. Future Extensions

The contracts are intentionally extensible.

Future versions may include

- NLP embeddings
- Language detection
- Skill confidence scores
- Historical vacancy versions
- Company normalization
- Geographic normalization
- LLM-assisted extraction

These extensions MUST NOT modify previous contracts in incompatible ways.

Backward compatibility should be preserved whenever possible.