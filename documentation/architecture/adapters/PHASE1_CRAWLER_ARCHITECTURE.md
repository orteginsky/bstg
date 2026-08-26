# PHASE1_CRAWLER_ARCHITECTURE.md — Phase 1 OCC Data Acquisition Architecture

> **System:** Bayesian Skill Transition Graph (BSTG)  
> **Layer:** Adapter & Data Acquisition Architecture  
> **Specification Version:** 1.0.0  
> **Status:** Approved / Architecture Freeze (Phase 1)  
> **Last Update:** August 2026  

---

# 1. Purpose & Phase 1 Scope

This document specifies the software architecture for the **Phase 1 Data Acquisition Pipeline** of the **Bayesian Skill Transition Graph (BSTG)** system.

The primary objective of Phase 1 is to acquire real job vacancy data from the OCC Mundial platform, preserve the raw statistical evidence, extract structured attributes, and transform them into platform-agnostic canonical models (`CanonicalJob`) ready for domain ingestion (`JobVacancy`).

### 1.1 Phase 1 Architectural Constraints
1. **Single Concrete Source:** OCC Mundial (`"occ"`) is the **only** concrete platform implementation designed and built during Phase 1.
2. **Capability Abstraction:** Future platforms (e.g., LinkedIn, Indeed, Glassdoor) MUST NOT be designed or implemented during Phase 1. However, the architecture MUST establish a stable, capability-based interface (`JobSource`) so that new adapters can be integrated in future phases without altering the Application or Domain layers.
3. **Strict Decoupling:** OCC-specific formats, DOM selectors, JSON structures, and custom parameters (`ipo`, `iapo`) MUST be strictly encapsulated within the Adapter layer.

---

# 2. Architectural Responsibilities & Component Decomposition

The concept of the "OCC Crawler" does **not** represent a single, monolithic Python class. Instead, it defines a cohesive set of four architectural responsibilities:

```
                          ┌─────────────────────────────────────────┐
                          │               OCC Crawler               │
                          └────────────────────┬────────────────────┘
                                               │
         ┌──────────────────────┬──────────────┴───────┬──────────────────────┐
         ▼                      ▼                      ▼                      ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Search Discovery │  │Offer Acquisition │  │     Parsing      │  │  Transformation  │
├──────────────────┤  ├────────────────┤  ├────────────────┤  ├────────────────┤
│ • Search Request │  │ • Offer Request  │  │ • HTML Parser    │  │ • Extraction     │
│ • Pagination     │  │ • Retry Policy   │  │ • JSON Parser    │  │ • Normalization  │
│ • Job ID Extract │  │ • Rate Limiter   │  │                  │  │                  │
└──────────────────┘  └──────────────────┘  └──────────────────┘  └──────────────────┘
```

These responsibilities represent architectural concerns rather than rigid individual classes:

1. **Search Discovery:** Executes search queries against OCC search endpoints, handles HTML pagination, preserves the raw HTML search page as a RAW Search Artifact (`RawJobResource`), and extracts unique external job identifiers (`data-id`).
2. **Offer Acquisition:** Executes HTTP requests to fetch full vacancy details, preserves the raw JSON offer response as a RAW Offer Artifact (`RawJobResource`), manages rate limiting, and enforces retry policies for transient transport errors.
3. **Parsing:** Parses raw payload bodies—whether SSR HTML search cards or raw JSON offer responses—producing platform-specific structured raw contracts (`OCCExtractedJob`).
4. **Transformation:** Converts platform-specific extracted jobs (`OCCExtractedJob`) into platform-agnostic canonical models (`CanonicalJob`) via source-independent normalization rules.

---

# 3. Clean Architecture & Layer Separation

To maintain Clean Architecture invariants (AGENTS.md §4, DECISIONS.md ADR-003/ADR-004/ADR-006), a strict boundary is enforced between the **Adapter / Infrastructure** layer and the **Application** layer.

> **Golden Architectural Rule:**  
> *El Adapter interpreta la semántica específica de la fuente; Application normaliza conceptos comunes del dominio.*

