Sí. Con todo el trabajo que has realizado hasta ahora (DSM, H0–H5, auditorías de arquitectura, auditorías matemáticas y la separación entre Dominio y Persistencia), yo **no escribiría una sola línea de código todavía**. Entraría primero en una etapa de **Architecture Freeze**.

La diferencia entre un proyecto que escala y uno que termina lleno de refactors suele ser justamente esta etapa.

---

# Fase 1 — Architecture Freeze

## Paso 1. Definir el objetivo del crawler (obligatorio)

Antes de analizar cualquier página, debes responder exactamente qué información necesita el sistema.

No preguntes "¿qué puedo extraer?"

Pregunta:

> "¿Qué necesita mi modelo matemático para funcionar?"

Actualmente tu modelo necesita, como mínimo:

### Vacante

* id
* título
* empresa
* salario
* ubicación
* modalidad
* años de experiencia
* nivel educativo
* sector
* url

### Skills

* nombre
* nombre normalizado
* categoría

### Relaciones

Job ←→ Skill

con

* required
* optional

---

## Preguntas

### 1.

¿El salario es obligatorio?

Si no existe:

¿se descarta?

¿se estima?

¿queda NULL?

---

### 2.

¿Qué hacer con:

"Salario competitivo"

"Según aptitudes"

"No especificado"

---

### 3.

¿Qué hacer cuando una vacante tiene

Python

*

Python 3

*

Py3

---

### 4.

¿Qué hacer cuando una skill no existe todavía?

Ejemplo

LangGraph

---

Estas preguntas deben quedar respondidas en el documento de arquitectura.

---

# Paso 2. Elegir la primera plataforma

No recomiendo empezar soportando varias.

Solo una.

Pregunta:

¿cuál será?

Por ejemplo

* OCC
* LinkedIn
* Indeed
* Glassdoor
* Computrabajo

---

# Paso 3. Analizar la estructura HTML

Aquí sí empieza el análisis.

Pero **no con Playwright**.

Primero como analista.

Debes responder:

## ¿Cómo está estructurada una vacante?

Ejemplo

```
article
   h2
   empresa
   salario
   ubicación
   descripción
```

---

Después

¿Cómo cambia entre páginas?

---

Después

¿Qué partes son dinámicas?

---

Después

¿Qué carga JavaScript?

---

Después

¿Existe API?

---

Después

¿Existe GraphQL?

---

Después

¿Usa React?

Vue?

Angular?

---

Después

¿Tiene Shadow DOM?

---

Después

¿Tiene Infinite Scroll?

---

Después

¿Tiene paginación?

---

Después

¿Tiene protección?

Cloudflare

Captcha

Rate limit

---

No escribas código.

Haz ingeniería inversa.

---

# Paso 4. Diseñar el Snapshot

Yo dedicaría bastante tiempo aquí.

Decidir:

```
snapshot/
```

contendrá

```
html

png

json metadata
```

Ejemplo

```
occ/

   job_001.html

   job_001.png

   metadata.json
```

---

Preguntas

¿Cuánto tiempo conservar snapshots?

¿Versionarlos?

¿Comprimirlos?

¿Ignorar Git?

---

# Paso 5. Diseñar el Parser

Aquí todavía no usas Playwright.

Solo preguntas

Si recibo

```
job_001.html
```

¿cómo obtengo

```
ExtractedJob
```

---

Diseña interfaces.

No implementación.

---

# Paso 6. Diseñar el Normalizador

Este probablemente será uno de los módulos más importantes de todo el proyecto.

Preguntas

¿Qué significa que dos skills sean iguales?

```
JS

Javascript

Java Script

ECMAScript
```

---

¿Python 3 y Python?

---

¿Node y NodeJS?

---

¿Postgres y PostgreSQL?

---

¿SQL Server y MSSQL?

---

Aquí definirás:

Alias

Diccionarios

Reglas

Embeddings

Similitud

Prioridad

---

# Paso 7. Diseñar el Quality Validator

Define reglas.

Ejemplo

Descartar si

```
sin descripción
```

---

Descartar si

```
0 skills
```

---

Descartar si

```
salario negativo
```

---

Marcar advertencia si

```
más de 200 skills
```

---

# Paso 8. Diseñar Persistencia

Aquí sí conectarías PostgreSQL.

No antes.

Preguntas

¿Guardar HTML?

¿Guardar descripción completa?

¿Guardar embeddings?

¿Guardar fecha de extracción?

¿Guardar hashes?

¿Guardar cambios históricos?

---

# Paso 9. Diseñar el Pipeline

Antes de implementarlo, dibújalo.

```
Playwright

↓

Snapshot

↓

Parser

↓

Normalizer

↓

Validator

↓

Repositories

↓

PostgreSQL
```

Después agrega:

```
PostgreSQL

↓

Repository

↓

Domain Models

↓

Graph Builder

↓

Optimizer
```

---

# Paso 10. Revisión Arquitectónica

Antes de escribir código verifica:

* ¿Cada componente tiene una única responsabilidad?
* ¿Existe algún acoplamiento entre `src/domain` y la infraestructura?
* ¿Todos los contratos (`ExtractedJob`, `CanonicalJob`, `JobVacancy`) están definidos?
* ¿Las decisiones importantes quedaron registradas en ADRs?
* ¿Los límites entre `adapters`, `application`, `domain` e `infrastructure` están claros?

Si alguna respuesta es "no", conviene resolverla ahora y no durante la implementación.

---

# Mi recomendación para el siguiente paso

No empezaría todavía con PostgreSQL ni con Playwright.

Haría primero un **Sprint 0 de Ingeniería Inversa** de la plataforma objetivo. Ese sprint consistiría en:

1. Elegir la plataforma (por ejemplo, OCC).
2. Analizar completamente una vacante y una página de resultados.
3. Documentar la estructura HTML, el flujo de navegación, la carga de datos (HTML, API o JavaScript), la paginación, el manejo de sesiones y cualquier protección contra automatización.
4. Diseñar `ExtractedJob`, `CanonicalJob` y el contrato del `SkillNormalizer`.
5. Solo después de tener esos contratos estables, implementar la capa de persistencia y, posteriormente, el crawler.

Ese orden reduce considerablemente la probabilidad de tener que rediseñar el pipeline cuando descubras cómo entrega realmente los datos la plataforma. En un proyecto con una base matemática tan cuidada como el tuyo, mantener estables los contratos antes de escribir infraestructura suele ahorrar mucho trabajo de refactorización.
