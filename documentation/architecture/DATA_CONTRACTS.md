# DATA_CONTRACTS.md

> **Document:** Data Contracts Specification  
> **Project:** Bayesian Skill Transition Graph (BSTG)  
> **Version:** 2.0.0-draft  
> **Status:** Draft (Multi-Platform Architecture Freeze)  
> **Last Update:** August 2026  

---

# 1. Purpose

This document defines the **official data contracts** used across the entire data acquisition pipeline of the **Bayesian Skill Transition Graph (BSTG)** system.

The primary objective of this specification is to establish clear, stable, and platform-agnostic boundaries between data acquisition, extraction, normalization, persistence, and the core mathematical graph engine.

By adhering to Clean Architecture and Hexagonal Architecture principles, these data contracts decouple external job recruitment platforms (e.g., OCC, Indeed, LinkedIn, Computrabajo) from the internal domain models. This ensures that adding support for new platforms or modifying existing adapters requires zero changes to the downstream domain components.

This document serves as the **Single Source of Truth** for all data structures exchanged outside the Domain Layer.

---

# 2. Scope & Acquisition Pipeline Architecture

This specification governs every transformation step performed from the moment a job vacancy is discovered on a recruitment platform until it is ingested as a Domain Entity (`JobVacancy`) by the BSTG graph construction and mathematical estimation engines.

The data acquisition lifecycle follows a deterministic, 8-stage pipeline:

```
┌─────────────────────────────────────────────────────────┐
│                   Recruitment Platform                  │
│       (OCC, Indeed, LinkedIn, Computrabajo, etc.)       │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                       SearchResult                      │
│        (Lightweight discovery summary from search)      │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                     RawJobResource                      │
│  (Immutable raw evidence snapshot: HTML, JSON, etc.)    │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                       ExtractedJob                      │
│   (Un-normalized structured data with internal codes)   │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                       CanonicalJob                      │
│    (Platform-agnostic, fully normalized vacancy model)  │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                   Domain Entity (JobVacancy)           │
│           (Pure, infrastructure-agnostic domain model)  │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│                      Graph Builder                      │
│        (Constructs directed skill transition nodes)     │
└────────────────────────────┬────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────┐
│               Bayesian Graph Engine (BSTG)              │
│       (Empirical salary & probability estimation)       │
└─────────────────────────────────────────────────────────┘
```

---

# 3. Architectural Principles

All data acquisition adapters, parsers, and transformers MUST strictly enforce the following architectural principles:

## 3.1 Immutable Contracts
Every data contract instance SHALL be immutable after creation. Data contracts represent historical observations at a given point in time, not mutable business objects.

## 3.2 One Responsibility
Each contract exists for exactly one stage of the pipeline. A contract MUST NOT contain fields or calculations that belong to downstream or upstream stages.

## 3.3 Traceability
Every Canonical Job MUST be fully traceable to its origin. The lineage must explicitly record:
- The original resource payload (`RawJobResource`)
- The original source URL
- The source platform identifier
- The precise acquisition timestamp
- The crawler/adapter execution context and version

## 3.4 Lossless Transformations
Information MUST NOT be discarded or arbitrarily altered during extraction. If a platform provides data that cannot yet be mapped to a domain field, it MUST be preserved in raw/metadata attributes. Unknown or absent fields MUST remain `NULL` (or `None`). No synthetic defaults or estimations are permitted during extraction.

## 3.5 Domain Isolation
The Domain Layer (`domain/`) MUST NOT depend on:
- Transport protocols (HTTP, REST, GraphQL, gRPC)
- Data formats (HTML, JSON, XML, PDF)
- Web automation tools (Playwright, Selenium, BeautifulSoup)
- Storage mechanisms (PostgreSQL, SQLAlchemy, Redis)

Only Canonical Contracts may be mapped into the Domain Layer through explicit Adapter Mappers.

## 3.6 Evidence Preservation (NEW)
All observable data provided by a recruitment platform MUST be preserved in its raw form during extraction. 

When a platform provides both an internal identifier/code and a textual representation simultaneously (e.g., `iwt = 1` and `"Home Office Mixto"`, or `icat = 17` and `"Tecnologías de la Información"`), **both values MUST be captured and retained** in `ExtractedJob`. 