```
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                               ADAPTER / INFRASTRUCTURE                                  │
│                                                                                         │
│  • OCC HTTP Requests (`httpx` / `requests`)      • OCC Custom JSON Fields (`o`, `sk`)   │
│  • HTML Search Page Acquisition & RAW Storage    • OCC-Specific Parsing                 │
│  • JSON Offer Endpoint Acquisition & RAW Storage • Network Retry & Rate Limiting        │
│  • DOM Selectors (`div[data-id]`)                • Unknown Parameter Handling (`ipo`)   │
│  • Source Code Mapping (e.g. iwt=0 -> OnSite)   • Output: OCCExtractedJob              │
└────────────────────────────────────────────┬────────────────────────────────────────────┘
                                             │
                                             │ Produces: OCCExtractedJob (Adapter Layer)
                                             ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                   APPLICATION LAYER                                     │
│                                                                                         │
│  • Source-Agnostic Normalization Logic           • Standard Currency / Salary Parsing   │
│  • Skill Alias Resolution & Cleaning             • Work Modality Standard Enum Mapping  │
│  • CanonicalJob Construction                     • Data Quality Score Calculation       │
│  • Zero OCC Codes (`iwt`, `icat`), Zero `if source == "OCC"` Conditional Logic          │
└────────────────────────────────────────────┬────────────────────────────────────────────┘
                                             │
                                             │ Produces: CanonicalJob -> JobVacancy Mapper
                                             ▼
┌─────────────────────────────────────────────────────────────────────────────────────────┐
│                                     DOMAIN LAYER                                        │
│                                                                                         │
│  • Immutable Pydantic Entities (`JobVacancy`, `Skill`)                                  │
│  • Zero I/O, Zero Network, Zero Format Knowledge, Zero Scraper Annotations              │
└─────────────────────────────────────────────────────────────────────────────────────────┘
```

### 3.1 Adapter Layer Responsibilities
The Adapter layer encapsulates all knowledge specific to OCC:
- Network transport over HTTP/HTTPS.
- URL pattern construction (`https://www.occ.com.mx/empleos/de-{search_term}/` and `https://oferta.occ.com.mx/offer/{job_id}/d/j`).
- Handling OCC-specific HTTP headers (`Origin`, `Referer`, `User-Agent`).
- Preserving raw Search Page HTML payloads as RAW artifacts (`RawJobResource`, `resource_type="html_page"`).
- Preserving raw Offer JSON payloads as RAW artifacts (`RawJobResource`, `resource_type="json_api"`).
- HTML parsing using CSS selectors (e.g., `div[data-id]`).
- JSON payload extraction from OCC response keys (`o`, `sk`, `cat`, `scat`, `iwt`, `dlur`).
- Transport error handling, exponential backoff, and rate limiting.
- Outputting intermediate `OCCExtractedJob` contract instances containing raw codes and extracted strings.

### 3.2 Application Layer Responsibilities
The Application layer contains business and normalization logic that is 100% independent of OCC:
- Consuming abstract `ExtractedJob` / `OCCExtractedJob` instances (regardless of source platform).
- Mapping work modalities (`OnSite`, `Hybrid`, `Remote`, `Unspecified`) into standard domain Enums.
- Normalizing skill strings (e.g., `"Python 3"`, `"python"`, `"Python"` $\to$ `"Python"`).
- Calculating data quality completeness scores (`quality_score`).
- Producing standardized `CanonicalJob` instances for domain mapping.
- The normalizer MUST NOT contain conditional logic checking `if source == "OCC"` nor read internal OCC codes (`iwt`, `icat`).

---

# 4. Capability-Based Acquisition Strategy (Resolving Playwright Contradiction)

### 4.1 Resolution of Historical Contradiction
Previous project documentation (`AGENTS.md`, `PROJECT_STATUS.md`) listed "Phase 1 - Playwright crawler" as a rigid technology mandate. However, empirical reverse engineering documented in `OCC_API.md` demonstrates that:
1. OCC search results are Server-Side Rendered (SSR) HTML containing all vacancy cards directly in the initial HTTP response.
2. OCC offer detail data is accessible via a public REST JSON endpoint (`https://oferta.occ.com.mx/offer/{job_id}/d/j`).
3. JavaScript rendering is **not required** to discover or download OCC vacancies.

