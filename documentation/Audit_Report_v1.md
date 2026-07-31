# Reporte de Auditoría de Arquitectura, Coherencia Técnica y Trazabilidad Matemática (v1.0.0)

**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Rol:** Principal Software Architect & Lead Data Scientist  
**Fecha:** 31 de Julio de 2026  
**Alcance de la Auditoría:** `DSM.md`, `AGENTS.md`, `README.md`, e Hitos $H_0$ a $H_5$ (`documentation/`).

---

## 1. Executive Summary & Traceability Coverage / Resumen Ejecutivo y Cobertura de Trazabilidad

Se ha realizado una auditoría integral y sistemática de la trazabilidad matemática, la coherencia arquitectónica y el flujo de dependencias entre el **Documento de Especificación Matemática (`DSM.md`)**, las reglas operativas de IA (**`AGENTS.md`**), la documentación general (**`README.md`**) y las especificaciones de diseño por hitos (**`H0_DOMAIN_DESIGN.md`** a **`H5_STATISTICAL_VALIDATION.md`**).

### Diagnóstico de Alto Nivel de la Cadena $DSM \rightarrow AGENTS / README \rightarrow H_0 - H_5$

1. **Alineación con Clean Architecture y DDD:**
   * **`src/domain/` ($H_0$):** Adhiere estrictamente a los principios de inmutabilidad (`ConfigDict(frozen=True)` en Pydantic v2), pureza de tipos (`frozenset[str]` para conjuntos de skills), y aislamiento absoluto de I/O (cero importaciones de frameworks como `sqlalchemy`, `fastapi`, `playwright`, etc.).
   * **`src/application/` ($H_2, H_3, H_4, H_5$):** Implementa el motor matemático mediante funciones puras en `math` nativo, la construcción determinista del grafo $\mathcal{G}_{\text{BSTG}}$ y la optimización de trayectorias mediante el algoritmo de Dijkstra sin acoplamiento con la capa de infraestructura.
   * **`src/mock/` ($H_1$):** Garantiza determinismo y reproducibilidad estocástica ($seed=42$) respetando distribuciones Zipfianas para frecuencia de skills y Log-Normal para salarios.

2. **Trazabilidad Matemática del DSM v1.1.0:**
   * Todas las ecuaciones centrales —mediana robusta $\mu_0 = \ln(\tilde{s}_{T_p})$, estimador salarial suavizado $\hat{m}(E, k)$, varianza posterior $\hat{\sigma}^2_E$, probabilidad suavizada por Laplace $P_{\text{smoothed}}$, similitud semántica normada $\text{Sim}_{\text{NLP}}$, score híbrido $S_{\text{híbrida}}$, ROI sigmoidal $S_{\text{ROI}}$, score multivariable dirigido $Z$, costo aditivo $w_{\text{costo}} = -\ln(Z)$ y métrica de confianza de arista $C(h_A \to h_B)$— están representadas cuantitativa y conceptualmente en las especificaciones.

3. **Hallazgos:**
   * La estructura teórica y conceptual es sólida y científicamente robusta. Sin embargo, en el nivel de **contratos de software, firmas de funciones e hiperparámetros entre hitos**, se han identificado **8 inconsistencias técnicas reales** que deben ser corregidas para asegurar la ejecución sin fallos en tiempo de ejecución.

---

## 2. Milestone-by-Milestone Coherence Matrix / Matriz de Coherencia Hito por Hito ($H_i \to H_{i+1}$)

| Transición | Entregable Origen ($H_i$) | Consumo en Destino ($H_{i+1}$) | Estado de Congruencia Causal | Diagnóstico de Flujo de Dependencias |
| --- | --- | --- | --- | --- |
| **$DSM \to H_0$** | Espacio vectorial, operadores de soporte $x(t), f(h)$, funciones de incertidumbre y grafo $\mathcal{G}_{\text{BSTG}}$. | Entidades Pydantic v2 inmutables (`Skill`, `JobVacancy`, `SkillEdge`, `SkillGraph`) y Value Objects (`Salary`, `EmbeddingVector`, `UncertaintyMetrics`). | **CONGRUENTE CON OBSERVACIÓN** | Mapeo exacto de atributos. Existe un descalce menor entre el enum `ColdStartFlag` y el atributo boolean `cold_start` en `SkillEdge`. |
| **$H_0 \to H_1$** | Entidades de dominio puras e inmutables. | Generador sintético `generator.py` que instancia y valida contra modelos $H_0$. | **INCONGRUENTE** | Falta especificar la función deserializadora de lectura `load_mock_data` requerida para el consumo del dataset en capas superiores. |
| **$H_1 \to H_2$** | Dataset `mock_data.json` con 100 vacantes y 30 skills. | Motor matemático de funciones puras en `src/application/`. | **INCONGRUENTE** | Omisión de la función pura `calculate_p_conditional` requerida por `SkillEdge`, e inconsistencia en la fórmula de varianza prior para muestras nulas ($|E|=0$). |
| **$H_2 \to H_3$** | Funciones puras de cálculo salarial, probabilístico, ROI y confianza. | Orquestador `graph_engine.py` para construcción de `SkillGraph`. | **INCONGRUENTE** | Omisión del hiperparámetro $\mu_\sigma$ en la firma principal de `build_skill_graph`. |
| **$H_3 \to H_4$** | Estructura inmutable `SkillGraph` ($\mathcal{G}_{\text{BSTG}} = (V, E, W_Z, C)$). | Motor de optimización de rutas Dijkstra (`optimizer.py`). | **INCONGRUENTE** | Descalce de firmas en `get_next_best_steps` (ausencia del parámetro `graph`) e insuficiencia de Value Objects para el resultado de recomendación inmediata (`NextBestStepResult`). |
| **$H_4 \to H_5$** | Algoritmos de optimización de rutas y funciones de recomendación. | Suite de simulación cuantitativa `simulation.py` y pruebas en `tests/`. | **INCONGRUENTE** | Reducción del alcance del Análisis de Sensibilidad Topológica en $H_5$ respecto a los rangos declarados en DSM §8.1. |

