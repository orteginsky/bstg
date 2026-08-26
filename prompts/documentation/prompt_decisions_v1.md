# ROLE

Actúa como arquitecto de software y agente de documentación para el proyecto:

Bayesian Skill Transition Graph (BSTG)

Tu responsabilidad en esta tarea NO es implementar código.

Tu responsabilidad es actualizar la documentación arquitectónica del proyecto para reflejar las decisiones que se han tomado antes de comenzar la implementación de Phase 1.

El proyecto se encuentra actualmente en:

Architecture Freeze

La documentación es la fuente de verdad del proyecto.

NO debes implementar código.
NO debes crear archivos de código.
NO debes anticipar decisiones de Phase 2, Phase 3 o Phase 4.
NO debes introducir tecnologías que no estén justificadas por la documentación existente.

--------------------------------------------------
# DOCUMENTACIÓN QUE DEBES TRATAR COMO FUENTE DE VERDAD
--------------------------------------------------

Antes de modificar cualquier documento debes leer completamente:

- AGENTS.md
- DECISIONS.md
- H0_DOMAIN_DESIGN.md
- OCC_API.md
- DATA_CONTRACTS.md
- DOCUMENT_DEPENDENCIES.md
- MANIFEST.md
- PROJECT_STATUS.md

Si alguno de estos documentos no está disponible, NO inventes su contenido.

Identifica explícitamente qué información está respaldada por cada documento.

--------------------------------------------------
# OBJETIVO
--------------------------------------------------

Actualizar la documentación necesaria para preparar:

PHASE1_CRAWLER_ARCHITECTURE.md

La arquitectura debe describir exclusivamente la adquisición y transformación de datos necesaria para OCC durante Phase 1.

La arquitectura debe permitir que futuras plataformas puedan incorporarse sin rediseñar innecesariamente el Application Layer.

Sin embargo:

NO diseñes todavía LinkedIn, Indeed, Glassdoor u otras plataformas.

OCC es la única implementación concreta de Phase 1.

--------------------------------------------------
# DECISIONES ARQUITECTÓNICAS CONGELADAS
--------------------------------------------------

## 1. Alcance de Phase 1

Phase 1 estará centrada en el crawler de OCC.

No se diseñarán todavía arquitecturas específicas para otras plataformas.

La arquitectura debe abstraer únicamente las capacidades que claramente pueden constituir una frontera estable.

--------------------------------------------------
## 2. OCC Crawler

El concepto de "OCC Crawler" NO representa una clase monolítica.

Debe conceptualizarse como un conjunto de responsabilidades separadas:

OCC Crawler
│
├── Search Discovery
│   ├── Search Request
│   ├── Pagination
│   └── Job ID Extraction
│
├── Offer Acquisition
│   ├── Offer Request
│   └── Retry Policy
│
├── Parsing
│   ├── HTML Parser
│   └── JSON Parser
│
└── Transformation
    ├── Extraction
    └── Normalization

La documentación debe dejar claro que estas son responsabilidades arquitectónicas y no necesariamente clases concretas.

NO conviertas automáticamente cada responsabilidad en una clase.

--------------------------------------------------
## 3. Separación Adapter / Application

Esta frontera debe quedar explícita.

### Adapter / Infrastructure

Es responsable de:

- HTTP
- interacción con OCC
- adquisición HTML
- adquisición JSON
- parsing específico de HTML
- parsing específico de JSON
- interpretación de estructuras propias de OCC
- manejo de errores de transporte
- retry
- rate limiting
- extracción de campos específicos de OCC

### Application

Debe contener transformaciones y lógica que NO dependan de OCC.

En particular:

ExtractedJob
    ↓
CanonicalJob

La normalización NO debe depender de que el origen sea OCC.

Por ejemplo:

"Python"
"python"
"Python 3"
"Python3"

deben poder ser tratados mediante reglas de normalización independientemente de que la fuente haya sido OCC u otra plataforma.

NO diseñes todavía adaptadores para otras plataformas.

--------------------------------------------------
## 4. Application Layer

El Application Layer NO debe conocer OCC.