Extraction MUST NEVER discard internal codes or raw strings in favor of premature interpretation. Semantic normalization occurs exclusively during the transition to `CanonicalJob`.

---

# 4. Contract Ownership & Pipeline Matrix

The following matrix defines the producers, consumers, and responsibilities for each contract in the acquisition pipeline:

| Contract | Stage Owner / Producer | Consumer | Primary Responsibility |
| :--- | :--- | :--- | :--- |
| **SearchResult** | Crawler / Search Adapter | Snapshot Downloader | Lightweight summary for job discovery & link queuing. |
| **RawJobResource** | Snapshot Downloader / Adapter | Extractor / Parser | Preserving un-interpreted raw payload evidence (Search HTML & Offer JSON). |
| **ExtractedJob / OCCExtractedJob** | Extractor / Parser | Normalizer | Structuring raw resource attributes (preserving platform codes + text). |
| **CanonicalJob** | Normalizer | Repository / Mapper | Platform-agnostic, normalized representation. |
| **JobVacancy** | Repository Mapper | Graph Builder / Engine | Immutable Domain Entity for Bayesian estimation. |

---

# 5. Contract 1 — SearchResult

## Purpose
Represents a single job vacancy summary discovered on a platform search results page or via a search listing API. It serves as a lightweight descriptor used by crawlers to determine which detailed job vacancies need to be fetched.

## Producer
Crawler / Platform Adapter (Search Stage)

## Consumer
Snapshot Downloader

## Schema Specification

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `platform` | String | Yes | Source platform identifier (e.g., `"occ"`, `"linkedin"`, `"indeed"`, `"computrabajo"`). |
| `search_url` | String | Yes | The search URL or query endpoint used for discovery. |
| `external_job_id` | String | Yes | Platform-specific unique identifier for the vacancy. |
| `title` | String | Yes | Vacancy title as displayed in search results. |
| `company` | String | No | Company name if present on the search card/listing. |
| `salary_text` | String | No | Salary text exactly as displayed in search results. |
| `location_text` | String | No | Raw location string displayed in search results. |
| `published_text` | String | No | Publication date text or relative timeframe (e.g., `"Hace 2 días"`). |
| `summary_raw` | String | No | Raw snippet, HTML fragment, or JSON listing fragment for discovery validation. |

## Notes
- `SearchResult` MUST NOT perform any text parsing, regex matching, or normalization.
- It acts purely as a discovery payload to populate downloading queues.

---

# 6. Contract 2 — RawJobResource

## Purpose
Represents the un-interpreted, raw downloaded evidence of a job offer. 

Unlike previous specifications which assumed HTML web pages (`RawJobPage`), `RawJobResource` generalizes evidence acquisition across all formats—including HTML pages, JSON REST responses, GraphQL payloads, XML feeds, PDFs, or subterranean mobile API responses.

It represents permanent statistical evidence stored in raw snapshots.

## Producer
Snapshot Downloader / Acquisition Adapter

## Consumer
Extractor / Parser

## Schema Specification

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `platform` | String | Yes | Source platform identifier (e.g., `"occ"`, `"linkedin"`). |
| `external_job_id` | String | Yes | Platform-specific unique identifier for the vacancy. |
| `source_url` | String | Yes | Full target URL or API endpoint from which the resource was fetched. |
| `resource_type` | String | Yes | Classification of resource (e.g., `"html_page"`, `"json_api"`, `"graphql_payload"`, `"xml_feed"`, `"pdf_document"`). |
| `content_type` | String | Yes | HTTP `Content-Type` header (e.g., `"text/html; charset=utf-8"`, `"application/json"`). |
| `raw_content` | String / Bytes | Yes | Complete, un-modified payload content. |
| `request_headers` | Map<String, String> | No | HTTP request headers sent during acquisition (for auditing/reproducibility). |
| `response_headers` | Map<String, String> | No | HTTP response headers received from server. |
| `status_code` | Integer | Yes | HTTP response code (e.g., `200`, `404`). |
| `downloaded_at` | DateTime (UTC) | Yes | ISO 8601 timestamp of execution. |
| `snapshot_path` | String | Yes | Relative storage path to preserved raw artifact file in object/file storage. |
| `metadata` | Map<String, Any> | No | Additional transport metadata (e.g., proxy used, response latency, IP). |

