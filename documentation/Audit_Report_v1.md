# Reporte de Auditoría de Arquitectura y Trazabilidad Matemática (v1.0.0)

**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Auditor:** Auditor Principal de Arquitectura de Software & Revisor de Dominio Matemático  
**Fecha:** 30 de Julio de 2026  
**Alcance de la Auditoría:** `DSM.md`, `Hito H0.md` a `Hito H5.md` (`documentation/`), y `README.md`.

---

## 1. Resumen de Cobertura y Trazabilidad

El análisis del flujo de información entre la fundamentación matemática (`DSM.md`), los hitos de implementación (`H0_DOMAIN_DESIGN.md` a `H5_STATISTICAL_VALIDATION.md`) y el documento raíz (`README.md`) confirma una **sólida coherencia conceptual y arquitectónica global**. 

* **Principios de Arquitectura (Clean Architecture / DDD):** Se respeta con estricta rigurosidad la separación de capas:
  * `src/domain/`: Inmutable, libre de I/O, sin dependencias externas (solo Pydantic v2 y typing).
  * `src/application/`: Motor matemático de funciones puras, orquestador de grafos y optimizador determinista sin estado global.
  * `src/mock/`: Generador determinista desacoplado alimentado con distribuciones Zipfianas y Log-Normales.
  * `tests/`: Batería de simulación estadística y pruebas unitarias aisladas.
* **Trazabilidad Matemática:** Las ecuaciones fundamentales del DSM v1.1.0 (mediana robusta $\mu_0$, estimador salarial $\hat{m}$, probabilidad suavizada $P_{\text{smoothed}}$, transición híbrida $S_{\text{híbrida}}$, ROI sigmoidal $S_{\text{ROI}}$, score multivariable $Z$, costo aditivo $w_{\text{costo}} = -\ln(Z)$ y factor de confianza $C$) están formalmente trasladadas a la especificación técnica de los hitos.

Sin embargo, se han identificado **7 inconsistencias técnicas puntuales y brechas en contratos de software** entre hitos que deben corregirse para garantizar una implementación e integración 100% libre de errores en tiempo de ejecución.

---

## 2. Matriz de Congruencia Hito por Hito ($H_i \to H_{i+1}$)

| Transición | Entregable Origen ($H_i$) | Consumo en Destino ($H_{i+1}$) | Estado de Congruencia Causal |
| --- | --- | --- | --- |
| **$DSM \to H_0$** | Fórmulas, entidades y espacio $H_p, T_p$ | Entidades Pydantic (`Skill`, `JobVacancy`, `SkillEdge`, `SkillGraph`) y Value Objects | **CONGRUENTE**: Mapeo exacto de atributos y restricciones inmutables (`frozen=True`). |
| **$H_0 \to H_1$** | Entidades de dominio pure | Generador sintético `generator.py` que instancia modelos $H_0$ | **CONGRUENTE CON OBSERVACIÓN**: Requiere estandarizar deserialización de embeddings. |
| **$H_1 \to H_2$** | Dataset `mock_data.json` | Módulos matemáticos puros en `src/application/` | **CONGRUENTE**: Las funciones puras operan sobre primitivos y tipos de dominio sin librerías externas pesadas (`numpy`, `pandas`). |
| **$H_2 \to H_3$** | Funciones puras de cálculo matemático | Orquestador `graph_engine.py` para construcción de `SkillGraph` | **INCONGRUENTE**: Omisión del hiperparámetro $\mu_\sigma$ en firma del orquestador y ausencia de especificación de `calculate_p_conditional`. |
| **$H_3 \to H_4$** | Estructura inmutable `SkillGraph` | Motor de optimización Dijkstra (`optimizer.py`) | **INCONGRUENTE**: Descalce de firmas y tipos de retorno entre `optimizer.py` y `README.md` para `get_next_best_steps`. |
| **$H_4 \to H_5$** | Algoritmos de ruta y consulta | Suite de validación cuantitativa `simulation.py` y `tests/` | **INCONGRUENTE**: Reducción del alcance del Análisis de Sensibilidad frente al protocolo especificado en DSM §8.1. |

---

## 3. Inconsistencias y Ajustes Requeridos

