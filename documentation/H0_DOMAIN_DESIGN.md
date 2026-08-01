# Hito H0: Diseño Formal del Dominio (`src/domain/`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar la capa de dominio pura del sistema mediante modelos Pydantic v2 inmutables, garantizando acoplamiento cero con infraestructura, bases de datos o motores de ejecución.

---

## 1. Principios de Arquitectura & Reglas de Diseño

1. **Inmutabilidad y Pureza:** Todos los Value Objects y Entidades deben ser inmutables (`frozen=True` en Pydantic v2).
2. **Aislamiento de Dependencias (Zero I/O):**
   * ❌ Prohibido importar: `sqlalchemy`, `fastapi`, `playwright`, `math` (salvo typing/pydantic), `asyncio`.
   * ✅ Permitido únicamente: `pydantic`, `typing`, `uuid`, `datetime`, `enum`.
3. **Validación Estricta:** Las reglas del negocio (e.g., salarios positivos, vectores normados, probabilidades en $[0, 1]$) se deben validar en tiempo de instanciación mediante `field_validator` y `model_validator`.
4. **Contrato Matemático DSM v1.1.0:** Cada atributo debe corresponder directamente a la nomenclatura formal definida en el Documento de Especificación Matemática.

### Domain Model Independence

The models defined under `src/domain/` represent the business domain and the mathematical model described by the DSM.

They are NOT ORM entities and must NEVER be interpreted as a relational database schema.

Future infrastructure layers will introduce persistence models (ORM Models) responsible for mapping between:

- Domain Entities
- ORM Models
- PostgreSQL Records

The Domain Layer must remain completely independent from:

- SQLAlchemy
- SQLModel
- Peewee
- PostgreSQL
- database schemas
- migrations
- persistence logic

This separation guarantees that mathematical correctness is independent from infrastructure decisions.

---

## 2. Estructura de Archivos del Hito H0

```text
src/
└── domain/
    ├── __init__.py
    ├── value_objects.py  # Tipos inmutables y primitivos del dominio
    ├── skills.py         # Entidades de habilidades
    ├── vacancies.py      # Entidades de vacantes laborales
    └── graph.py          # Definición de Aristas, Nodos y Estructura BSTG

```

---

## 3. Guía de Implementación Paso a Paso

### Paso 1: Definir los Value Objects (`src/domain/value_objects.py`)

Los *Value Objects* son objetos conceptuales identificados únicamente por sus atributos, sin identidad persistente propia.

#### Tareas a realizar:

1. **`EmbeddingVector`**:
* Representa la proyección semántica de una habilidad en $\mathbb{R}^d$.
* Atributos: `vector: tuple[float, ...]` (usar `tuple` para asegurar inmutabilidad).
* Validaciones:
* La dimensión $d$ no debe ser vacía ($d \ge 1$).
* Ningún valor debe ser `NaN` o `Inf`.


* Métodos puros: `dimension: int`, `dot_product(other)`, `norm_2`.


2. **`Salary`**:
* Representa la compensación económica $s(t)$ de una vacante.
* Atributos: `amount: float`, `currency: str = "USD"`.
* Validaciones: `amount` debe ser estrictamente positivo ($s(t) > 0$).
* Método de conveniencia: `log_amount: float` ($\ln(s(t))$).


3. **`UncertaintyMetrics`**:
* Encapsula las tres fuentes de incertidumbre desglosadas en el DSM v1.1.0: $\mathcal{U} = \langle \mathcal{U}_{\text{freq}}, \mathcal{U}_{\text{sal}}, \mathcal{U}_{\text{sem}} \rangle$.
* Atributos:
* `u_freq: float` (Incertidumbre epistémica / muestral).
* `u_sal: float` (Incertidumbre aleatoria salarial: $\hat{\sigma}^2$).
* `u_sem: float` (Incertidumbre representacional semántica: $1 - \text{Sim}_{\text{NLP}}$).




4. **`CategoryEnum`**:
* Enumeración (`str, Enum`) de las categorías de habilidades tech (e.g., `PROGRAMMING_LANGUAGE`, `FRAMEWORK`, `DATABASE`, `CLOUD_DEVOPS`, `DATA_AI`, `TOOL`).



---

### Paso 2: Definir las Habilidades (`src/domain/skills.py`)

#### Tareas a realizar:

1. **`Skill` (Entidad):**
* Representa una habilidad individual $h \in H_p$.
* Atributos:
* `id: str` (Identificador único, e.g., slug `python`, `postgresql`).
* `name: str` (Nombre legible).
* `category: CategoryEnum`.
* `embedding: EmbeddingVector` (Embedding NLP).
* `metadata: dict[str, Any] = Field(default_factory=dict)`.