---

## 3. Inconsistencies & Required Adjustments / Inconsistencias y Ajustes Requeridos

### Inconsistencia 1: Omisión del Hiperparámetro $\mu_\sigma$ en la Firma de `build_skill_graph`
* **Affected Milestone(s):** `H3_GRAPH_ENGINE.md` (§5) vs `DSM.md` (§5.1, §9) y `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 4).
* **Detected Inconsistency / Gap:** El DSM §9 y $H_2$ especifican $\mu_\sigma = 0.5$ como el hiperparámetro de atenuación por volatilidad salarial para la métrica de confianza $C(h_A \to h_B)$. En $H_2$, `calculate_edge_confidence` requiere `mu_sigma: float = 0.5`. Sin embargo, la firma pública de `build_skill_graph` expuesta en `H3_GRAPH_ENGINE.md` (§5) omite `mu_sigma` en sus argumentos con valor por defecto.
* **Technical Justification & Proposed Fix:** Agregar explícitamente `mu_sigma: float = 0.5` a la firma de `build_skill_graph` en `H3_GRAPH_ENGINE.md` (§5) y pasarlo a la función `calculate_edge_confidence` durante la evaluación de aristas:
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
      ...
  ```

---

### Inconsistencia 2: Discrepancia en la Firma e Invocación de `get_next_best_steps`
* **Affected Milestone(s):** `H4_PATH_OPTIMIZER.md` (§5 Paso 3, §6 Checklist) y `H5_STATISTICAL_VALIDATION.md` (§4 Módulo 4, §5 Checklist) vs `README.md` (§3).
* **Detected Inconsistency / Gap:** En $H_4$ y $H_5$, las llamadas de ejemplo a la función de recomendación de horizonte local se escriben como `get_next_best_steps("python", top_k=5)` omitiendo el objeto `graph: SkillGraph`. En `README.md`, se invoca correctamente como `get_next_best_steps(graph, source_skill_id="python", top_k=3)`.
* **Technical Justification & Proposed Fix:** Actualizar todas las firmas y referencias en `H4` y `H5` para requerir explícitamente la instancia del grafo:
  ```python
  def get_next_best_steps(
      graph: SkillGraph,
      source_skill_id: str,
      top_k: int = 5
  ) -> list[NextBestStepResult]:
      ...
  ```

---

### Inconsistencia 3: Ausencia de la Función Pura `calculate_p_conditional` en $H_2$
* **Affected Milestone(s):** `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 2) vs `H0_DOMAIN_DESIGN.md` (§3 Paso 4) y `H3_GRAPH_ENGINE.md` (§4 Paso 2).
* **Detected Inconsistency / Gap:** El Value Object `SkillEdge` ($H_0$) exige el atributo `p_conditional: float` ($P(h_B \mid h_A)$ empírico no suavizado). $H_3$ indica invocar las funciones puras de $H_2$ para poblar este campo, pero $H_2$ omitió la definición y especificación formal de `calculate_p_conditional`.
* **Technical Justification & Proposed Fix:** Incluir en `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 2) la especificación formal:
  ```python
  def calculate_p_conditional(n_cooccurrences: int, n_source: int) -> float:
      """
      Calcula la probabilidad condicional empírica sin suavizado:
      P(h_B | h_A) = |f(h_A) \cap f(h_B)| / |f(h_A)|.
      Retorna 0.0 si n_source == 0.
      """
      if n_source == 0:
          return 0.0
      return n_cooccurrences / n_source
  ```

---

### Inconsistencia 4: Modelo de Datos No Definido para el Retorno de `get_next_best_steps`
* **Affected Milestone(s):** `H4_PATH_OPTIMIZER.md` (§4 Value Objects).
* **Detected Inconsistency / Gap:** $H_4$ define los modelos Pydantic `PathStep` y `LearningPathResult` para rutas de múltiples pasos, pero no especifica la estructura del objeto de retorno para la función `get_next_best_steps`.
* **Technical Justification & Proposed Fix:** Definir formalmente en `H4_PATH_OPTIMIZER.md` (§4) el Value Object Pydantic:
  ```python
  class NextBestStepResult(BaseModel):
      target_id: str
      target_name: str
      score_z: float
      expected_salary_delta: float
      confidence: float
      s_roi: float
      is_cold_start: bool
  ```