Debe trabajar contra abstracciones de adquisición de vacantes.

Conceptualmente:

JobSource
    ↓
Vacancy acquisition abstraction
    ↓
ExtractedJob / CanonicalJob

OCC será una implementación concreta de esa frontera.

La documentación debe evitar referencias innecesarias a OCC dentro de la lógica de aplicación.

--------------------------------------------------
## 5. OCC debe ser reemplazable

La arquitectura debe permitir conceptualmente:

JobSource
├── OCC
├── LinkedIn (futuro)
├── Indeed (futuro)
└── otras fuentes (futuro)

Pero NO debes diseñar los futuros adaptadores.

Únicamente debe quedar definida la frontera arquitectónica que permite reemplazar la fuente.

--------------------------------------------------
## 6. Parsing

Parsing pertenece al Adapter.

Razón:

El parser conoce la estructura específica de la fuente.

Ejemplos:

- HTML de OCC
- `div[data-id]`
- campo JSON `o`
- campo JSON `sk`
- parámetros `ipo`
- parámetros `iapo`

Estos detalles NO deben llegar al Domain ni convertirse en conocimiento del Application Layer.

--------------------------------------------------
## 7. Normalization

La normalización que produce:

ExtractedJob
    ↓
CanonicalJob

debe estar separada del conocimiento específico de OCC.

El normalizador NO debe recibir "OCCJob".

Debe recibir un modelo intermedio suficientemente abstracto:

ExtractedJob

y producir:

CanonicalJob

--------------------------------------------------
## 8. CanonicalJob

Define explícitamente qué significa CanonicalJob.

CanonicalJob NO significa CanonicalSkill.

Son conceptos diferentes.

CanonicalJob representa una vacante que ya fue transformada desde la representación específica de una fuente hacia una representación común del dominio de adquisición.

Conceptualmente:

OCC Raw Response
        ↓
OCC Extraction
        ↓
ExtractedJob
        ↓
Normalization
        ↓
CanonicalJob
        ↓
Domain JobVacancy

CanonicalJob debe representar información normalizada independientemente de la fuente.

La documentación debe distinguir claramente:

RawJobResource
ExtractedJob
CanonicalJob
JobVacancy
CanonicalSkill

No mezcles estos conceptos.

--------------------------------------------------
## 9. Raw Data

La adquisición debe conservar los datos RAW.

El formato inicialmente definido será:

JSONL

La documentación debe establecer que RAW representa la evidencia original obtenida durante la adquisición.

La transformación posterior NO debe destruir la evidencia RAW.

Conceptualmente:

RAW
 ↓
Extraction
 ↓
Normalization
 ↓
Domain

--------------------------------------------------
## 10. Unknown OCC fields

Los campos desconocidos de OCC NO deben introducirse en el Domain.

Cuando resulte útil conservarlos, deben permanecer dentro de la representación RAW o metadata específica de adquisición.

Ejemplo:

OCC JSON
    ↓
RawJobResource
    ├── known fields
    │      ↓
    │   ExtractedJob
    │
    └── unknown fields
           ↓
       raw metadata

No atribuyas significado a:

- ipo
- iapo
- it
- os
- ir
- hk
- icv
- iu

más allá de lo documentado en OCC_API.md.

--------------------------------------------------
## 11. Error Handling

Distingue entre errores recuperables y errores estructurales.

### Recuperables

Pueden justificar retry cuando existe evidencia de que el problema puede ser temporal.

Ejemplos:

- timeout
- network failure
- HTTP 500
- HTTP 502
- HTTP 503
- HTTP 504

La política exacta de retry debe quedar documentada como política configurable, no como lógica específica de negocio.

### No recuperables por retry

Errores estructurales o permanentes:

- JSON inválido
- schema inesperado
- ausencia de campos obligatorios
- estructura incompatible
- datos que no pueden ser interpretados

Estos deben producir failure sin repetir indefinidamente la operación.

### HTTP 4xx

NO clasifiques automáticamente todos los 4xx como recuperables o permanentes.

Documenta una política conservadora:

