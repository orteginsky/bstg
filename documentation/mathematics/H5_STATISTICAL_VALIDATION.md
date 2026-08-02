# Hito H5: Protocolo de Validación Estadística & Suite de Simulación (`src/application/simulation.py` & `tests/`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar la suite de validación cuantitativa y las pruebas de simulación estadística sobre `mock_data.json`, ejecutando análisis de sensibilidad de hiperparámetros, bootstrapping de aristas, estudios de ablación y baterías de pruebas unitarias que garanticen la estabilidad científica del sistema antes de pasar a la integración con infraestructura externa.

---

## 1. Principios de Arquitectura & Reglas de Implementación

1. **Reproducibilidad Absoluta (Determinismo):**
   * Todas las pruebas probabilísticas (ej. Bootstrapping) deben fijar explícitamente la semilla estocástica (`seed=42`).
2. **Evaluación no Invasiva:**
   * El módulo de simulación (`simulation.py`) actúa como un cliente del motor de aplicación (`graph_engine.py`, `optimizer.py`) sin alterar las clases del dominio ni la lógica de cálculo.
3. **Métricas Científicas Claras:**
   * Las validaciones deben retornar reportes estructurados con métricas cuantitativas (rangos, correlaciones de Spearman, intervalos de confianza, varianzas) listas para su análisis o consumo en reportes técnicos.

---

## 2. Estructura de Archivos del Hito H5

```text
src/
└── application/
    └── simulation.py     # Suite de experimentos: Sensibilidad, Bootstrap y Ablación

tests/
├── test_probability.py   # Pruebas unitarias de Laplace, NLP y S_hibrida
├── test_salary.py        # Pruebas unitarias de m_hat y sigma_hat_squared
├── test_graph.py         # Pruebas de integración para la construcción de SkillGraph
├── test_optimizer.py     # Pruebas del algoritmo de Dijkstra y rutas óptimas
└── test_simulation.py    # Pruebas automatizadas del protocolo experimental (H5)

```

---

## 3. Guía de Implementación del Protocolo Experimental (`simulation.py`)

### Experimento 1: Análisis de Sensibilidad Topológica

* **Propósito:** Evaluar cómo responde la estructura global de $\mathcal{G}_{\text{BSTG}}$ ante variaciones sistemáticas en el conjunto completo de hiperparámetros declarados en el DSM §8.1.
* **Pasos a Implementar:**
1. Realizar barridos de sensibilidad en los rangos especificados por el DSM:
   * Exponente de probabilidad híbrida $\alpha \in [0.5, 2.0]$
   * Exponente de ROI salarial $\beta \in [0.5, 2.0]$
   * Factor de escala sigmoidal salarial $\gamma \in [1.0, 5.0]$
   * Constante de semisaturación $k_0 \in [5, 50]$
   * Umbral de poda de aristas $\tau_{\text{threshold}} \in [0.01, 0.20]$
2. Para cada configuración de hiperparámetros, construir el `SkillGraph` sobre `mock_data.json`.
3. Registrar y analizar los efectos sobre las siguientes métricas topológicas y estructurales:
   * Número total de aristas retenidas $|E|$.
   * Densidad del grafo: $\frac{|E|}{|V|(|V|-1)}$.
   * Diámetro del grafo y distancia promedio entre pares alcanzables.
   * Distribución de pesos de arista ($Z$ y $w_{\text{costo}}$).
   * Estabilidad del ranking de centralidad y top 10 transiciones mediante la correlación de rango de Spearman.
4. Criterio de Aceptación: La topología no debe colapsar a $0$ aristas ni saturarse al $100\%$ dentro de los rangos de referencia del DSM v1.1.0, manteniendo estabilidad en el ordenamiento de aristas principales.



### Experimento 2: Validación por Bootstrapping ($B=100$)

* **Propósito:** Medir la estabilidad de los scores $Z(h_A \to h_B)$ y la resistencia de las aristas ante fluctuaciones en la muestra de vacantes.
* **Pasos a Implementar:**
1. Realizar $B = 100$ iteraciones de remuestreo con reemplazo sobre las 100 vacantes de `mock_data.json`.
2. En cada réplica $b$, reconstruir $\mathcal{G}_{\text{BSTG}}^{(b)}$.
3. Para las aristas principales (ej. `Python` $\to$ `SQL`, `Python` $\to$ `FastAPI`):
* Calcular la media $\bar{Z}_e$ y el error estándar empírico $\hat{SE}(Z_e)$.
* Construir el Intervalo de Confianza del $95\%$ mediante percentiles ($2.5\%$ y $97.5\%$).
* Calcular el **Ratio de Persistencia Topológica**: Porcentaje de las 100 réplicas donde la arista supera el umbral $\tau_{\text{threshold}}$.





