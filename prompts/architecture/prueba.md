Exactamente. **Ese es el siguiente paso: detectar las decisiones arquitectónicas faltantes antes de redactar `PHASE1_CRAWLER_ARCHITECTURE.md`.**

Y, dado que estamos en *Architecture Freeze*, yo cambiaría ligeramente el objetivo de este paso:

> **No debemos decidir todavía. Debemos identificar qué decisiones necesita tomar el proyecto y cuáles ya están implícitamente resueltas por la documentación existente.**

Con los documentos que ya revisamos (`AGENTS.md`, `DECISIONS.md`, `H0_DOMAIN_DESIGN.md`, `OCC_API.md`, `DATA_CONTRACTS.md` y `DOCUMENT_DEPENDENCIES.md`), podemos empezar a construir esa matriz.

## 1. Decisiones que ya parecen estar resueltas

Estas **no deberían volver a discutirse** al diseñar el crawler, salvo que encontremos una contradicción documental.

### Arquitectura

Está establecido:

```text
Infrastructure
      ↓
Adapters
      ↓
Application
      ↓
Domain
```

y las dependencias deben apuntar hacia el interior. `AGENTS.md` lo establece explícitamente.

Por tanto:

```text
OCC / HTTP / Playwright
        ↓
   OCC Adapter
        ↓
   Application
        ↓
     Domain
```

El crawler **no puede introducir lógica de negocio en infraestructura/adapters**.

---

### Dominio

`H0_DOMAIN_DESIGN.md` establece que el dominio:

* es Pydantic v2;
* es inmutable;
* no conoce SQLAlchemy;
* no conoce PostgreSQL;
* no conoce Playwright;
* no conoce infraestructura.

Por tanto, ya tenemos una decisión importante:

> El crawler jamás puede producir directamente entidades de dominio a partir del HTML/JSON de OCC.

Debe existir una transformación intermedia.

Esto coincide además con `OCC_API.md`, que establece:

```text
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

---

### Contratos de datos

`DATA_CONTRACTS.md` ya establece los contratos y productores/consumidores.

Esto significa que **no debemos inventar nuevos DTOs simplemente porque sean convenientes para implementar el crawler**.

Primero debemos comprobar si un nuevo contrato es realmente necesario.

---

### OCC

`OCC_API.md` ya determina varios aspectos:

```text
Search HTML
     ↓
extraer data-id
     ↓
Offer API
     ↓
JSON
```

También conocemos:

* URL de búsqueda;
* paginación;
* condiciones de parada;
* endpoint de oferta;
* parámetros `ipo` e `iapo`;
* headers mínimos;
* ausencia actual de autenticación;
* estructura JSON;
* skills;
* campos conocidos y desconocidos.

Por tanto, **no necesitamos tomar otra decisión sobre la estrategia básica de adquisición de OCC**.

---

# 2. Ahora sí: ¿qué decisiones faltan?

Aquí es donde empieza realmente nuestro trabajo.

Yo las clasificaría inicialmente en **cinco grupos**.

---

## A. Decisiones sobre responsabilidad

La primera pregunta es:

> **¿Qué componente es responsable de cada transformación?**

Tenemos:

```text
HTML
 ↓
SearchResult
 ↓
RawJobResource
 ↓
ExtractedJob
 ↓
CanonicalJob
 ↓
JobVacancy
```

Pero necesitamos determinar formalmente quién hace cada cosa.

Por ejemplo:

| Transformación                    | ¿Quién la realiza? |
| --------------------------------- | ------------------ |
| HTML → Job IDs                    | ¿OCC crawler?      |
| Job IDs → `SearchResult`          | ¿OCC crawler?      |
| `SearchResult` → `RawJobResource` | ¿Downloader?       |
| `RawJobResource` → `ExtractedJob` | ¿Extractor?        |
| `ExtractedJob` → `CanonicalJob`   | ¿Normalizer?       |
| `CanonicalJob` → `JobVacancy`     | ¿Mapper?           |

`DATA_CONTRACTS.md` nos proporciona productores y consumidores conceptuales, pero ahora necesitamos determinar **qué componentes arquitectónicos concretos representan esos roles**.

Esta es probablemente la decisión más importante para `PHASE1_CRAWLER_ARCHITECTURE.md`.

---

# 3. B. ¿Quién orquesta el pipeline?

Necesitamos responder:

```text
¿Quién dice:

1. busca página
2. extrae IDs
3. descarga ofertas
4. parsea
5. normaliza
6. entrega resultados?
```

Hay varias posibilidades arquitectónicas:

```text
Application Use Case
        ↓
   OCC Port
        ↓
 OCC Adapter
```

o un pipeline más explícito:

```text
CrawlerOrchestrator
       ↓
SearchClient
       ↓
OfferClient
       ↓
Extractor
       ↓
