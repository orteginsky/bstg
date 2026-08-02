# Hito H3: Constructor del Grafo (`src/application/graph_engine.py`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar la orquestación e ingesta de datos sintéticos/reales para construir la estructura inmutable `SkillGraph` ($\mathcal{G}_{\text{BSTG}} = (V, E, W_Z, C)$), procesando coocurrencias, métricas salariales, probabilidades dirigidas y poda por umbral.

## 1. Principios de Arquitectura & Reglas de Implementación

1. **Aislamiento de Abstracción de Grafos:**
   * En esta fase, la construcción y manipulación del grafo utiliza estructuras puras de Python (`dict`, `tuple`, dataclasses/Pydantic) representadas en `SkillGraph`.
   * ❌ Prohibido depender de `networkx` o bibliotecas externas para la estructura de datos interna del dominio.
2. **Computación In-Memory Eficiente:**
   * Ingesta única de las vacantes $T_p$ y skills $H_p$.
   * Precálculo de matrices de soporte/coocurrencia $f(h_A)$ y $f(\{h_A, h_B\})$ para evitar recorridos redundantes $O(M^2 \cdot N)$.
3. **Poda Rigurosa por Umbral ($\tau_{\text{threshold}}$):**
   * Filtrado inmediato de aristas con $Z(h_A \to h_B) < \tau_{\text{threshold}}$ para garantizar dispersión y optimizar búsquedas subsecuentes.
4. **Orquestación Pura del Motor Matemático:**
   * `graph_engine.py` se limita a orquestar las llamadas a las funciones puras del motor matemático (`src/application/`) sin implementar lógica estadística ni de recomendación personalizada.

---

## 2. Estructura de Archivos del Hito H3

```text
src/
└── application/
    ├── __init__.py
    └── graph_engine.py   # Ingesta -> Matriz Coocurrencia -> Cálculo de Aristas -> SkillGraph

```

---

## 3. Algoritmo de Construcción del Grafo (`graph_engine.py`)

### Flujo Pipeline de Procesamiento ($T_p, H_p \implies \mathcal{G}_{\text{BSTG}}$)

```text
+-----------------------+
| Vacantes (100) &      |
| Skills (30)           |
+-----------------------+
            |
            v
+-----------------------+
| 1. Indexación y       |  --> Precalcula f(h_i) y salarios s(t)
|    Mediana Global     |      Calcula s_tilde y sigma^2_global
+-----------------------+
            |
            v
+-----------------------+
| 2. Matriz de          |  --> Calcula intersecciones f({h_A, h_B})
|    Coocurrencias      |      para todo par h_A != h_B
+-----------------------+
            |
            v
+-----------------------+
| 3. Evaluación de      |  --> Invoca motor matemático H2:
|    Métricas H2        |      m_hat, P_conditional, P_smoothed, Sim_NLP, 
+-----------------------+      S_hibrida, Delta_m_hat, S_ROI, Score Z, C
            |
            v
+-----------------------+
| 4. Filtrado y Poda    |  --> Descarta aristas con Z < tau_threshold
|    (tau_threshold)    |      Marca cold_start=True si |f(h_A)| < k_0
+-----------------------+
            |
            v
+-----------------------+
| 5. Construcción       |  --> Retorna instancia inmutable de
|    SkillGraph         |      src.domain.graph.SkillGraph
+-----------------------+

```

---

## 4. Guía de Implementación Paso a Paso

### Paso 1: Indexación y Cálculo de Conjuntos Soporte $f(h)$

1. Recorrer la lista de vacantes $T_p$ y construir el mapa de soporte:

$$\text{support\_map}[h_i] = \{ t_{\text{id}} \mid h_i \in x(t) \}$$


2. Extraer la lista global de salarios y calcular la mediana global $\tilde{s}_{T_p}$ y la varianza logarítmica global $\sigma^2_{T_p}$.

### Paso 2: Evaluación Matricial Par a Par ($h_A \neq h_B$)

Para cada par de habilidades $h_A, h_B \in H_p$ con $h_A \neq h_B$:

1. Obtener los soportes $f(h_A)$ y $f(h_B)$, y calcular la intersección $f(\{h_A, h_B\}) = f(h_A) \cap f(h_B)$.
2. Extraer las listas de salarios correspondientes a $f(h_A)$ y $f(\{h_A, h_B\})$.
3. Invocar las funciones puras de `src/application/`:
* `calculate_m_hat` para $f(h_A)$ y $f(\{h_A, h_B\})$.
* `calculate_sigma_hat_squared` para la intersección.
* `calculate_p_conditional` con $\vert{}f(h_A) \cap f(h_B)\vert{}$ y $\vert{}f(h_A)\vert{}$.
* `calculate_p_smoothed` con $\vert{}f(h_A) \cap f(h_B)\vert{}$, $\vert{}f(h_A)\vert{}$ y $N$.
* `calculate_cosine_similarity` sobre los vectores de embedding $e_A, e_B$.
* `calculate_s_hybrid` con $w(\vert{}f(h_A)\vert{})$.
* `calculate_delta_m_hat` y `calculate_s_roi`.
* `calculate_score_z` y `calculate_transition_cost`.
* `calculate_edge_confidence` (pasando `mu_sigma`) y `build_uncertainty_metrics`.



### Paso 3: Filtrado y Ensamblado de `SkillEdge` y `SkillGraph`

1. Verificar si $Z(h_A \to h_B) \ge \tau_{\text{threshold}}$.
2. Evaluar bandera de inicio en frío: `cold_start = True` si $\vert{}f(h_A)\vert{} < k_0$.
3. Instanciar el Value Object `SkillEdge` con los atributos calculados.
4. Construir y retornar el objeto final `SkillGraph(nodes=skills_dict, edges=edges_dict, ...)`.

---

## 5. Firma de la Función Principal

```python
def build_skill_graph(
    vacancies: list[JobVacancy],
    skills: list[Skill],
    k: float = 10.0,
    k_v: float = 5.0,
    k_0: float = 20.0,
    k_c: float = 15.0,
    mu_sigma: float = 0.5,
    epsilon: float = 0.01,
    gamma: float = 3.0,
    alpha: float = 1.0,
    beta: float = 1.5,
    tau_threshold: float = 0.05
) -> SkillGraph:
    """
    Construye de manera determinista el Bayesian Skill Transition Graph (BSTG).
    Orquesta las llamadas al motor matemático H2 sin implementar lógica estadística personalizada.
    """
    ...
```

---

## 6. Matriz de Verificación y Criterios de Aceptación (Checklist)

| Criterio | Validación |
| --- | --- |
| **Invariante Sin Lazos** | Ninguna arista tiene `source_id == target_id`. |
| **Asimetría Comprobada** | Comprobar que en general $Z(h_A \to h_B) \neq Z(h_B \to h_A)$. |
| **Poda de Aristas** | Ninguna arista en `SkillGraph.edges` tiene $Z < \tau_{\text{threshold}}$. |
| **Marcado Cold Start** | Toda arista cuyo nodo origen cumpla $|f(h_A)| < k_0$ tiene `cold_start == True`. |
| **Integridad de Datos** | El grafo construido sobre `mock_data.json` contiene exactamente las 30 skills como nodos y un conjunto coherente de aristas ponderadas. |

---

## 7. Próximo Paso Operativo

Con el grafo `SkillGraph` construido e instanciado en memoria, procederemos al **Hito H4: Optimizador de Rutas (`src/application/optimizer.py`)**.