### 4.2 Capability vs Implementation Technology
To resolve this contradiction, the architecture transitions from a tool-specific mandate to a **capability-based acquisition abstraction**:

- **Architectural Requirement (Capability):** The system requires a `VacancyAcquisitionEngine` capable of performing HTTP search discovery, HTML card parsing, and JSON detail fetching.
- **Implementation Technology:** For Phase 1, lightweight HTTP client libraries (e.g., `httpx` or `requests`) satisfy all acquisition requirements with significantly lower resource overhead, faster execution speed, and zero browser automation complexity.
- **Future Headless Browsing:** Browser automation tools like `Playwright` remain an available implementation choice under the `JobSource` adapter interface if a future target platform or anti-bot mechanism strictly requires dynamic JavaScript execution.

---

# 5. Data Acquisition & Processing Lifecycle

Data moves through a deterministic, multi-stage lifecycle that reconciles `DATA_CONTRACTS.md` with OCC acquisition mechanics:

```
┌──────────────────┐
│   Search Page    │  GET https://www.occ.com.mx/empleos/de-{term}/?page={N}
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│RAW SearchArtifact│  Preserves raw HTML search page (resource_type="html_page")
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   HTML Parser    │  Extracts job_id references from DOM div[data-id]
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  SearchResult    │  Lightweight discovery descriptor
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│Offer Acquisition │  GET https://oferta.occ.com.mx/offer/{job_id}/d/j?ipo=41&iapo=1
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│RAW Offer Artifact│  Preserves raw JSON offer response (resource_type="json_api")
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│    OCC Parser    │  Extracts raw attributes & internal codes
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ OCCExtractedJob  │  Platform-specific extracted job model (Adapter Layer)
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Source-Agnostic  │  Transforms extracted job to canonical representation
│  Normalizer      │  (Application Layer)
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│   CanonicalJob   │  Platform-agnostic normalized vacancy model
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│    Repository    │  Instantiates frozen Pydantic Domain Model
│  Domain Mapper   │  (src/domain/vacancies.py)
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│    JobVacancy    │  Immutable Domain Entity
└──────────────────┘
```

### 5.1 Stage Definitions & Contract Mapping

1. **Search Discovery & RAW Search Storage:**
   - **Input:** Search parameters (`search_term="python"`, `page=1`).
   - **RAW Artifact:** Preserves exact HTML search page body as a `RawJobResource` instance (`resource_type="html_page"`, `content_type="text/html"`).
   - **Output:** `SearchResult` instance containing `external_job_id` (extracted from DOM `data-id`), `search_url`, and discovery metadata.

2. **Offer Acquisition & RAW Offer Storage:**
   - **Input:** `external_job_id`.
   - **RAW Artifact:** Preserves exact JSON offer API payload as a `RawJobResource` instance (`resource_type="json_api"`, `content_type="application/json"`).
   - **Output:** `RawJobResource` containing raw JSON payload string, HTTP status code, request/response headers, timestamp, and relative JSONL snapshot path.

3. **Parsing & OCC Extracted Job Construction:**
   - **Input:** `RawJobResource` (Offer JSON).
   - **Output:** `OCCExtractedJob` capturing dual representation (raw codes `iwt`, `icat`, `iscat` and human-readable text `lss`, `t`, `cn`, `ld`) without applying domain normalization.

4. **Source-Independent Normalization:**
   - **Input:** `OCCExtractedJob` / `ExtractedJob`.
   - **Output:** `CanonicalJob` with standardized fields (`work_modality`, `salary_min`, `salary_max`, `skills`, `quality_score`).
   - *Rule:* The normalizer does not know that the source was OCC.

5. **Domain Mapping:**
   - **Input:** `CanonicalJob`.
   - **Output:** `JobVacancy` (Domain Entity in `src/domain/vacancies.py`) constructed via Repository Mapper.

---

# 6. Data Preservation Policy & RAW Dual Artifacts (JSONL / HTML)

In accordance with scientific reproducibility principles (DATA_CONTRACTS.md §3.6):