Normalizer
```

Pero **no debemos escoger todavía**.

Esto es una decisión arquitectónica pendiente.

---

# 4. C. ¿Cuál es el límite entre Application y Adapter?

Esta es una decisión especialmente importante debido a Clean Architecture.

Por ejemplo:

### Opción 1

```text
OCC Adapter
    ├── HTTP
    ├── HTML parsing
    ├── JSON parsing
    └── normalization
```

### Opción 2

```text
OCC Adapter
    ├── HTTP
    └── raw response

Application
    ├── parsing
    ├── extraction
    └── normalization
```

No podemos escoger simplemente la que parezca más cómoda.

Tenemos que determinar qué significa **"adapter"** en BSTG.

`AGENTS.md` dice que los adapters son responsables de:

> "translating external systems into domain models"

pero también dice:

> "No business logic."

Esto deja una zona que debemos precisar:

**¿Parsing y normalización son adaptación o lógica de aplicación?**

Esa es una decisión pendiente.

---

# 5. D. ¿Qué significa "crawler" en BSTG?

Tenemos que fijar el alcance de la palabra `crawler`.

¿El crawler es:

```text
HTTP client + HTML parser
```

o:

```text
Search discovery
+ pagination
+ ID extraction
+ offer download
+ retry
+ rate limiting
+ parsing
```

?

`OCC_API.md` describe la estrategia de adquisición, pero **no define todavía el límite arquitectónico del componente crawler**.

Por eso esta decisión debe aparecer en `PHASE1_CRAWLER_ARCHITECTURE.md`.

---

# 6. E. ¿Cómo se manejan errores de adquisición?

`OCC_API.md` establece stop conditions:

```text
404
403
no div[data-id]
```

Pero eso no responde completamente:

* ¿Qué ocurre con un `500`?
* ¿Qué ocurre con timeout?
* ¿Qué ocurre si una oferta devuelve JSON inválido?
* ¿Qué ocurre si falta `o`?
* ¿Qué ocurre si falta `sk`?
* ¿Qué ocurre si una oferta individual falla?
* ¿Se aborta toda la ejecución?
* ¿Se registra el error y continúa?
* ¿Se reintenta?
* ¿Cuántas veces?

Aquí hay una decisión arquitectónica pendiente.

Y es importante porque puede afectar posteriormente a los contratos de adquisición.

---

# 7. F. ¿Dónde se almacenan los datos RAW?

Esta es otra decisión que todavía no deberíamos inventar.

Tenemos:

```text
RawJobResource
```

pero necesitamos saber qué significa operacionalmente.

¿Es:

```text
RawJobResource
    ↓
memoria
```

o:

```text
RawJobResource
    ↓
filesystem
```

o:

```text
RawJobResource
    ↓
snapshot
```

o incluso:

```text
RawJobResource
    ↓
repository
```

?

Además, `AGENTS.md` dice que actualmente estamos en:

> **Phase 0 — Local Simulation**

y que Playwright y PostgreSQL pertenecen a fases posteriores.

Por tanto, **no debemos asumir todavía PostgreSQL como solución**.

Esta decisión necesita estar explícitamente alineada con el modelo de fases.

---

# 8. G. ¿Playwright realmente es necesario?

Aquí hay una cuestión interesante.

`AGENTS.md` define:

```text
Phase 1
- Playwright crawler
```

pero `OCC_API.md` dice que:

> la página de búsqueda es SSR y JavaScript no es necesario para obtener la lista.

Por lo tanto tenemos una potencial **tensión documental**:

```text
AGENTS.md
     │
     ▼
Phase 1 = Playwright crawler


OCC_API.md
     │
     ▼
Search page = SSR
JavaScript not required
```

Esto **no significa necesariamente que exista una contradicción**.

Playwright podría utilizarse simplemente como mecanismo de adquisición aunque JavaScript no sea necesario.

Pero antes de congelar la arquitectura del crawler debemos aclarar:

> **¿Playwright es una obligación arquitectónica o simplemente la tecnología inicialmente prevista para Phase 1?**

Esta pregunta merece atención.

---

# 9. H. ¿Qué interfaz necesita el Application Layer?

Si seguimos Ports & Adapters / Hexagonal Architecture, necesitamos definir algo conceptualmente parecido a:

```text
Application
    │
    ▼
  Port
    │
    ▼
OCC Adapter
```

Pero todavía falta decidir qué representa ese port.

Por ejemplo, conceptualmente podría ser:

```text
JobSource
```

o:

```text
VacancyAcquisitionPort
```

o algo específico de OCC.

La decisión importante no es el nombre.

Es:

> **¿El Application Layer debe conocer OCC o solamente conocer una abstracción de adquisición de vacantes?**

Para una arquitectura hexagonal limpia, esta es una decisión fundamental.

---

# 10. I. ¿OCC debe ser reemplazable?

Relacionado con lo anterior:

El proyecto tiene como objetivo:

> extraer vacantes desde distintas plataformas.

Actualmente:

```text
OCC
```

es la primera.

Por tanto debemos decidir si la arquitectura debe quedar desde Phase 1 como:

```text
           ┌── OCC
