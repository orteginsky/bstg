# TAREA: Última iteración documental antes de implementar Phase 1

## Contexto

Estamos desarrollando:

Bayesian Skill Transition Graph (BSTG)

El proyecto se encuentra en Architecture Freeze.

La documentación es la fuente de verdad y ninguna implementación debe comenzar mientras existan contradicciones arquitectónicas relevantes.

La arquitectura sigue:

- Clean Architecture
- Domain Driven Design
- Repository Pattern
- Arquitectura Hexagonal
- Domain puro
- Separación estricta entre infraestructura, adapters, application y domain

El objetivo de esta tarea NO es rediseñar la arquitectura de Phase 1.

El objetivo es realizar una última iteración documental pequeña para resolver tres ambigüedades identificadas durante la revisión de:

- AGENTS.md
- ADRs / DECISIONS.md
- H0_DOMAIN_DESIGN.md
- OCC_API.md
- DATA_CONTRACTS.md
- PHASE1_CRAWLER_ARCHITECTURE.md
- DOCUMENT_DEPENDENCIES.md
- PROJECT_STATUS.md
- MANIFEST.md

Debes leer completamente los documentos relevantes antes de modificar cualquiera.

---

# 1. DECISIÓN CONGELADA: CanonicalJob

Se ha decidido explícitamente que `CanonicalJob` será el contrato común utilizado para representar una vacante independientemente de la plataforma de origen.

La razón es que una misma vacante puede aparecer en más de una plataforma.

Por lo tanto, NO debemos crear una representación canónica específica de OCC.

La frontera conceptual será:

OCC-specific interpretation
        ↓
OCCExtractedJob
        ↓
source-independent normalization
        ↓
CanonicalJob

En el futuro podrían existir:

OCCExtractedJob
LinkedInExtractedJob
IndeedExtractedJob
etc.

y todos podrán transformarse hacia:

CanonicalJob

No implementar LinkedIn, Indeed ni ninguna otra plataforma.

No diseñar sus adapters.

No anticipar sus APIs.

Solamente dejar preparada la frontera arquitectónica para que puedan existir posteriormente.

---

# 2. Resolver ExtractedJob vs OCCExtractedJob

Revisar `PHASE1_CRAWLER_ARCHITECTURE.md` y `DATA_CONTRACTS.md`.

Actualmente existe ambigüedad sobre si `ExtractedJob` es un contrato genérico o si contiene información específica de OCC.

Debe resolverse explícitamente.

La recomendación arquitectónica a congelar es:

OCC Raw
    ↓
OCC-specific parsing / interpretation
    ↓
OCCExtractedJob
    ↓
source-independent normalization
    ↓
CanonicalJob
    ↓
Domain mapping
    ↓
JobVacancy

`OCCExtractedJob` puede contener campos específicos de OCC que todavía sean necesarios para la transformación, por ejemplo códigos como:

- iwt
- icat
- iscat

pero esos códigos NO deben propagarse al contrato `CanonicalJob` cuando exista una representación conceptual común.

Por ejemplo:

OCC:

iwt = 0

debe ser interpretado por el adapter como:

WorkModality.OnSite

antes de entrar en la normalización source-independent.

El normalizador NO debe contener lógica como:

if source == "OCC"

ni conocer códigos específicos de OCC.

La regla debe quedar documentada explícitamente:

> El Adapter interpreta la semántica específica de la fuente; Application normaliza conceptos comunes del dominio.

---

# 3. Definir el papel exacto de CanonicalJob

Revisar `DATA_CONTRACTS.md` y `H0_DOMAIN_DESIGN.md`.

No inventar campos arbitrariamente.

Determinar qué información de `CanonicalJob` está realmente respaldada por los contratos existentes.

Debe quedar explícito que:

`CanonicalJob`:

- representa una vacante normalizada independientemente de su fuente;
- puede recibir datos provenientes de diferentes plataformas;
- no contiene códigos internos específicos de OCC;
- no depende de HTTP;
- no depende de Playwright;
- no depende de SQLAlchemy;
- no depende de estructuras JSON de OCC;
- no pertenece al Domain Layer;
- funciona como contrato de datos entre adquisición/adapters y la siguiente etapa de transformación;
- debe poder ser producido por diferentes fuentes.

No confundir:

CanonicalJob

con:

CanonicalSkill

`CanonicalJob` representa una vacante laboral normalizada.