1. **RAW Dual Artifact Preservation:** 
   - **Search HTML Evidence:** Raw HTML search result pages MUST be preserved in object/file storage (`resource_type="html_page"`). The raw HTML text is stored directly without artificial conversion to JSON.
   - **Offer JSON Evidence:** Raw JSON offer API responses MUST be stored in **JSONL** (JSON Lines) snapshot files (`resource_type="json_api"`).
2. **Lossless Storage & Auditability:** Upstream parser changes or schema updates can be remediated by re-running extractors over historical RAW snapshot files without re-crawling the web.
3. **Isolation of Unknown OCC Fields:**
   - OCC JSON responses contain parameters with unknown semantics (e.g., `ipo`, `iapo`, `it`, `os`, `ir`, `hk`, `icv`, `iu`).
   - Unknown fields MUST NOT be introduced into `CanonicalJob` or Domain models (`JobVacancy`).
   - Unknown fields MUST remain preserved exclusively within the `metadata` dictionary of `RawJobResource` or `OCCExtractedJob`. Unknowns MUST NOT be investigated or resolved speculatively during Phase 1.

---

# 7. Normalization & CanonicalJob Architectural Role

Normalization converts platform-specific observations (`OCCExtractedJob`) into clean canonical models (`CanonicalJob`).

### 7.1 Role & Boundaries of CanonicalJob
- **Platform-Agnostic:** `CanonicalJob` represents a normalized vacancy independent of its acquisition source (OCC today, LinkedIn or Indeed in future phases).
- **No OCC Internal Codes:** `CanonicalJob` MUST NOT contain internal OCC codes (`iwt`, `icat`, `iscat`, `ipo`, `iapo`).
- **Zero Infrastructure Dependencies:** `CanonicalJob` has zero dependencies on HTTP, Playwright, BeautifulSoup, SQLAlchemy, or OCC JSON structures.
- **Outside Domain Layer:** `CanonicalJob` does NOT belong to `src/domain/`. It functions as a data contract between the acquisition/adapters layer and the domain repository mappers.
- **Distinct from CanonicalSkill:** `CanonicalJob` represents a normalized job vacancy. Skill normalization is a separate pipeline stage producing `CanonicalSkill` instances.

### 7.2 Key Normalization Rules
1. **Source Independence:** The normalizer function receives an `ExtractedJob` / `OCCExtractedJob` and MUST NOT contain conditional branches like `if source == "OCC"`.
2. **Work Modality Mapping:**
   - Source adapter interprets internal codes (e.g. `iwt = 0` $\to$ `WorkModality.OnSite`, `iwt = 1` $\to$ `WorkModality.Hybrid`, `iwt = 2` $\to$ `WorkModality.Remote`) or text (`"Presencial"`, `"Híbrido"`, `"Remoto"`) prior to canonical model instantiation.
   - Unrecognized / missing $\to$ `WorkModality.Unspecified`.
3. **Salary Parsing:**
   - Direct numerical bounds (`smin`, `smax`) from raw payload are preferred.
   - Text expressions in `salary_text` (e.g., `"$25,000 - $35,000 Mensual"`) are parsed using standard currency regex patterns.
   - Missing salary values MUST remain `NULL` (`None`). Synthetic defaults or mean imputations are strictly forbidden (DATA_CONTRACTS.md §11).
4. **Skill Normalization:**
   - OCC explicit skill tags (`sk.sl`) are extracted as high-confidence `ExtractedSkill` instances (`confidence=1.0`, `source=API`).
   - Description text (`ld`) may be processed by NLP skill extractors as supplementary evidence.
   - Raw terms (e.g., `"python 3"`, `"Python"`, `"py"`) map to unified `CanonicalSkill` names.

---

# 8. Error Handling & Retry Policies

The acquisition architecture classifies errors into two distinct categories: **Transport Errors** (recoverable) and **Structural Errors** (non-recoverable).