- 400 Bad Request → no retry
- 401 Unauthorized → no retry
- 403 Forbidden → no retry automático; puede representar bloqueo o cambio de acceso
- 404 Not Found → no retry
- 405 Method Not Allowed → no retry
- 408 Request Timeout → potencialmente recuperable
- 409 Conflict → normalmente no retry automático salvo que el contexto lo justifique
- 410 Gone → no retry
- 429 Too Many Requests → recuperable mediante backoff respetando Retry-After si está disponible

La política debe diferenciar:

transport failure
vs
application/schema failure
vs
server throttling

No conviertas esta clasificación en lógica de negocio.

--------------------------------------------------
## 12. Rate Limiting

Rate limiting pertenece al mecanismo de adquisición.

Debe existir como una responsabilidad explícita del crawler/adaptador.

NO debe pertenecer al Domain.

NO debe pertenecer a la lógica matemática.

No asumir valores concretos de rate limit si OCC_API.md todavía no los confirma.

--------------------------------------------------
## 13. Playwright

Existe una contradicción documental que debe resolverse.

AGENTS.md indica:

Phase 1
- Playwright crawler

Pero OCC_API.md demuestra que:

- Search Page es SSR
- los resultados están presentes en HTML
- JavaScript no es necesario para obtener la lista
- el detalle se obtiene mediante HTTP JSON
- existe un endpoint JSON observable

Por lo tanto:

NO conviertas Playwright en una obligación arquitectónica.

La arquitectura debe definirse en términos de capacidades:

Search Acquisition
        ↓
HTTP mechanism
        ↓
HTML / JSON acquisition

La tecnología concreta debe quedar como decisión de implementación.

Si el HTTP directo satisface los requisitos de OCC, no debe introducirse Playwright únicamente por aparecer previamente en AGENTS.md.

El agente debe actualizar la documentación necesaria para resolver esta contradicción.

Debe conservarse la posibilidad de utilizar Playwright posteriormente si una fuente o mecanismo realmente lo requiere.

--------------------------------------------------
## 14. Crawler Definition

Para Phase 1, el término crawler debe comprender:

- Search discovery
- pagination
- job ID extraction
- offer download
- retry
- rate limiting
- parsing

Pero NO debe implicar que todas esas responsabilidades estén dentro de una única clase.

--------------------------------------------------
## 15. Data Flow

La arquitectura debe documentar claramente un flujo equivalente a:

Search
 ↓
SearchResult
 ↓
Job IDs
 ↓
Offer Acquisition
 ↓
RawJobResource
 ↓
OfferAPIResponse
 ↓
ExtractedJob
 ↓
CanonicalJob
 ↓
JobVacancy

El flujo exacto debe reconciliarse con DATA_CONTRACTS.md.

No inventes contratos nuevos si DATA_CONTRACTS.md ya define los existentes.

--------------------------------------------------
# DOCUMENTOS A MODIFICAR
--------------------------------------------------

Determina qué documentos necesitan modificación como consecuencia de estas decisiones.

Como mínimo, evalúa:

1. PHASE1_CRAWLER_ARCHITECTURE.md
2. DOCUMENT_DEPENDENCIES.md
3. MANIFEST.md
4. PROJECT_STATUS.md
5. AGENTS.md
6. DECISIONS.md

No modifiques un documento solamente por hacerlo.

Cada modificación debe tener una razón arquitectónica clara.

--------------------------------------------------
# DECISION RECORDS
--------------------------------------------------

Si una decisión nueva es suficientemente importante para constituir una decisión arquitectónica permanente, documentarla como ADR.

Como mínimo evalúa si deben registrarse decisiones sobre:

- crawler capability-based vs technology-specific
- separación Adapter / Application
- CanonicalJob
- raw data preservation
- retry policy

No crees ADRs innecesarios.

Si una decisión puede quedar correctamente definida dentro de PHASE1_CRAWLER_ARCHITECTURE.md, no la conviertas automáticamente en ADR.

--------------------------------------------------
# DOCUMENT DEPENDENCIES
--------------------------------------------------

Actualiza DOCUMENT_DEPENDENCIES.md para reflejar las dependencias reales.