## Notes
- No parsing, parsing cleanup, encoding modification, or interpretation is allowed.
- This contract is permanent audit evidence for scientific reproducibility.

---

# 7. Contract 3 — ExtractedJob & Platform Implementations (OCCExtractedJob)

## Purpose
Represents structured raw information extracted from a `RawJobResource`. 

It structures field attributes directly from raw payloads (whether from DOM selectors, JSON paths, or API keys) without applying semantic domain interpretation.

Concrete platform adapters implement specialized extracted job contracts subclassing or specializing `ExtractedJob` (e.g., `OCCExtractedJob` for OCC Mundial).

> **Architectural Boundary Rule:**  
> *El Adapter interpreta la semántica específica de la fuente; Application normaliza conceptos comunes del dominio.*

## Producer
Extractor / Parser (Adapter Layer)

## Consumer
Normalizer (Application Layer)

## Schema Structure

`ExtractedJob` (and platform implementations such as `OCCExtractedJob`) is partitioned into distinct logical sections to ensure clear responsibility:

```
ExtractedJob / OCCExtractedJob
 ├── Identity
 ├── Platform Metadata
 ├── Vacancy
 ├── Salary
 ├── Classification (Dual Code & Text Preservation: iwt, icat, iscat)
 ├── Requirements
 ├── Description
 └── Skills
```

### 7.1 Identity Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `external_job_id` | String | Yes | Platform unique vacancy ID. |
| `source_url` | String | Yes | Full URL of the vacancy offer. |
| `platform` | String | Yes | Platform identifier (`"occ"`, `"linkedin"`, etc.). |

### 7.2 Platform Metadata Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `extracted_at` | DateTime (UTC) | Yes | Timestamp of extraction execution. |
| `resource_type` | String | Yes | Inherited from `RawJobResource` (`"html_page"`, `"json_api"`). |
| `adapter_version` | String | Yes | Version of the adapter/extractor used. |

### 7.3 Vacancy Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `title` | String | Yes | Vacancy title. |
| `company_text` | String | No | Raw company name. |
| `published_text` | String | No | Raw publication string or timestamp string. |

### 7.4 Salary Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `salary_text` | String | No | Raw salary expression (e.g., `"$25,000 - $35,000 Mensual"`). |
| `salary_raw_min` | Number | No | Un-normalized lower bound from API if explicitly provided by platform. |
| `salary_raw_max` | Number | No | Un-normalized upper bound from API if explicitly provided by platform. |
| `currency_raw` | String | No | Un-normalized currency identifier from raw payload (e.g., `"MXN"`, `"USD"`). |

### 7.5 Classification Section (Dual Code & Text Preservation)

Platforms often yield internal numeric/alphanumeric codes along with human-readable labels (e.g., OCC returning `icat = 17` and `category_text = "Tecnologías de la Información"`). Both MUST be stored in `OCCExtractedJob`.

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `category_code` | String / Int | No | Internal category ID from platform API/payload (e.g., OCC `icat`). |
| `category_text` | String | No | Human-readable category label. |
| `subcategory_code` | String / Int | No | Internal subcategory ID from platform API/payload (e.g., OCC `iscat`). |
| `subcategory_text` | String | No | Human-readable subcategory label. |

### 7.6 Requirements Section (Dual Code & Text Preservation)

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `employment_type_code` | String / Int | No | Internal contract/employment code (e.g., OCC `iet = 1`). |
| `employment_type_text` | String | No | Contract type text (e.g., `"Tiempo completo"`). |
| `work_modality_code` | String / Int | No | Internal modality code (e.g., OCC `iwt = 1`). |
| `work_modality_text` | String | No | Modality text (e.g., `"Home Office Mixto"`, `"Presencial"`). |
| `education_text` | String | No | Raw required education text. |
| `experience_text` | String | No | Raw required experience text. |
| `schedule_text` | String | No | Raw work schedule text. |

### 7.7 Description Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `description_text` | String | Yes | Cleaned raw text of the vacancy description. |
| `description_raw` | String | No | Uncleaned raw HTML/JSON string of description. |

### 7.8 Skills Section

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `extracted_skills` | List<ExtractedSkill> | Yes | List of extracted skill contract instances. |

---