JobSource ─┼── LinkedIn
           ├── Indeed
           └── ...
```

o si Phase 1 puede ser deliberadamente específica:

```text
Application
     ↓
OCC Port
     ↓
OCC Adapter
```

Esto tiene consecuencias importantes para DDD y Hexagonal Architecture.

**No deberíamos generalizar por anticipación sin justificarlo**, especialmente porque `AGENTS.md` explícitamente dice:

> "Do not anticipate future phases unless explicitly instructed."

Así que esta decisión merece especial cuidado.

---

# 11. J. ¿Qué hacemos con las incertidumbres de OCC?

`OCC_API.md` tiene varios campos:

```text
ipo
iapo
it
os
ir
hk
icv
iu
```

y explícitamente dice que no deben utilizarse hasta entenderlos.

Esto ya es una regla.

Pero necesitamos decidir si el adapter:

### Opción A

Los descarta.

```text
OCC JSON
   ↓
solo campos conocidos
```

### Opción B

Los conserva en una estructura raw:

```text
OCC JSON
   ↓
RawJobResource
   ↓
Known fields → ExtractedJob
Unknown fields → raw metadata
```

### Opción C

Los registra como evidencia pero no los expone al dominio.

Esto tiene implicaciones para reproducibilidad y futuras investigaciones.

---

# 12. K. ¿Qué significa exactamente "CanonicalJob"?

Este punto merece especial atención.

`OCC_API.md` termina:

```text
ExtractedJob
    ↓
CanonicalJob
    ↓
JobVacancy
```

pero tenemos que distinguir:

```text
CanonicalJob
```

de:

```text
JobVacancy
```

porque `JobVacancy` ya es una entidad del dominio definida por `H0_DOMAIN_DESIGN.md`.

Entonces debemos responder:

> ¿Qué información puede contener `CanonicalJob` que todavía no pertenece al dominio?

Esta es una decisión muy importante para evitar contaminar el Domain Layer con información específica de OCC.

---

# 13. Nuestra matriz de decisiones pendientes

Con lo que tenemos hasta ahora, yo la dejaría así:

| ID          | Decisión                                 | Estado                 |
| ----------- | ---------------------------------------- | ---------------------- |
| CRAWLER-001 | Responsabilidad de cada transformación   | 🔴 Pendiente           |
| CRAWLER-002 | Orquestación del pipeline                | 🔴 Pendiente           |
| CRAWLER-003 | Límite Adapter/Application               | 🔴 Pendiente           |
| CRAWLER-004 | Alcance exacto del crawler               | 🔴 Pendiente           |
| CRAWLER-005 | Política de errores/reintentos           | 🔴 Pendiente           |
| CRAWLER-006 | Estrategia de almacenamiento RAW         | 🔴 Pendiente           |
| CRAWLER-007 | Papel obligatorio/opcional de Playwright | 🟡 Requiere aclaración |
| CRAWLER-008 | Puerto de adquisición                    | 🔴 Pendiente           |
| CRAWLER-009 | Reemplazabilidad de OCC                  | 🔴 Pendiente           |
| CRAWLER-010 | Tratamiento de campos OCC desconocidos   | 🟡 Parcial             |
| CRAWLER-011 | Límite `CanonicalJob` / `JobVacancy`     | 🔴 Pendiente           |

**No considero estas decisiones como decisiones tomadas.** Son preguntas que debemos resolver antes del freeze.

---

# 14. Pero todavía NO las resolvería

Este es un punto importante para mantener nuestro proceso disciplinado.

Ahora estamos aquí:

```text
DOCUMENTACIÓN EXISTENTE
        ↓
DETECTAR DECISIONES
        ↓
👉 ESTAMOS AQUÍ
        ↓
RESOLVER DECISIONES
        ↓
PHASE1_CRAWLER_ARCHITECTURE.md
```

No deberíamos saltar directamente a:

> "El crawler tendrá estos componentes..."

porque eso convertiría una inferencia nuestra en una decisión arquitectónica.

Lo correcto es que ahora tomemos cada `CRAWLER-XXX` y determinemos:

1. **¿Realmente necesita una decisión?**
2. **¿Existe ya una decisión implícita en algún documento?**
3. **¿Qué documentos condicionan esa decisión?**
4. **¿La decisión requiere investigación externa?**
5. **¿La decisión requiere una decisión tuya?**
6. **¿Debe convertirse en un ADR?**

Eso nos llevará naturalmente al paso 5 de tu plan:

```text
Detectar decisiones faltantes
             ↓
Resolver decisiones necesarias
```

Y **solamente después** redactaremos `PHASE1_CRAWLER_ARCHITECTURE.md`.

Mi recomendación es que **no deleguemos todavía esta lista a un agente para que "la resuelva"**. Primero debemos establecer nosotros el conjunto de decisiones y, para cada una, distinguir qué está determinado por los SSoT y qué realmente requiere criterio arquitectónico.
