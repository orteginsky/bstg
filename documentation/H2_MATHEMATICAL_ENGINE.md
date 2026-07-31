# Hito H2: Motor Matemático Puro (`src/application/`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar los módulos de cálculo matemático de manera desacoplada y como funciones puras en `src/application/`, traduciendo con exactitud las fórmulas del Documento de Especificación Matemática (DSM v1.1.0).

---

## 1. Principios de Arquitectura & Reglas de Implementación

1. **Funciones Puras e Inmutabilidad:**
   * Las funciones deben ser estricta y deterministamente puras: a iguales entradas, exactamente las mismas salidas.
   * Sin estado global, sin acceso a sistema de archivos, sin dependencias I/O, BD ni red.
2. **Cero Acoplamiento Externo:**
   * ❌ Prohibido importar: `numpy`, `scipy`, `pandas`, `sqlalchemy`, `fastapi`, `networkx`.
   * ✅ Permitido únicamente: Módulo nativo `math`, tipos de `typing`, tipos de `src.domain.value_objects` y `src.domain.skills`.
3. **Manejo Riguroso de Casos Límite (Edge Cases):**
   * Coincidencia de conjuntos nulos, denominadores nulos ($\vert{}E\vert{}=0$, $\vert{}f(h_A)\vert{}=0$), o flotantes fuera de rango.
   * Tolerancia numérica acotada para probabilidades $P \in [0, 1]$ y factores $S_{\text{ROI}} \in (0, 1)$.

---

## 2. Estructura de Módulos del Hito H2

```text
src/
└── application/
    ├── __init__.py
    ├── salary.py         # m_hat (Mediana + Log) y sigma_hat_squared
    ├── probability.py    # P_smoothed (Laplace), Sim_NLP y S_hibrida
    ├── roi.py            # Delta_m_hat y S_ROI (Sigmoide)
    ├── metrics.py        # Score Z(A->B) y Confianza C(A->B)
    └── uncertainty.py    # Cálculo de la tupla de incertidumbre U

```

---

## 3. Especificación Matemática Detallada por Módulo

### Módulo 1: Estimación Salarial y Varianza (`src/application/salary.py`)

#### 1. `calculate_m_hat(salaries: list[float], global_median_salary: float, k: float = 10.0) -> float`

* **Propósito:** Calcula el salario logarítmico suavizado y robustecido $\hat{m}(E, k)$.
* **Fórmula DSM §2.2:**

$$\hat{m}(E, k) = \frac{\sum_{t \in E} \ln(s(t)) + k \cdot \ln(\tilde{s}_{T_p})}{|E| + k}$$


* **Casos Límite:** Si `len(salaries) == 0`, retorna $\ln(\tilde{s}_{T_p})$.

#### 2. `calculate_sigma_hat_squared(salaries: list[float], global_log_variance: float, k_v: float = 5.0) -> float`

* **Propósito:** Calcula la varianza combinada posterior $\hat{\sigma}^2_E$.
* **Fórmula DSM §2.3:**

$$\hat{\sigma}^2_E = \frac{(|E| - 1) \cdot v(E) + k_v \cdot \sigma^2_{T_p}}{|E| + k_v - 1}$$



Donde $v(E)$ es la varianza muestral logarítmica sin sesgar.
* **Casos Límite:**
  * Si `len(salaries) == 0` ($|E| = 0$, ausencia total de evidencia observada), retorna directamente `global_log_variance` ($\sigma^2_{T_p}$).
  * Si `len(salaries) == 1`, $v(E) = 0.0$ y la fórmula evalúa a $\sigma^2_{T_p}$.

---

### Módulo 2: Probabilidades y Semántica NLP (`src/application/probability.py`)

#### 1. `calculate_p_conditional(n_cooccurrences: int, n_source: int) -> float`

* **Propósito:** Calcula la probabilidad condicional empírica dirigida sin suavizado $P(h_B \mid h_A)$.
* **Fórmula DSM §3:**

$$P(h_B \mid h_A) = \frac{|f(h_A) \cap f(h_B)|}{|f(h_A)|}$$

* **Casos Límite:** Si `n_source == 0` ($|f(h_A)| = 0$), retorna `0.0`. No aplica suavizado laplaciano ni regularización; representa la frecuencia relativa empírica observada en la muestra.

#### 2. `calculate_p_smoothed(n_cooccurrences: int, n_source: int, total_vacancies: int, epsilon: float = 0.01) -> float`

* **Propósito:** Calcula la probabilidad condicional dirigida con suavizado laplaciano $P_{\text{smoothed}}(h_B \mid h_A)$.
* **Fórmula DSM §3.1-3.2:**

$$P_{\text{smoothed}}(h_B \mid h_A) = \frac{|f(h_A) \cap f(h_B)| + \epsilon}{|f(h_A)| + \epsilon \cdot N}$$



#### 3. `calculate_cosine_similarity(vec_a: tuple[float, ...], vec_b: tuple[float, ...]) -> float`

* **Propósito:** Calcula la similitud coseno normada $\text{Sim}_{\text{NLP}}(h_A, h_B) \in [0, 1]$.
* **Fórmula DSM §3.3:**