### Experimento 3: Estudio de Ablación (*Ablation Study*)

* **Propósito:** Aislar y cuantificar la contribución de cada módulo del DSM v1.1.0 en las recomendaciones resultantes.
* **Variantes a Comparar:**
* **Modelo A (Frecuencia Pura):** $\alpha=1.0, \beta=0.0, w(n)=1.0$ (Solo $P(h_B \mid h_A)$).
* **Modelo B (Frecuencia + NLP):** $\alpha=1.0, \beta=0.0, w(n)=\frac{n}{n+k_0}$ (Sincronización $S_{\text{híbrida}}$ sin factor económico).
* **Modelo C (Frecuencia + Salario):** $\alpha=1.0, \beta=1.5, w(n)=1.0$ (Sin suavizado semántico NLP).
* **Modelo D (Modelo Completo $\mathcal{G}_{\text{BSTG}}$):** $\alpha=1.0, \beta=1.5, w(n)=\frac{n}{n+k_0}$, con $S_{\text{ROI}}$ activado.


* **Evaluación:** Comparar las rutas generadas para la consulta *"Next Best Step desde Python"* entre los 4 modelos y documentar el impacto de la incorporación del componente financiero ($S_{\text{ROI}}$) y el componente de cold-start ($Sim_{\text{NLP}}$).

---

## 4. Guía de Pruebas Unitarias e Integración (`tests/`)

### 1. `tests/test_probability.py`

* Validar que $P_{\text{smoothed}} \in (0, 1)$ bajo cualquier valor de $\epsilon > 0$.
* Probar la convergencia de $S_{\text{híbrida}}$:
* Cuando $n = 0 \implies S_{\text{híbrida}} = \text{Sim}_{\text{NLP}}$.
* Cuando $n \to \infty \implies S_{\text{híbrida}} \to P_{\text{smoothed}}$.



### 2. `tests/test_salary.py`

* Verificar que cuando la lista de salarios es vacía ($|E| = 0$), $\hat{m}$ retorna exactamente el prior logarítmico $\mu_0 = \ln(\tilde{s}_{T_p})$.
* Verificar la propiedad de la mediana robusta ante outliers salariales extremos (ej. una vacante con salario $\$10,000,000$ USD no debe distorsionar desproporcionadamente la estimación).

### 3. `tests/test_graph.py`

* Cargar `mock_data.json` e instanciar `SkillGraph`.
* Verificar que no existen auto-lazos (`source_id != target_id`).
* Comprobar que toda arista cuyos datos provengan de un nodo con $|f(h_A)| < k_0$ tenga la bandera `cold_start == True`.

### 4. `tests/test_optimizer.py`

* **Evaluación del Criterio de Éxito de la Fase 0:**
* Ejecutar `get_next_best_steps(graph, "python", top_k=5)` y validar que retorne 5 alternativas estructuradas de tipo `NextBestStepResult`.
* Verificar que para cualquier ruta válida $C$, la suma de costos aditivos $-\sum \ln(Z_i)$ coincide con el producto logarítmico $-\ln(\prod Z_i)$ con una precisión de punto flotante $\le 10^{-6}$.



---

## 5. Matriz de Verificación y Criterios de Cierre para la FASE 0

El proyecto podrá dar por concluidas las actividades de la **Fase 0** únicamente cuando se cumplan de manera determinista los siguientes puntos:

| Criterio | Método de Verificación |
| --- | --- |
| **Paso del Suite de Pruebas** | $100\%$ de las pruebas ejecutadas mediante `pytest` deben resultar exitosas (`0 failures, 0 errors`). |
| **Respuesta al Criterio de Éxito** | El sistema responde correctamente a consultas del tipo: *"Conozco Python, ¿cuál es el siguiente paso con mayor ROI salarial esperable?"* utilizando únicamente `mock_data.json`. |
| **Cero Acoplamiento de Infraestructura** | Ningún módulo bajo `src/domain/` o `src/application/` importa librerías de persistencia, crawling o frameworks web. |
| **Sostenibilidad Científica** | Los scripts de `simulation.py` generan los reportes de sensibilidad, bootstrap (100x) y ablación de manera ejecutable y reproducible. |

---

## 6. Resumen de la Fase 0 y Próximo Gran Paso

Al concluir la ejecución de los 6 hitos ($H_0 \to H_5$) especificados en estos documentos Markdown, dispondremos de un **Math Engine** y una arquitectura de dominio probada, robusta y con rigor científico.

El siguiente paso en el roadmap del proyecto será avanzar hacia la **FASE 1: Crawler Dirigido con Playwright** para sustituir los datos sintéticos de `mock_data.json` por vacantes reales extraídas del mercado laboral.