### Inconsistencia 1: Omisión del Hiperparámetro $\mu_\sigma$ en la Firma de `build_skill_graph`
* **Hito(s) Afectado(s):** `H3_GRAPH_ENGINE.md` (§5) vs `DSM.md` (§5.1, §9) y `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 4).
* **Incongruencia / Vacío Detectado:** `DSM.md` §9 especifica $\mu_\sigma = 0.5$ como el hiperparámetro de atenuación por volatilidad salarial para la métrica de confianza $C(h_A \to h_B)$. En `H2`, `calculate_edge_confidence` requiere `mu_sigma: float = 0.5`. No obstante, la firma principal `build_skill_graph` expuesta en `H3` omite `mu_sigma` en sus argumentos por defecto.
* **Justificación y Corrección Sugerida:** Agregar `mu_sigma: float = 0.5` a la firma de `build_skill_graph` en `H3_GRAPH_ENGINE.md` (§5) y pasarlo explícitamente durante la invocación de `calculate_edge_confidence`.

### Inconsistencia 2: Discrepancia en la Firma e Invocación de `get_next_best_steps`
* **Hito(s) Afectado(s):** `H4_PATH_OPTIMIZER.md` (§6), `H5_STATISTICAL_VALIDATION.md` (§4 item 4, §5) vs `README.md` (§3).
* **Incongruencia / Vacío Detectado:** En `H4` y `H5` la función de recomendación inmediata se ejemplifica como `get_next_best_steps("python", top_k=5)` (omitiendo la instancia del grafo). En `README.md`, se invoca correctamente como `get_next_best_steps(graph, source_skill_id="python", top_k=3)`.
* **Justificación y Corrección Sugerida:** Corregir las referencias de llamada en `H4` y `H5` a `get_next_best_steps(graph: SkillGraph, source_skill_id: str, top_k: int = 5) -> list[NextBestStepResult]`, garantizando consistencia de contrato.

### Inconsistencia 3: Ausencia de la Función Pura `calculate_p_conditional` en la Especificación de $H_2$
* **Hito(s) Afectado(s):** `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 2) vs `H0_DOMAIN_DESIGN.md` (§3 Paso 4) y `H3_GRAPH_ENGINE.md` (§4 Paso 2).
* **Incongruencia / Vacío Detectado:** El Value Object `SkillEdge` ($H_0$) requiere el atributo `p_conditional: float` ($P(h_B \mid h_A)$ empírico sin suavizar). $H_3$ indica invocar las funciones puras de $H_2$ para poblar `SkillEdge`, pero $H_2$ omitió la especificación formal y firma de `calculate_p_conditional`.
* **Justificación y Corrección Sugerida:** Incluir formalmente en `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 2) la función:
  ```python
  def calculate_p_conditional(n_cooccurrences: int, n_source: int) -> float:
      """Calcula P(h_B | h_A) = |f(h_A) \cap f(h_B)| / |f(h_A)|. Retorna 0.0 si n_source == 0."""
  ```

### Inconsistencia 4: Modelo de Datos No Definido para el Retorno de `get_next_best_steps`
* **Hito(s) Afectado(s):** `H4_PATH_OPTIMIZER.md` (§4) vs `README.md` (§3).
* **Incongruencia / Vacío Detectado:** `H4` define los esquemas Pydantic `PathStep` y `LearningPathResult`, pero no define un Value Object explícito para el resultado de `get_next_best_steps`. En `README.md`, se utilizan atributos como `rec.target_name`, `rec.score_z` y `rec.expected_delta`.
* **Justificación y Corrección Sugerida:** Definir explícitamente en `H4_PATH_OPTIMIZER.md` (§4) la clase Pydantic:
  ```python
  class NextBestStepResult(BaseModel):
      target_id: str
      target_name: str
      score_z: float
      expected_delta: float
      confidence: float
      s_roi: float
      is_cold_start: bool
  ```

### Inconsistencia 5: Falta de Especificación de la Función `load_mock_data` en $H_1$
* **Hito(s) Afectado(s):** `H1_SYNTHETIC_DATASET.md` (§2, §4) vs `README.md` (§3).
* **Incongruencia / Vacío Detectado:** `README.md` realiza la ingesta desde disco importando `from src.mock.generator import load_mock_data`. Sin embargo, $H_1$ especifica la generación y escritura de `mock_data.json`, pero no define la función deserializadora de carga `load_mock_data(filepath: str) -> tuple[list[JobVacancy], list[Skill]]`.
* **Justificación y Corrección Sugerida:** Documentar en `H1_SYNTHETIC_DATASET.md` (§4 Paso 4) la firma y comportamiento de `load_mock_data` como la interfaz oficial de lectura del dataset sintético.

### Inconsistencia 6: Tratamiento de Caso Límite de Varianza Prior con Muestra Nula ($|E| = 0$)
* **Hito(s) Afectado(s):** `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 1 punto 2).
* **Incongruencia / Vacío Detectado:** La regla de `calculate_sigma_hat_squared` indica: *"Si `len(salaries) <= 1`, $v(E) = 0.0$"*. Para $|E| = 0$, al aplicar la fórmula $\frac{(|E|-1)v(E) + k_v \sigma^2_{T_p}}{|E| + k_v - 1}$ resultaría en $\frac{k_v}{k_v - 1} \sigma^2_{T_p} = 1.25 \sigma^2_{T_p}$ (con $k_v=5$), inflando artificialmente un 25% la varianza prior global en lugar de colapsar a $\sigma^2_{T_p}$.
* **Justificación y Corrección Sugerida:** Explicitar en `H2_MATHEMATICAL_ENGINE.md` la condición de borde: si `len(salaries) == 0`, retornar directamente `global_log_variance` ($\sigma^2_{T_p}$).

### Inconsistencia 7: Reducción del Alcance del Análisis de Sensibilidad en $H_5$
* **Hito(s) Afectado(s):** `H5_STATISTICAL_VALIDATION.md` (§3 Experimento 1) vs `DSM.md` (§8.1).
* **Incongruencia / Vacío Detectado:** `DSM.md` §8.1 establece variar de forma sistemática los rangos de $\alpha \in [0.5, 2.0]$, $\beta \in [0.5, 2.0]$, $\gamma \in [1.0, 5.0]$, $k_0 \in [5, 50]$ y $\tau_{\text{threshold}} \in [0.01, 0.20]$. No obstante, $H_5$ Experimento 1 únicamente detalla el barrido sobre el parámetro $\gamma$.
* **Justificación y Corrección Sugerida:** Actualizar la guía de implementación del Experimento 1 en `H5_STATISTICAL_VALIDATION.md` para incluir la iteración matricial sobre todos los hiperparámetros declarados en DSM §8.1.
