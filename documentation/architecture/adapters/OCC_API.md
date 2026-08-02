# OCC_API.md

> **Document:** OCC Adapter – Reverse Engineering Notes
>
> **Project:** Bayesian Skill Transition Graph (BSTG)
>
> **Platform:** OCC Mundial
>
> **Version:** 0.1.0
>
> **Status:** Draft
>
> **Last Update:** August 2026

---

# 1. Purpose

This document describes the publicly observable API used by OCC Mundial to display job vacancies.

The objective is **not** to document the complete OCC platform, but only the endpoints required by the BSTG acquisition pipeline.

The information contained here was obtained through browser network inspection (Chromium DevTools).

---

# 2. Acquisition Strategy

The crawler is divided into two independent stages.

```
Search Page (HTML)

        │

        ▼

Extract Job IDs

        │

        ▼

Offer API (JSON)

        │

        ▼

Canonical Extraction
```

The HTML page is only used to discover available vacancies.

The detailed information is obtained from a JSON endpoint.

---

# 3. Search Endpoint

## URL Pattern

```
GET

https://www.occ.com.mx/empleos/de-{search_term}/
```

Examples

```
https://www.occ.com.mx/empleos/de-python/

https://www.occ.com.mx/empleos/de-data-analyst/
```

---

## Pagination

```
?page=N
```

Example

```
https://www.occ.com.mx/empleos/de-python/?page=5
```

---

## Rendering Strategy

Server-Side Rendered (SSR)

The complete list of vacancies is already contained in the HTML response.

JavaScript is not required to obtain the list.

---

## Stop Conditions

Crawler should stop when one of the following occurs:

- HTTP 404
- HTTP 403
- No `div[data-id]` elements found

---

# 4. Job Card Structure

Each vacancy appears as

```html
<div
    data-id="21271495"
    data-i="12"
    id="jobcard-21271495">
```

---

## Confirmed Fields

| HTML Attribute | Meaning | Status |
|---------------|---------|--------|
| data-id | OCC Job Identifier | ✅ Confirmed |
| id | DOM Identifier | ✅ Confirmed |
| data-i | Position inside current search page | ✅ Confirmed |

---

# 5. Offer Detail Endpoint

## Base URL

```
https://oferta.occ.com.mx
```

---

## Endpoint

```
GET

/offer/{job_id}/d/j
```

Example

```
GET

https://oferta.occ.com.mx/offer/21225344/d/j
```

---

## Required Query Parameters

Observed request

```
?ipo=41&iapo=1
```

---

## Parameter Analysis

| Parameter | Status | Notes |
|-----------|--------|------|
| job_id | ✅ Confirmed | Extracted from HTML (`data-id`) |
| ipo | 🟡 Required | Unknown meaning. Removing or modifying it invalidates the request. |
| iapo | 🟡 Required | Unknown meaning. Removing it invalidates the request. |

Current hypothesis:

The parameters appear to be required by the backend but their semantic meaning remains unknown.

No evidence has yet been found that they depend on the selected vacancy.

---

# 6. Authentication

Current evidence indicates that authentication is **not required**.

The following resources are publicly accessible:

- Search results
- Job detail endpoint

This assumption should be periodically revalidated.

---

# 7. HTTP Request

## Method

```
GET
```

---

## Response Format

```
application/json
```

---

## Cache

```
CloudFront CDN

Cache-Control: public,max-age=600
```

Responses appear to be cached for approximately ten minutes.

---

# 8. Minimal Required Headers

Current experiments indicate that only a minimal set of headers is required.

| Header | Required |
|---------|----------|
| User-Agent | Yes |
| Origin | Yes |
| Referer | Yes |

Example

```
Origin: https://www.occ.com.mx

Referer: https://www.occ.com.mx/

User-Agent:
Mozilla/5.0 (...)
```

---

# 9. JSON Structure

The response is organized into several sections.

```
o
```

Offer information

---

```
c
```

Company information

---

```
sk
```

Detected skills

---

```
e
```

Additional metadata

---

```
s
```

Session / statistics

---

```
kq
```

Unknown purpose

---

# 10. Confirmed Field Mapping

## Offer (`o`)

