Hay una idea que casi nadie está usando todavía y que, en mi opinión, será una práctica habitual en proyectos con IA.

Yo dividiría la documentación así:

```text
docs/
│
├── DSM.md
├── Architecture.md
├── Validation.md
├── Roadmap.md
│
AGENTS.md          ← Manual operativo para IA
README.md          ← Manual para humanos
TASKS.md           ← Estado actual del proyecto
DECISIONS.md       ← Registro de decisiones de arquitectura
```

Y aquí está la parte que más me gusta.

## `DECISIONS.md`

En proyectos largos, los agentes de IA suelen cometer un error recurrente: **reintroducen ideas que ya fueron descartadas** porque no conocen el historial de decisiones.

Un archivo como este evita ese problema. Por ejemplo:

```markdown
# Architectural Decisions

## ADR-001

Decision:
Use directed conditional probability instead of Jaccard.

Reason:
The dependency between skills is asymmetric.

Status:
Accepted

---

## ADR-002

Decision:
Use Bayesian shrinkage instead of arithmetic mean.

Reason:
Salary distributions are highly skewed.

Status:
Accepted

---

## ADR-003

Decision:
Keep the mathematical engine independent of infrastructure.

Reason:
Maintain testability and Clean Architecture.

Status:
Accepted
```

Ese tipo de documento suele ser mucho más valioso para un agente de IA que miles de líneas de código, porque le explica **por qué** el proyecto es como es, no solo **cómo** está implementado. Para un proyecto de investigación como BSTG, considero que `README.md` + `AGENTS.md` + `DSM.md` + `DECISIONS.md` forman una base documental muy sólida tanto para colaboradores humanos como para agentes de desarrollo.