# 8. Contract 4 — CanonicalJob

## Purpose
Represents a fully normalized, platform-agnostic job vacancy. 

In `CanonicalJob`, platform-specific internal codes (`icat`, `iscat`, `iwt`, etc.) are completely resolved by the source adapter and mapped into global domain enumerations and standard representations.

## Key Architectural Properties of CanonicalJob
1. **Platform-Agnostic:** `CanonicalJob` represents a normalized vacancy independent of its source platform (OCC, LinkedIn, Indeed).
2. **Zero Source-Specific Codes:** Does NOT contain internal codes (`iwt`, `icat`, `iscat`, `ipo`, `iapo`).
3. **Zero Framework / Protocol Dependencies:** Independent of HTTP, Playwright, BeautifulSoup, SQLAlchemy, or OCC JSON schemas.
4. **Boundary Location:** Does NOT belong to `src/domain/`. Functions as the data contract between acquisition/adapters and the domain repository mapper (`CanonicalJob` $\to$ `JobVacancy`).
5. **Distinct from CanonicalSkill:** `CanonicalJob` represents a normalized vacancy, whereas `CanonicalSkill` represents a normalized skill concept.

## Producer
Normalizer (Application Layer)

## Consumer
Repositories, Domain Layer Mapper

## Schema Specification

| Section | Field | Type | Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Identity** | `external_job_id` | String | Yes | Original platform vacancy ID. |
| | `platform` | String | Yes | Source platform identifier. |
| | `source_url` | String | Yes | Vacancy URL. |
| **Vacancy** | `title` | String | Yes | Normalized title. |
| | `company_id` | String | No | Normalized global company ID. |
| | `company_name` | String | No | Standardized company name. |
| **Salary** | `salary_min` | Float | No | Monthly minimum salary in standardized currency. `NULL` if omitted. |
| | `salary_max` | Float | No | Monthly maximum salary in standardized currency. `NULL` if omitted. |
| | `currency` | String | No | Standard ISO 4217 currency code (e.g., `"MXN"`, `"USD"`). |
| **Classification** | `category` | String | No | Standardized top-level industry category. |
| | `subcategory` | String | No | Standardized subcategory. |
| **Constraints** | `years_experience` | Float | No | Normalized minimum years of experience required. |
| | `education_level` | Enum | No | Standard education level (`HighSchool`, `Bachelors`, `Masters`, `PhD`, `Unspecified`). |
| | `work_modality` | Enum | No | Standard work modality (`OnSite`, `Hybrid`, `Remote`, `Unspecified`). |
| **Location** | `location_id` | String | No | Standardized geographic location ID. |
| | `country_code` | String | No | ISO 3166-1 alpha-2 country code (e.g., `"MX"`). |
| **Skills** | `skills` | List<CanonicalSkill> | Yes | List of normalized canonical skills. |
| **Description** | `description` | String | Yes | Cleaned, plain-text job description. |
| **Quality** | `quality_score` | Float | Yes | Calculated data completeness & quality score [0.0 - 1.0]. |

---

# 9. Contract 5 — JobVacancy (Domain Entity)

## Purpose
`JobVacancy` is the pure, immutable Domain Entity residing inside the `domain/` layer. It is consumed directly by the Graph Builder and Bayesian Skill Transition Graph (BSTG) mathematical engine.

## Key Properties
- Defined using Pydantic v2 with `ConfigDict(frozen=True)`.
- Completely decoupled from scrapers, crawlers, HTML, JSON, and network infrastructure.
- Uses immutable collections (`frozenset[DomainSkill]`).
- Instantiated **exclusively** by mapping a valid `CanonicalJob` via a Repository Mapper.

---

# 10. Skill Contracts Pipeline

Skills pass through a dedicated three-stage lifecycle:

```
ExtractedSkill
      │
      ▼
CanonicalSkill
      │
      ▼
Domain Skill
```

## 10.1 ExtractedSkill

Represents a skill candidate extracted from a `RawJobResource`. 

Unlike previous versions, `ExtractedSkill` explicitly tracks the extraction source and technique, acknowledging that skills may be discovered via platform APIs, DOM tags, regular expressions, NLP entities, or LLM extractions.