La normalización de skills es una transformación distinta y deberá respetar los contratos existentes.

Si `DATA_CONTRACTS.md` no contiene suficiente información para definir completamente algún campo de `CanonicalJob`, NO inventarlo.

En ese caso:

1. documentar la limitación;
2. preservar el alcance actual;
3. marcar la decisión como pendiente únicamente si realmente bloquea la implementación.

No crear nuevas decisiones innecesarias.

---

# 4. RAW acquisition: conservar Search Response y Offer Response

Se adopta explícitamente la decisión de conservar los artefactos RAW de adquisición antes de cualquier transformación.

La arquitectura debe reflejar:

Search acquisition
        ↓
RAW Search Artifact
        ↓
Job ID extraction

y:

Offer acquisition
        ↓
RAW Offer Artifact
        ↓
OCC-specific parsing
        ↓
OCCExtractedJob

La evidencia RAW debe conservarse en formato JSONL o mediante el mecanismo de artifact/snapshot ya establecido por `DATA_CONTRACTS.md`.

IMPORTANTE:

No inventar un formato nuevo si `DATA_CONTRACTS.md` ya define uno.

El objetivo es garantizar:

- reproducibilidad;
- auditoría;
- debugging;
- posibilidad de reprocesar datos;
- separación entre adquisición y transformación;
- trazabilidad de los datos originales.

---

# 5. Search HTML

OCC utiliza una página de búsqueda HTML para descubrir Job IDs.

Debe quedar explícito en `PHASE1_CRAWLER_ARCHITECTURE.md` si el contenido HTML original de búsqueda:

- se conserva directamente como RAW artifact;
- o se conserva mediante el mecanismo de snapshot/artifact definido por los contratos.

No debemos convertir artificialmente el HTML a JSON solamente para almacenarlo.

Si el sistema de almacenamiento RAW definido por `DATA_CONTRACTS.md` permite representar este contenido como artifact, utilizar ese mecanismo.

La arquitectura conceptual debe ser:

Search Page HTML
        ↓
RAW Search Artifact
        ↓
HTML Parser
        ↓
Job IDs

No:

Search Page HTML
        ↓
Parser
        ↓
discard original response

---

# 6. Offer JSON

Debe mantenerse explícitamente:

Offer API Response
        ↓
RAW Offer Artifact
        ↓
OCC Parser
        ↓
OCCExtractedJob

El JSON original debe conservarse antes de eliminar, transformar o interpretar campos.

Esto es especialmente importante porque `OCC_API.md` contiene:

- campos confirmados;
- campos parcialmente confirmados;
- hipótesis;
- campos desconocidos.

Los campos desconocidos NO deben desaparecer silenciosamente durante la adquisición.

Deben conservarse en RAW.

No es necesario que `OCCExtractedJob` represente todos los campos desconocidos.

---

# 7. No resolver Known Unknowns innecesariamente

NO investigar ni intentar resolver nuevamente:

- ipo
- iapo
- it
- os
- ir
- hk
- icv
- iu

salvo que alguno sea estrictamente necesario para definir los contratos actuales.

Su semántica continúa siendo desconocida.

La arquitectura debe encapsularlos como detalles de OCC y conservar el RAW correspondiente.

No convertir hipótesis en hechos.

---

# 8. No modificar innecesariamente el alcance de Phase 1

NO agregar:

- LinkedIn
- Indeed
- nuevas plataformas
- nuevos crawlers
- bases de datos
- SQLAlchemy
- FastAPI
- frontend
- microservicios
- Playwright como requisito
- nuevos endpoints OCC no investigados
- sistemas avanzados de rate limiting
- sistemas distribuidos
- procesamiento NLP avanzado

Phase 1 continúa centrada en OCC.

La arquitectura debe permitir evolución futura, pero no implementarla ni documentarla especulativamente.

---

# 9. Documentos que pueden modificarse

Realizar solamente los cambios necesarios en:

1. `PHASE1_CRAWLER_ARCHITECTURE.md`
2. `DATA_CONTRACTS.md`
3. `DOCUMENT_DEPENDENCIES.md`
4. `PROJECT_STATUS.md`
5. `MANIFEST.md`

Si alguno de estos documentos NO necesita modificación después de revisar su contenido, no modificarlo artificialmente.

No modificar:

- AGENTS.md
- ADRs existentes
- H0_DOMAIN_DESIGN.md
- DSM.md