| JSON Field | Meaning | Status |
|------------|---------|--------|
| eoi | Job ID | ✅ |
| t | Job title | ✅ |
| cn | Company | ✅ |
| cat | Category | ✅ |
| scat | Subcategory | ✅ |
| l | Location | ✅ |
| me | Minimum education | ✅ |
| smin | Minimum salary | ✅ |
| smax | Maximum salary | ✅ |
| s | Representative salary | ✅ |
| lss | Salary text | ✅ |
| iwt | Work modality identifier | ✅ (numeric code) |
| lset | Employment type | ✅ |
| lsj | Working schedule | ✅ |
| dlur | Relative publication date | ✅ |
| ld | HTML description | ✅ |

# 10.1 Enumerated Fields

Several JSON fields returned by the OCC API are integer identifiers whose semantic meaning can be inferred by observing multiple vacancies.

The following mappings have been experimentally validated.

---

## Work Modality (`iwt`)

| Code | Meaning | URL |
|------|---------|-----|
| 0 | On-site | /empleos/tipo-en-oficina |
| 1 | Hybrid | /empleos/tipo-home-office-mixto |
| 2 | Remote | /empleos/tipo-home-office-remoto |

Status

✅ Confirmed

---

## Employment Type (`iet`)

| Code | Meaning |
|------|---------|
| 1 | Full-time |
| 2 | Part-time |

Status

✅ Partially Confirmed

Additional employment types may exist.

---

## Education (`me`)

Observed values

- Universitario sin título
- Universitario titulado

Unlike other fields, education is already returned as human-readable text.

No additional mapping is currently required.

---

## Category (`icat`)

Observed mapping

| Code | Category |
|------|----------|
| 9 | Ingeniería |
| 12 | Mercadotecnia - Publicidad - Relaciones Públicas |
| 17 | Tecnologías de la Información - Sistemas |

Status

🟡 Partial

Only observed values are documented.

---

## Subcategory (`iscat`)

Observed mapping

| Code | Subcategory |
|------|-------------|
| 24 | Ingeniería automotriz |
| 173 | Investigación de mercado |
| 240 | Consultoría TI |
| 241 | Pruebas - Control de calidad |
| 242 | Desarrollo de software - Programador |
| 248 | Redes - Telecomunicaciones |
| 411 | Inteligencia artificial |

Status

🟡 Partial

This mapping is expected to grow as additional vacancies are collected.

---

## Offer Status (`os`)

Observed values

| Code | Meaning |
|------|---------|
| 2 | Active (hypothesis) |

Status

🟡 Hypothesis

All inspected vacancies returned the value `2`.

Additional observations are required before assigning semantic meaning.

---

## Skills (`sk`)

```
sk

└── sl
```

Each element contains

| Field | Meaning |
|---------|---------|
| is | OCC Skill Identifier |
| sn | Skill Name |
| it | Unknown integer |

Example

```json
{
    "is":"6806873",
    "sn":"power bi"
}
```

---

# 11. Skills Strategy

The skills returned by OCC are **not considered exhaustive**.

Example

The description mentions

- SQL
- Python
- Adobe Analytics
- GA4
- Heatmaps

while the API only returns

- Excel
- Google Analytics
- Power BI

Therefore the acquisition pipeline shall combine two sources:

```
OCC API Skills

        │

        ├─────────────┐

        ▼             ▼

Skill Extractor (NLP)

        │

        ▼

Skill Merger

        │

        ▼

Canonical Skills
```

The API skills are treated as **high-confidence evidence**, not as the complete skill set.

---

# 12. Known Unknowns

The following elements remain undocumented.

| Field | Status |
|---------|--------|
| ipo | Required. Unknown semantics. |
| iapo | Required. Unknown semantics. |
| it (Skill) | Skill attribute. Unknown. |
| os | Constant value 2 observed in all analyzed vacancies. Semantic meaning still unknown. |
| ir | Unknown |
| hk | Unknown |
| icv | Unknown |
| iu | Unknown |

These fields should not be used by the crawler until their semantics are understood.

---

# 13. Integration with BSTG
Skill attribute. Unknown.
The OCC adapter will produce the following data contracts.

```
SearchResult

↓

OfferAPIResponse

↓

ExtractedJob

↓

CanonicalJob

↓

JobVacancy
```

The OCC API is considered an infrastructure component.

No JSON object may enter the Domain Layer directly.

---

# 14. Future Research

Remaining tasks:

- Investigate whether search results have a JSON endpoint.
- Determine if additional endpoints exist for companies or locations.
- Measure API rate limits.
- Evaluate CloudFront cache behavior.