### Schema

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `raw_text` | String | Yes | Raw string exactly as extracted (e.g., `"Python 3.11"`, `"Py3"`, `"docker"`). |
| `extraction_source` | Enum | Yes | Origin method (`API`, `HTML_TAG`, `REGEX`, `NLP_NER`, `LLM`). |
| `confidence` | Float | Yes | Extraction confidence score [0.0 - 1.0]. API tags default to `1.0`. |
| `context_snippet` | String | No | Surrounding sentence or text window where the skill was identified. |
| `metadata` | Map<String, Any> | No | Additional extraction details (e.g., regex pattern ID, model identifier). |

## 10.2 CanonicalSkill

Represents a semantically normalized skill concept after alias resolution and deduplication.

### Schema

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `canonical_name` | String | Yes | Standardized skill name (e.g., `"Python"`, `"Docker"`, `"PostgreSQL"`). |
| `category` | String | No | High-level taxonomy category (e.g., `"Programming Languages"`). |
| `synonyms_matched` | List<String> | Yes | List of raw texts resolved to this canonical skill. |

## 10.3 Domain Skill

The immutable Domain Entity used inside `JobVacancy` and node representations within the Bayesian Graph Engine.

### Schema Properties
- `skill_id`: Unique deterministic hash/identifier.
- `name`: Canonical skill name.
- `embedding`: Optional vector representation for semantic proximity calculations.

---

# 11. Missing Data Policy

In accordance with scientific rigor and Section 7 of the BSTG specification:

1. Unknown, missing, or unparseable fields MUST remain `NULL` (`None`).
2. Unknown values MUST NOT be replaced with zero (`0`), empty strings (`""`), or synthetic defaults (e.g., defaulting missing salary to median).
3. Estimation or statistical imputation MUST NOT occur within the data acquisition pipeline. Imputation, if any, is governed strictly by Bayesian priors inside the Domain Engine.

---

# 12. Quality Metrics & Quality Rules

Every `CanonicalJob` MUST compute transparent data quality metadata before being passed to the persistence or domain mapper stages.

## 12.1 Quality Indicators

| Indicator | Type | Description |
| :--- | :--- | :--- |
| `salary_present` | Boolean | `True` if valid minimum or maximum salary exists. |
| `company_present` | Boolean | `True` if company identifier/name is present. |
| `description_present` | Boolean | `True` if text length meets minimum threshold (> 50 chars). |
| `skills_detected` | Integer | Count of verified `CanonicalSkill` instances. |
| `warnings` | List<String> | Array of non-fatal quality warnings. |

## 12.2 Warning Flags (Non-Fatal)
- `"MISSING_SALARY"`
- `"NO_EDUCATION_SPECIFIED"`
- `"NO_SKILLS_DETECTED"`
- `"SHORT_DESCRIPTION"`

Quality warnings DO NOT invalidate a vacancy; they provide statistical metadata to weight observations in the Bayesian estimator.

---

# 13. State Transformation Lifecycle

The following sequence details how data transitions across pipeline contracts:

```
1. SearchResult
   └── [Crawler discovers vacancy reference]
       │
       ▼
2. RawJobResource
   └── [Snapshot Downloader stores immutable payload evidence: HTML, JSON, etc.]
       │
       ▼
3. ExtractedJob
   └── [Parser extracts structured sections, retaining dual codes & raw texts]
       │
       ▼
4. CanonicalJob
   └── [Normalizer resolves codes, cleans strings, maps canonical skills]
       │
       ▼
5. JobVacancy (Domain Entity)
   └── [Repository Mapper instantiates frozen Pydantic Domain Model]
       │
       ▼
6. Graph Builder & BSTG Mathematical Engine
   └── [Computes Bayesian salary priors, conditional transition probabilities & ROI]
```

---

# 14. Extensibility & Backward Compatibility Guidelines

1. **Forward Extensibility:** New platform adapters MAY introduce custom raw parameters within the `metadata` dictionary of `RawJobResource` or `ExtractedJob` without breaking existing schemas.
2. **Schema Evolution:** Fields added to `CanonicalJob` in future versions MUST be optional (`No` in Required column) to maintain backward compatibility with historical snapshots.
3. **Multi-Language Support:** Text attributes in `ExtractedJob` and `CanonicalJob` preserve original language characters; language detection tags may be attached to `metadata`.