```
                                    ┌───────────────────────┐
                                    │    Acquisition Error  │
                                    └───────────┬───────────┘
                                                │
                       ┌────────────────────────┴────────────────────────┐
                       ▼                                                 ▼
        ┌──────────────────────────────┐                  ┌──────────────────────────────┐
        │       Transport Error        │                  │       Structural Error       │
        ├──────────────────────────────┤                  ├──────────────────────────────┤
        │ • Network Timeout            │                  │ • Invalid / Malformed JSON   │
        │ • Connection Refused         │                  │ • Unexpected JSON Schema     │
        │ • HTTP 500, 502, 503, 504    │                  │ • Missing Mandatory Fields   │
        │ • HTTP 429 (Rate Limited)    │                  │ • HTTP 400, 401, 403, 404    │
        └──────────────┬───────────────┘                  └──────────────┬───────────────┘
                       │                                                 │
                       ▼                                                 ▼
        ┌──────────────────────────────┐                  ┌──────────────────────────────┐
        │ Configurable Exponential     │                  │  Immediate Failure Logging   │
        │ Backoff with Jitter          │                  │  (No Retries)                │
        └──────────────────────────────┘                  └──────────────────────────────┘
```

### 8.1 Recoverable Transport Errors
Errors resulting from temporary network or server issues justify automated retries:
- **Eligible Conditions:** Connection timeouts, socket drops, HTTP 500 (Internal Server Error), HTTP 502 (Bad Gateway), HTTP 503 (Service Unavailable), HTTP 504 (Gateway Timeout), HTTP 429 (Too Many Requests).
- **Retry Strategy:** Exponential backoff with random jitter.
- **Rate Limit Policy (HTTP 429):** Respect `Retry-After` header when provided by server; otherwise apply configurable base delay backoff.

### 8.2 Non-Recoverable Structural Errors
Permanent failures that cannot be fixed by retrying MUST fail immediately without repeating the operation:
- **Eligible Conditions:** Invalid JSON syntax, unparseable response body, missing mandatory fields (`external_job_id`, `title`), incompatible structural changes.
- **Outcome:** Log structural failure event to raw error log; skip to next job ID.

### 8.3 Conservative HTTP 4xx Status Handling

| HTTP Status | Category | Retry Policy | Architectural Rationale |
| :--- | :--- | :--- | :--- |
| **400 Bad Request** | Structural | **No Retry** | Request malformed; retrying will produce identical failure. |
| **401 Unauthorized** | Structural | **No Retry** | Missing/invalid authentication credentials. |
| **403 Forbidden** | Structural | **No Retry** | Access denied; indicates anti-bot blocking or permission change. |
| **404 Not Found** | Structural | **No Retry** | Target vacancy deleted or URL invalid. |
| **405 Method Not Allowed**| Structural | **No Retry** | Incorrect HTTP verb used. |
| **408 Request Timeout** | Transport | **Retry** | Server timing out; transient network congestion. |
| **409 Conflict** | Structural | **No Retry** | Resource state conflict; not recoverable via simple retry. |
| **410 Gone** | Structural | **No Retry** | Vacancy permanently removed. |
| **429 Too Many Requests**| Transport | **Retry** | Throttling applied; retry with exponential backoff & `Retry-After`. |

---

# 9. Rate Limiting & Throttling Architecture

Rate limiting is an infrastructure/adapter concern designed to maintain polite crawling and prevent IP blocks:

1. **Adapter Scope:** Rate limit logic resides entirely in `src/adapters/crawler/`. It MUST NOT exist within Domain entities or Application math functions.
2. **Configurable Delays:** Request delays (`min_delay_seconds`, `max_delay_seconds`) are fully configurable via environment settings.
3. **No Hardcoded Assumptions:** Specific numeric rate limits MUST NOT be hardcoded into the architecture until empirically established for OCC.

---

# 10. Verification & Test Strategy

To ensure Phase 1 software quality, implementation MUST satisfy automated testing criteria:

1. **Adapter Unit Tests:** Mock HTTP server responses to verify parsing of HTML search cards and JSON offer details (`OfferAPIResponse` $\to$ `ExtractedJob`).
2. **Transport & Retry Tests:** Simulate network timeouts and HTTP 5xx/429 responses to verify exponential backoff behavior and max retry limits.
3. **Normalizer Unit Tests:** Provide un-normalized `ExtractedJob` instances and verify deterministic transformation into `CanonicalJob` without external HTTP calls.
4. **Data Contract Conformance:** Verify that created contracts conform 100% with `DATA_CONTRACTS.md` schemas.