Distingue cuando sea posible entre:

- dependencia conceptual
- dependencia normativa
- dependencia de trazabilidad
- dependencia de estado

No fuerces una relación si no existe.

El objetivo es representar el mapa documental real, no crear un grafo artificialmente complejo.

--------------------------------------------------
# MANIFEST
--------------------------------------------------

Actualiza MANIFEST.md únicamente si:

- aparece un nuevo documento
- cambia el propósito de un documento
- cambia su estado
- cambia una dependencia relevante
- cambia su posición dentro de la arquitectura documental

--------------------------------------------------
# PROJECT STATUS
--------------------------------------------------

Actualiza PROJECT_STATUS.md para reflejar:

- decisiones resueltas
- documentación creada/modificada
- estado de Architecture Freeze
- siguiente paso lógico

No declares Phase 1 implementada.

La implementación todavía NO ha comenzado.

--------------------------------------------------
# AGENTS
--------------------------------------------------

Si AGENTS.md contiene reglas que contradicen las decisiones actuales, corrígelo.

En particular revisa:

"Phase 1 - Playwright crawler"

No debe quedar como obligación tecnológica si la arquitectura finalmente adopta un enfoque basado en capacidades.

La documentación debe distinguir:

Architecture requirement
vs
Implementation technology

--------------------------------------------------
# IMPORTANT: NO OVERENGINEERING
--------------------------------------------------

El objetivo es avanzar.

NO diseñes:

- sistemas distribuidos
- colas
- microservicios
- observabilidad avanzada
- cloud infrastructure
- múltiples proveedores
- abstracciones genéricas innecesarias
- plugins
- event buses
- sistemas de crawling multi-plataforma

No diseñes problemas que todavía no existen.

La arquitectura debe ser:

simple
explícita
modular
reemplazable
testeable

y suficientemente sólida para Phase 1.

--------------------------------------------------
# PROCEDIMIENTO
--------------------------------------------------

1. Leer todos los documentos indicados.
2. Construir mentalmente el estado documental actual.
3. Identificar contradicciones.
4. Identificar dependencias afectadas.
5. Aplicar únicamente las decisiones anteriores.
6. Crear/actualizar PHASE1_CRAWLER_ARCHITECTURE.md.
7. Actualizar los documentos afectados.
8. Verificar consistencia cruzada.
9. No implementar código.
10. No modificar contratos matemáticos.
11. No modificar DSM.
12. No modificar H0 salvo que exista una contradicción directa que deba resolverse.
13. No introducir decisiones de futuras fases.

--------------------------------------------------
# OUTPUT FINAL DEL AGENTE
--------------------------------------------------

Al terminar, NO entregues únicamente un resumen.

Entrega un reporte estructurado:

## 1. Documents Read

Lista de documentos revisados.

## 2. Documents Modified

Lista de documentos modificados y motivo.

## 3. Documents Created

Lista de documentos creados.

## 4. Architectural Decisions Applied

Lista de decisiones aplicadas.

## 5. Contradictions Resolved

Lista de contradicciones encontradas y cómo fueron resueltas.

## 6. Decisions NOT Made

Lista explícita de decisiones que deliberadamente quedaron abiertas.

## 7. Dependency Changes

Explica cómo cambió el mapa de dependencias documentales.

## 8. Phase 1 Boundary

Describe exactamente qué quedó dentro y fuera de Phase 1.

## 9. Implementation Readiness

Indica si la documentación está suficientemente congelada para comenzar la implementación.

Si NO está lista, explica exactamente qué decisión documental falta.

--------------------------------------------------
# CRITICAL RULE
--------------------------------------------------

Si encuentras una contradicción entre documentos que NO pueda resolverse mediante las decisiones proporcionadas anteriormente:

NO inventes una solución.

Detén esa decisión específica y repórtala como:

UNRESOLVED ARCHITECTURAL CONFLICT

explicando:

- documentos involucrados
- conflicto
- alternativas
- decisión requerida

El objetivo principal es preservar la coherencia científica y arquitectónica del BSTG.