---

### Inconsistencia 5: Falta de Especificación de la Función Deserializadora `load_mock_data` en $H_1$
* **Affected Milestone(s):** `H1_SYNTHETIC_DATASET.md` (§2, §4) vs `README.md` (§3).
* **Detected Inconsistency / Gap:** `README.md` ilustra el consumo de datos mediante `from src.mock.generator import load_mock_data`. No obstante, $H_1$ únicamente detalla la generación del archivo `mock_data.json`, pero no especifica la función deserializadora de lectura.
* **Technical Justification & Proposed Fix:** Adicionar en `H1_SYNTHETIC_DATASET.md` (§4 Paso 4) la firma e interfaz de deserialización:
  ```python
  def load_mock_data(filepath: str = "src/mock/mock_data.json") -> tuple[list[JobVacancy], list[Skill]]:
      """
      Lee el archivo JSON sintético y deserializa sus secciones en objetos de dominio
      JobVacancy y Skill validados por Pydantic.
      """
      ...
  ```

---

### Inconsistencia 6: Tratamiento de Caso Límite de Varianza Prior con Muestra Nula ($|E| = 0$)
* **Affected Milestone(s):** `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 1 punto 2).
* **Detected Inconsistency / Gap:** La regla para `calculate_sigma_hat_squared` indica: *"Si `len(salaries) <= 1`, $v(E) = 0.0$"*. Para $|E| = 0$, la fórmula posterior $\hat{\sigma}^2_E = \frac{(|E|-1) \cdot v(E) + k_v \cdot \sigma^2_{T_p}}{|E| + k_v - 1}$ se evalúa como $\frac{k_v}{k_v - 1} \sigma^2_{T_p} = \frac{5}{4} \sigma^2_{T_p} = 1.25 \cdot \sigma^2_{T_p}$ (con $k_v=5.0$), lo cual infla indebidamente un 25% la varianza prior en lugar de colapsar a $\sigma^2_{T_p}$.
* **Technical Justification & Proposed Fix:** Explicitar en `H2_MATHEMATICAL_ENGINE.md` (§3 Módulo 1) la condición de borde:
  ```python
  def calculate_sigma_hat_squared(
      salaries: list[float],
      global_log_variance: float,
      k_v: float = 5.0
  ) -> float:
      n = len(salaries)
      if n == 0:
          return global_log_variance
      v_e = 0.0 if n <= 1 else sample_variance(salaries)
      return ((n - 1) * v_e + k_v * global_log_variance) / (n + k_v - 1)
  ```

---

### Inconsistencia 7: Reducción del Alcance del Análisis de Sensibilidad en $H_5$
* **Affected Milestone(s):** `H5_STATISTICAL_VALIDATION.md` (§3 Experimento 1) vs `DSM.md` (§8.1).
* **Detected Inconsistency / Gap:** El DSM §8.1 establece variar de forma sistemática el conjunto completo de hiperparámetros: $\alpha \in [0.5, 2.0]$, $\beta \in [0.5, 2.0]$, $\gamma \in [1.0, 5.0]$, $k_0 \in [5, 50]$ y $\tau_{\text{threshold}} \in [0.01, 0.20]$. Sin embargo, $H_5$ Experimento 1 reduce el barrido únicamente al parámetro $\gamma$.
* **Technical Justification & Proposed Fix:** Expandir la especificación del Experimento 1 en `H5_STATISTICAL_VALIDATION.md` (§3) para incluir barridos multivariables o grid-search sobre todos los hiperparámetros declarados en DSM §8.1, preservando la completitud experimental.

---

### Inconsistencia 8: Ambigüedad en la Representación del Estado Cold Start en $H_0$
* **Affected Milestone(s):** `H0_DOMAIN_DESIGN.md` (§3 Paso 4).
* **Detected Inconsistency / Gap:** En $H_0$ (§3 Paso 4 punto 1), se especifica el Value Object `ColdStartFlag` como un `Enum` (`ACTIVE` vs `COLD_START`). Sin embargo, en el punto 2, la definición de atributos de `SkillEdge` especifica `cold_start: bool`.
* **Technical Justification & Proposed Fix:** Homogeneizar la representación en `H0_DOMAIN_DESIGN.md`. Si se utiliza un booleano para simplicidad de serialización, declarar `cold_start: bool` y prescindir del Enum redundante, o alternativamente mapear el atributo como `cold_start_flag: ColdStartFlag`. Se recomienda usar `cold_start: bool` para mantener consistencia con los Value Objects de resultado en $H_4$.

---

## 4. Conclusión y Siguientes Pasos

La arquitectura propuesta para el **Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)** demuestra un rigor teórico y de software excepcional. La aplicación de las 8 correcciones detalladas en este reporte garantizará la perfecta ejecuibilidad y trazabilidad matemática durante la fase de implementación del código fuente en `src/`.
