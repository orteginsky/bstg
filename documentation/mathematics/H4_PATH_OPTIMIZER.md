# Hito H4: Optimizador de Rutas de Aprendizaje (`src/application/optimizer.py`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar el motor de optimización de trayectorias de aprendizaje sobre la estructura inmutable `SkillGraph`, calculando secuencias óptimas $C^* = (v_1, v_2, \dots, v_L)$ que maximizan el ROI compuesto y la factibilidad técnica desde una habilidad inicial hacia un destino o perfil objetivo.

---

## 1. Principios de Arquitectura & Reglas de Implementación

1. **Equivalencia Matemático-Algorítmica:**
   * Garantizar la implementación estricta de la transformación $w_{\text{costo}}(u \to v) = -\ln(Z(u \to v))$.
   * Utilizar algoritmos de camino mínimo (Dijkstra / A* / Yen's K-Shortest Paths) adaptados a las propiedades de $\mathcal{G}_{\text{BSTG}}$.
2. **Cero Dependencias Internas de Red/Estructuras Pesadas:**
   * La búsqueda se ejecuta de forma pura sobre las estructuras nativas de `SkillGraph` (`get_out_edges`).
   * Para la cola de prioridades se utiliza la biblioteca estándar de Python (`heapq`).
3. **Manejo de Inalcanzabilidad y Ciclos:**
   * Como $w_{\text{costo}} > 0 \quad \forall e \in E$, no existen ciclos de costo negativo.
   * Manejo explícito de nodos aislados o desintegración de componentes mediante excepciones controladas o resultados de ruta vacía con metadata explicativa.

---

## 2. Estructura de Archivos del Hito H4

```text
src/
└── application/
    ├── __init__.py
    └── optimizer.py      # Algoritmo de Dijkstra / K-Rutas / Proyección Multiobjetivo

```

---

## 3. Formulación de los Modelos de Consulta de Optimización

El motor debe resolver tres tipos fundamentales de consultas de usuario:

### Consulta A: Búsqueda Punto a Punto (Single Source - Single Target)

* **Entrada:** `source_skill_id` ($h_{\text{inicio}}$), `target_skill_id` ($h_{\text{meta}}$).
* **Objetivo:** Hallar la secuencia $C^*$ de longitud libre $L$ que minimiza la suma de costos $-\ln(Z)$.

### Consulta B: Siguiente Paso Óptimo (Next Best Step / Local Horizon)

* **Entrada:** `graph: SkillGraph`, `source_skill_id: str` ($h_{\text{inicio}}$), `top_k: int = 5`.
* **Salida:** `list[NextBestStepResult]`.
* **Objetivo:** Responder a la pregunta central de la Fase 0: *"Si ya conozco Python, ¿cuáles son las $K$ habilidades inmediatas que maximizan mi incremento salarial y factibilidad?"*.

### Consulta C: Ruta hacia Perfil Multihabilidad (Single Source - Set Target)

* **Entrada:** `graph: SkillGraph`, `source_skill_id: str` ($h_{\text{inicio}}$), `target_skill_set: set[str]` (e.g., perfil MLOps = `{"Docker", "AWS", "MLOps"}`).
* **Salida:** `LearningPathResult`.
* **Objetivo:** Hallar el orden topológico de aprendizaje óptimo (secuencia que cubre todas las habilidades objetivo minimizando la fricción acumulada).

---

## 4. Estructura de Salida: Value Objects de Trayectoria y Recomendación

Las respuestas del optimizador están completamente encapsuladas en estructuras Pydantic inmutables e interpretables:

```python
from pydantic import BaseModel
from src.domain.graph import SkillEdge

class PathStep(BaseModel):
    step_number: int
    skill_id: str
    skill_name: str
    edge_taken: SkillEdge | None  # None para el paso inicial (step_number = 0)

class LearningPathResult(BaseModel):
    source_skill_id: str
    target_skill_id: str
    steps: list[PathStep]
    total_accumulated_score_z: float  # Producto: prod(Z_i)
    total_accumulated_cost: float     # Suma: sum(-ln(Z_i))
    total_expected_salary_delta: float# Suma de incrementos salariales esperados
    average_confidence: float         # Promedio de la confianza C de las aristas
    contains_cold_start_nodes: bool   # Flag indicando si alguna transición usó datos escasos

class NextBestStepResult(BaseModel):
    """Value Object específico para recomendaciones de horizonte local (un solo paso)."""
    target_id: str
    target_name: str
    score_z: float
    expected_salary_delta: float
    confidence: float
    s_roi: float
    is_cold_start: bool
```

---

## 5. Guía de Implementación Paso a Paso (`optimizer.py`)

### Paso 1: Algoritmo Core Dijkstra sobre `SkillGraph`

1. Inicializar la tabla de distancias: $\text{dist}[h] = \infty$ para todo $h \in V$, $\text{dist}[h_{\text{inicio}}] = 0.0$.
2. Inicializar el mapa de precedencias: $\text{parent}[h] = \text{None}$.
3. Inicializar la min-heap (cola de prioridad): `pq = [(0.0, source_skill_id)]`.
4. Mientras `pq` no esté vacía:
* Extraer `(current_cost, u)`. Si `u == target_skill_id`, romper bucle (Early Exit).
* Si `current_cost > dist[u]`, continuar.
* Obtener aristas salientes usando `graph.get_out_edges(u)`.
* Para cada arista $e = (u \to v)$:
* Calcular `new_cost = current_cost + e.transition_cost`.
* Si `new_cost < dist[v]`:
* Update $\text{dist}[v] = \text{new_cost}$.
* Update $\text{parent}[v] = (u, e)$.
* Push `(new_cost, v)` a `pq`.

### Paso 2: Reconstrucción de la Ruta y Acumuladores

1. Retroceder desde `target_skill_id` hasta `source_skill_id` usando el mapa `parent`.
2. Invertir la secuencia para obtener el orden cronológico.
3. Calcular métricas globales de la ruta:
* $\text{total\_z} = \prod e_i.\text{score\_z}$
* $\text{avg\_confidence} = \frac{1}{L-1} \sum e_i.\text{confidence}$
* $\text{has\_cold\_start} = \bigvee e_i.\text{cold\_start}$

### Paso 3: Función "Next Best Step" ($K$ Mejores Alternativas Inmediatas)

```python
def get_next_best_steps(
    graph: SkillGraph,
    source_skill_id: str,
    top_k: int = 5
) -> list[NextBestStepResult]:
    """
    Retorna las K aristas salientes inmediatas con mayor Score Z desde la habilidad origen.
    """
    ...
```

1. Dado `source_skill_id`, consultar directamente `graph.get_out_edges(source_skill_id)`.
2. Ordenar las aristas salientes de forma descendente por `score_z` (o ascendentemente por `transition_cost`).
3. Retornar las top $K$ habilidades sucesoras mapeadas a instancias de `NextBestStepResult` conteniendo sus métricas proyectadas ($\Delta \hat{m}$, $C$, $S_{\text{ROI}}$, `is_cold_start`).

---

## 6. Matriz de Verificación y Criterios de Aceptación (Checklist)

| Criterio | Validación |
| --- | --- |
| **Demostración Práctica** | Verificar que la suma $\sum -\ln(Z_i)$ de la ruta devuelta es exactamente igual a $-\ln(\prod Z_i)$. |
| **Respuesta al Criterio de Éxito F0** | La función `get_next_best_steps(graph, "python", top_k=5)` retorna un ranking coherente e interpretable de objetos `NextBestStepResult` con los datos de `mock_data.json`. |
| **Soporte Sin Ruta** | Si no existe un camino conexo entre $h_A$ y $h_B$, el sistema debe retornar un objeto de resultado indicando inalcanzabilidad sin arrojar un error no controlado. |
| **Inmutabilidad Conservada** | El cálculo de la ruta no modifica en absoluto el estado del objeto `SkillGraph`. |

---

## 7. Próximo Paso Operativo

Una vez codificado y probado el optimizador, procederemos a estructurar el **Hito H5: Protocolo de Validación Estadística & Tests Integrados (`src/application/simulation.py` & `tests/`)**.