$$\text{Sim}_{\text{NLP}}(h_A, h_B) = \frac{1}{2} \left( \frac{\mathbf{e}_A \cdot \mathbf{e}_B}{\|\mathbf{e}_A\|_2 \|\mathbf{e}_B\|_2} + 1 \right)$$



#### 4. `calculate_s_hybrid(p_smoothed: float, sim_nlp: float, n_source: int, k_0: float = 20.0) -> float`

* **Propósito:** Combina dinámicamente la evidencia empírica y la semántica mediante $w(n)$.
* **Fórmula DSM §3.4:**

$$w(n) = \frac{n}{n + k_0}, \quad S_{\text{híbrida}} = w(n) \cdot P_{\text{smoothed}} + (1 - w(n)) \cdot \text{Sim}_{\text{NLP}}$$



---

### Módulo 3: ROI Salarial Sigmoidal (`src/application/roi.py`)

#### 1. `calculate_delta_m_hat(m_hat_intersection: float, m_hat_source: float) -> float`

* **Propósito:** Calcula el incremento salarial esperable $\Delta \hat{m}(h_A, h_B)$.
* **Fórmula DSM §4.1:**

$$\Delta \hat{m}(h_A, h_B) = \hat{m}(f(\{h_A, h_B\}), k) - \hat{m}(f(h_A), k)$$



#### 2. `calculate_s_roi(delta_m_hat: float, gamma: float = 3.0) -> float`

* **Propósito:** Mapea el diferencial salarial a una escala acotada en $(0, 1)$.
* **Fórmula DSM §4.2:**

$$S_{\text{ROI}}(h_A, h_B; \gamma) = \frac{1}{1 + \exp(-\gamma \cdot \Delta \hat{m})}$$



---

### Módulo 4: Scoring Multivariable y Confianza (`src/application/metrics.py`)

#### 1. `calculate_score_z(s_hybrid: float, s_roi: float, alpha: float = 1.0, beta: float = 1.5) -> float`

* **Propósito:** Calcula el Score Multivariable Dirigido $Z(h_A \to h_B) \in (0, 1)$.
* **Fórmula DSM §4.2:**

$$Z(h_A \to h_B) = \left[ S_{\text{híbrida}} \right]^\alpha \cdot \left[ S_{\text{ROI}} \right]^\beta$$



#### 2. `calculate_transition_cost(score_z: float) -> float`

* **Propósito:** Mapea el Score $Z$ al espacio de costo aditivo para optimización en grafos.
* **Fórmula DSM §7.2:**

$$w_{\text{costo}}(h_A \to h_B) = -\ln(Z(h_A \to h_B))$$



#### 3. `calculate_edge_confidence(n_source: int, sigma_hat_squared_intersection: float, k_c: float = 15.0, mu_sigma: float = 0.5) -> float`

* **Propósito:** Calcula el factor de confianza cuantitativo de la arista $C(h_A \to h_B) \in (0, 1]$.
* **Fórmula DSM §5.1:**

$$C(h_A \to h_B) = \left( \frac{n}{n + k_c} \right) \cdot \exp\left( -\mu_{\sigma} \cdot \sqrt{\hat{\sigma}^2_{\text{intersection}}} \right)$$



---

### Módulo 5: Descomposición de Incertidumbre (`src/application/uncertainty.py`)

#### 1. `build_uncertainty_metrics(n_source: int, sigma_hat_squared: float, sim_nlp: float, k_0: float = 20.0) -> UncertaintyMetrics`

* **Propósito:** Construye el Value Object `UncertaintyMetrics` de acuerdo a la taxonomía tripartita.
* **Fórmulas DSM §2:**
* $\mathcal{U}_{\text{freq}} = 1.0 - \frac{n}{n + k_0}$ (Epistémica / Muestral)
* $\mathcal{U}_{\text{sal}} = \hat{\sigma}^2$ (Aleatoria Salarial)
* $\mathcal{U}_{\text{sem}} = 1.0 - \text{Sim}_{\text{NLP}}$ (Semántica)



---

## 4. Matriz de Verificación y Criterios de Aceptación (Checklist)

| Módulo | Pruebas Unitarias Requeridas (`tests/test_*.py`) |
| --- | --- |
| `salary.py` | Validar que $\hat{m}$ retorne $\ln(\tilde{s}_{T_p})$ ante muestras vacías y que $\hat{\sigma}^2_E = \sigma^2_{T_p}$ cuando $|E|=0$. |
| `probability.py` | Comprobar que $P_{\text{smoothed}} \in (0, 1)$; simular $n \to 0$ (domina NLP) vs $n \to \infty$ (domina empírico). |
| `roi.py` | Verificar simetría de la sigmoide: $\Delta \hat{m} = 0 \implies S_{\text{ROI}} = 0.5$; monotonicidad estricta. |
| `metrics.py` | Comprobar que $w_{\text{costo}} > 0 \quad \forall Z \in (0, 1)$; verificar acotamiento de $C \in (0, 1]$. |
| `uncertainty.py` | Instanciación correcta de `UncertaintyMetrics` sin valores `NaN`. |

---

## 5. Próximo Paso Operativo

Al completar la implementación de estas funciones puras y sus pruebas unitarias asociadas, se procederá al **Hito H3: Constructor del Grafo (`src/application/graph_engine.py`)**.