---

### Paso 3: Definir las Vacantes Laborales (`src/domain/vacancies.py`)

#### Tareas a realizar:

1. **`JobVacancy` (Entidad):**
* Representa una vacante laboral $t \in T_p$.
* Atributos:
* `id: str` (UUID o ID de origen).
* `title: str`.
* `company: str`.
* `salary: Salary`.
* `skill_ids: frozenSet[str]` (Conjunto de IDs de habilidades $x(t) \subseteq H_p$. Usar `frozenset` para inmutabilidad).
* `location: str`.
* `experience_level: str`.
* `posted_date: datetime`.


* Validaciones:
* `skill_ids` no puede ser un conjunto vacío ($x(t) \neq \emptyset$).





---

### Paso 4: Definir los Componentes del Grafo (`src/domain/graph.py`)

#### Tareas a realizar:

1. **`SkillEdge` (Value Object / Struct):**
* Representa una transición dirigida ponderada $e = (h_A \to h_B) \in E$.
* Atributos obligatorios (contrato explícito con el DSM v1.1.0):
* `source_id: str` ($h_A$).
* `target_id: str` ($h_B$).
* `p_conditional: float` ($P(h_B \mid h_A)$).
* `p_smoothed: float` ($P_{\text{smoothed}}(h_B \mid h_A)$).
* `sim_nlp: float` ($\text{Sim}_{\text{NLP}}(h_A, h_B)$).
* `s_hybrid: float` ($S_{\text{híbrida}}(h_A, h_B)$).
* `delta_m_hat: float` ($\Delta \hat{m}(h_A, h_B)$).
* `s_roi: float` ($S_{\text{ROI}}(h_A, h_B)$).
* `score_z: float` ($Z(h_A \to h_B)$).
* `transition_cost: float` ($w_{\text{costo}} = -\ln(Z)$).
* `confidence: float` ($C(h_A \to h_B) \in (0, 1]$).
* `uncertainty: UncertaintyMetrics`.
* `sample_size: int` ($|f(h_A)|$).
* `cold_start: bool` (Booleano indicando si $|f(h_A)| < k_0$).


* Validaciones:
* `source_id != target_id` (Sin auto-lazos).
* `score_z` debe estar acotado estrictamente en el intervalo $(0, 1)$.
* `transition_cost` debe ser estrictamente positivo ($w_{\text{costo}} > 0$).




2. **`SkillGraph` (Agregado de Dominio):**
* Representa la estructura global del $\mathcal{G}_{\text{BSTG}} = (V, E)$.
* Atributos:
* `nodes: dict[str, Skill]` (Mapeo de `skill_id` $\to$ `Skill`).
* `edges: dict[tuple[str, str], SkillEdge]` (Mapeo de `(source_id, target_id)` $\to$ `SkillEdge`).
* `total_vacancies_analyzed: int` ($N = |T_p|$).
* `global_median_salary: float` ($\tilde{s}_{T_p}$).


* Métodos puros de consulta (no mutan el estado):
* `get_node(skill_id: str) -> Skill`.
* `get_out_edges(source_id: str) -> list[SkillEdge]`.
* `get_in_edges(target_id: str) -> list[SkillEdge]`.
* `get_edge(source_id: str, target_id: str) -> SkillEdge | None`.





---

## 4. Matriz de Verificación y Criterios de Aceptación (Checklist)

| Paso | Archivo | Requisito de Aceptación |
| --- | --- | --- |
| **Paso 1** | `value_objects.py` | `EmbeddingVector` valida dimensiones; `Salary` rechaza montos $\le 0$; todos congelados (`frozen=True`). |
| **Paso 2** | `skills.py` | `Skill` se instancian correctamente con categorías y metadatos inmutables. |
| **Paso 3** | `vacancies.py` | `JobVacancy` valida que `skill_ids` no sea vacío y mantenga inmutabilidad vía `frozenset`. |
| **Paso 4** | `graph.py` | `SkillEdge` contiene todos los atributos del DSM v1.1.0; valida `source != target` y $Z \in (0,1)$. |
| **Global** | `src/domain/` | Cero advertencias de MyPy/Pydantic en chequeo de tipos estáticos (`mypy --strict`). |

---

## 5. Próximo Paso Operativo

Escribir el código correspondiente a los 4 módulos de `src/domain/` respetando esta especificación.