salvo que encuentres una contradicción real que haga imposible implementar las decisiones anteriores.

Si encuentras una contradicción real, NO la corrijas automáticamente.

Detente y reporta:

- documento;
- sección;
- contradicción;
- por qué es relevante;
- decisión que requiere intervención humana.

---

# 10. Actualizar DOCUMENT_DEPENDENCIES.md

Registrar explícitamente las relaciones documentales introducidas o aclaradas.

Como mínimo debe quedar representado conceptualmente:

OCC_API.md
        ↓
PHASE1_CRAWLER_ARCHITECTURE.md

DATA_CONTRACTS.md
        ↓
PHASE1_CRAWLER_ARCHITECTURE.md

PHASE1_CRAWLER_ARCHITECTURE.md
        ↓
Phase 1 implementation

También debe quedar reflejada la relación de `CanonicalJob` y los contratos de datos correspondientes.

No inventar dependencias que no existan.

---

# 11. Actualizar PROJECT_STATUS.md

El documento fue creado antes de:

- OCC_API.md
- DATA_CONTRACTS.md
- PHASE1_CRAWLER_ARCHITECTURE.md

Por lo tanto, actualizarlo para reflejar el estado documental actual.

Debe quedar claro:

- qué documentación está congelada;
- qué decisiones están aceptadas;
- qué queda pendiente;
- si Phase 1 está lista para implementación;
- cuáles son los únicos blockers restantes, si existen.

No declarar "implementation ready" si existe una contradicción documental real.

---

# 12. Actualizar MANIFEST.md

Actualizar el índice únicamente si:

- se creó un documento nuevo;
- cambió el estado de un documento;
- cambió una dependencia relevante;
- cambió su función dentro de la arquitectura documental.

No alterar la estructura del proyecto sin necesidad.

---

# 13. Criterios de aceptación

La tarea se considera terminada solamente si:

### Arquitectura

Existe una frontera inequívoca:

OCC
 ↓
OCCExtractedJob
 ↓
CanonicalJob
 ↓
JobVacancy

### Fuente

El conocimiento específico de OCC está encapsulado en el Adapter.

### Normalización

`CanonicalJob` es source-independent.

### RAW

Se conserva:

Search HTML
+
Offer JSON

antes de transformarlos.

### Reproducibilidad

Los datos RAW pueden utilizarse posteriormente para reprocesar la extracción.

### Contratos

`DATA_CONTRACTS.md` y `PHASE1_CRAWLER_ARCHITECTURE.md` no se contradicen.

### Arquitectura

No se viola:

Infrastructure
      ↓
Adapters
      ↓
Application
      ↓
Domain

### Alcance

No se diseñan innecesariamente otras plataformas.

### Domain

No se introduce ninguna dependencia de OCC en `src/domain/`.

---

# 14. REGLA IMPORTANTE: no sobrearquitecturar

Esta es una última iteración documental antes de implementar.

NO convertir esta tarea en una nueva fase de investigación.

NO crear abstracciones adicionales sin necesidad.

NO crear nuevos documentos salvo que sean absolutamente necesarios.

NO diseñar futuras plataformas.

NO intentar resolver todos los unknowns de OCC.

La prioridad es:

1. eliminar ambigüedades;
2. establecer contratos;
3. preservar trazabilidad;
4. congelar la arquitectura;
5. comenzar implementación.

---

# 15. Formato de salida obligatorio del agente

Antes de modificar archivos:

### A. Diagnóstico

Indicar:

- qué documentos revisó;
- qué contradicciones encontró;
- qué decisiones ya estaban congeladas;
- qué decisiones requieren ajuste.

### B. Cambios propuestos

Enumerar exactamente qué modificará en cada archivo.

### C. Implementación documental

Realizar los cambios.

### D. Auditoría final

Presentar una tabla:

| Documento | Modificado | Consistente | Observaciones |
|---|---|---|---|

### E. Resultado

Clasificar el estado final como uno de:

- `READY_FOR_IMPLEMENTATION`
- `READY_WITH_MINOR_PENDING_DECISION`
- `BLOCKED_BY_CONTRADICTION`

Si el resultado es `BLOCKED_BY_CONTRADICTION`, NO continuar hacia implementación ni inventar una solución.

Si es `READY_FOR_IMPLEMENTATION`, indicar explícitamente que la siguiente etapa puede ser la implementación del crawler OCC.