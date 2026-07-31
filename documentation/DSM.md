# Documento de Especificación Matemática (DSM)

**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$) — Sistema Inteligente de Recomendación Profesional

**Versión:** 1.1.0-Fase0 (Refinamiento Teórico & Rigor Científico)

**Estado:** Congelado / Aprobado para Implementación

---

## 1. Espacios Vectoriales, Dominios y Operadores de Cobertura

### 1.1 Espacios Fundamentales

Definimos los conjuntos finitos y no vacíos que representan las entidades primarias del universo de datos:

* $T_p = \{t_1, t_2, \dots, t_N\}$: Espacio discreto de **Vacantes Laborales** (donde $N = \vert{}T_p\vert{} \ge 1$).
* $H_p = \{h_1, h_2, \dots, h_M\}$: Espacio discreto de **Habilidades Tecnológicas (Skills)** (donde $M = \vert{}H_p\vert{} \ge 1$).
* $\mathcal{P}(T_p)$ y $\mathcal{P}(H_p)$: Conjuntos potencia de vacantes y habilidades, respectivamente.

### 1.2 Funciones Mapeadoras de Soporte

* **Soporte de Vacante ($x$):** Asocia a cada vacante el conjunto de habilidades explícitamente requeridas:

$$x: T_p \to \mathcal{P}(H_p) \setminus \{\emptyset\}$$


* **Frecuencia Empírica de Habilidad ($f$):** Retorna el conjunto de vacantes que demandan la habilidad $h \in H_p$:

$$f: H_p \to \mathcal{P}(T_p), \quad f(h) = \{ t \in T_p \mid h \in x(t) \}$$



Para un subconjunto de habilidades $S \subseteq H_p$, su conjunto de vacantes soporte coocurrente se define como:

$$f(S) = \bigcap_{h \in S} f(h)$$


* **Función Salarial ($s$):** Retorna el salario bruto anualizado/mensualizado de una vacante:

$$s: T_p \to \mathbb{R}^+, \quad s(t) > 0 \quad \forall t \in T_p$$



### 1.3 Cobertura Relativa

Para una vacante $t \in T_p$ y un conjunto de habilidades observadas $D \in \mathcal{P}(H_p) \setminus \{\emptyset\}$:

$$\text{cobertura}(t, D) = \frac{\vert{}x(t) \cap D\vert{}}{\vert{}D\vert{}} \in [0, 1]$$

---

## 2. Taxonomía de la Incertidumbre y Estimación Bayesiana

Se explicitan y desagregan tres fuentes independientes de incertidumbre en el sistema:

$$\mathcal{U}_{\text{total}} = \big\langle \mathcal{U}_{\text{freq}}, \mathcal{U}_{\text{sal}}, \mathcal{U}_{\text{sem}} \big\rangle$$

```
                         INCERTIDUMBRE TOTAL (U_total)
                                      |
         +----------------------------+----------------------------+
         |                            |                            |
         v                            v                            v
Incertidumbre Frecuencial     Incertidumbre Salarial       Incertidumbre Semántica
   (Epistémica / Muestral)          (Aleatoria)                (Representacional)
   U_freq = f(|f(h_A)|)             U_sal = sigma_hat^2_E       U_sem = 1 - Sim_NLP

```

1. **Incertidumbre Frecuencial / Epistémica ($\mathcal{U}_{\text{freq}}$):** Producida por la escasez de observaciones $\vert{}f(h_A)\vert{}$. Es reducible a medida que $N = \vert{}T_p\vert{} \to \infty$.
2. **Incertidumbre Salarial / Aleatoria ($\mathcal{U}_{\text{sal}}$):** Representada por la varianza posterior $\hat{\sigma}^2_E$. Refleja la dispersión intrínseca de la compensación económica para un conjunto de habilidades.
3. **Incertidumbre Semántica ($\mathcal{U}_{\text{sem}}$):** Producida por la distancia en el espacio latente de embeddings $\mathcal{U}_{\text{sem}}(h_A, h_B) = 1 - \text{Sim}_{\text{NLP}}(h_A, h_B)$.

### 2.1 Mediana Robusta del Dominio

Sea $\tilde{s}_{T_p}$ la mediana de salarios en $T_p$. Definimos el Prior Global Logarítmico como:


$$\mu_0 = \ln(\tilde{s}_{T_p})$$

### 2.2 Estimador Salarial Suavizado Robustecido $\hat{m}$

Dado un subconjunto de vacantes $E \subseteq T_p$ y una pseudocuenta de amortiguación $k \ge 0$:

$$\hat{m}(E, k) = \frac{\sum_{t \in E} \ln(s(t)) + k \cdot \mu_0}{\vert{}E\vert{} + k}$$

### 2.3 Varianza Combinada Posterior $\hat{\sigma}^2_E$

Sea $v(E)$ la varianza muestral logarítmica sin sesgar del conjunto $E \subseteq T_p$:

$$v(E) = \begin{cases} 
\frac{1}{|E| - 1} \sum_{t \in E} \left( \ln(s(t)) - \overline{\ln(s)}_E \right)^2 & \text{si } |E| > 1 \\
0 & \text{si } |E| \le 1
\end{cases}$$

Donde $\overline{\ln(s)}_E = \frac{1}{|E|} \sum_{t \in E} \ln(s(t))$.

Para un peso de varianza $k_v > 1$ y varianza global del dominio $\sigma^2_{T_p}$, la varianza combinada posterior $\hat{\sigma}^2_E$ se modela mediante una función por tramos (*piecewise*) que garantiza la continuidad asintótica hacia el prior cuando la evidencia empírica es nula ($|E| = 0$):

$$\hat{\sigma}^2_E = \begin{cases}
\sigma^2_{T_p} & \text{si } |E| = 0 \\
\frac{(|E| - 1) \cdot v(E) + k_v \cdot \sigma^2_{T_p}}{|E| + k_v - 1} & \text{si } |E| \ge 1
\end{cases}$$

#### Propiedad de Consistencia en Caso Límite
Para $|E| = 0$, la ausencia total de observaciones empíricas hace colapsar la distribución posterior de la varianza a la varianza global del mercado:
$$\lim_{|E| \to 0} \hat{\sigma}^2_E = \sigma^2_{T_p}$$
Evitando la distorsión numérica de sobreestimación $\frac{k_v}{k_v - 1} \sigma^2_{T_p}$ derivada de aplicar la fórmula continua sobre muestras vacías.

---

## 3. Dinámica Probabilística y Métrica Híbrida

### 3.1 Probabilidad Suavizada por Laplace

Para mitigar la varianza en bajas muestras ($\vert{}f(h_A)\vert{} \approx 0$), definimos:

$$P_{\text{smoothed}}(h_B \mid h_A) = \frac{\vert{}f(h_A) \cap f(h_B)\vert{} + \epsilon}{\vert{}f(h_A)\vert{} + \epsilon \cdot \vert{}T_p\vert{}}$$

### 3.2 Transición Dinámica Semántica-Empírica ($S_{\text{híbrida}}$)

Sea $e_h \in \mathbb{R}^d$ el embedding NLP de la habilidad $h$. Definimos la similitud semántica acotada:

$$\text{Sim}_{\text{NLP}}(h_A, h_B) = \frac{1}{2} \left( \frac{e_A \cdot e_B}{\Vert{}e_A\Vert{}_2 \Vert{}e_B\Vert{}_2} + 1 \right) \in [0, 1]$$

Usando la función de masa de evidencia $w(n) = \frac{n}{n + k_0}$ con $n = \vert{}f(h_A)\vert{}$:

$$S_{\text{híbrida}}(h_A, h_B) = w(\vert{}f(h_A)\vert{}) \cdot P_{\text{smoothed}}(h_B \mid h_A) + \left(1 - w(\vert{}f(h_A)\vert{})\right) \cdot \text{Sim}_{\text{NLP}}(h_A, h_B)$$

---

## 4. ROI Salarial y Score Multivariable Dirigido $Z$

### 4.1 Incremento Salarial Logarítmico Esperado ($\Delta \hat{m}$)

$$\Delta \hat{m}(h_A, h_B) = \hat{m}\left(f(\{h_A, h_B\}), k\right) - \hat{m}\left(f(h_A), k\right)$$

### 4.2 ROI Sigmoidal y Score Dirigido $Z$

$$S_{\text{ROI}}(h_A, h_B; \gamma) = \frac{1}{1 + \exp\left(-\gamma \cdot \Delta \hat{m}(h_A, h_B)\right)}$$

$$Z(h_A \to h_B; \alpha, \beta, \gamma) = \left[ S_{\text{híbrida}}(h_A, h_B) \right]^\alpha \cdot \left[ S_{\text{ROI}}(h_A, h_B; \gamma) \right]^\beta \in (0, 1)$$

---

## 5. Análisis de Incertidumbre, Confiabilidad y Extensión Futura (Sección Nueva)

### 5.1 Métricas de Confiabilidad de Arista $C(h_A \to h_B)$

Para evaluar la solidez cuantitativa de una transición en el grafo de manera independiente del score $Z$, definimos la **Función de Confianza de Arista ($C$)**:

$$C(h_A \to h_B) = \left( \frac{\vert{}f(h_A)\vert{}}{\vert{}f(h_A)\vert{} + k_c} \right) \cdot \exp\left( - \mu_{\sigma} \cdot \hat{\sigma}_{f(\{h_A, h_B\})} \right)$$

Donde:

* $\frac{\vert{}f(h_A)\vert{}}{\vert{}f(h_A)\vert{} + k_c} \in [0, 1)$ penaliza la insuficiencia muestral epistémica ($k_c > 0$).
* $\exp\left( - \mu_{\sigma} \cdot \hat{\sigma} \right) \in (0, 1]$ penaliza la volatilidad o varianza aleatoria salarial posterior.

#### Score Corregido por Confianza ($Z'$)

Se habilita la opción de modulación de decisión:


$$Z'(h_A \to h_B) = C(h_A \to h_B) \cdot Z(h_A \to h_B)$$

### 5.2 Trabajo Futuro: Formulación de ROI Ajustado por Riesgo

Para incorporar la teoría de portafolios financieros (Análogo al Ratio de Sharpe), se documenta para fases posteriores el reemplazo del diferencial simple $\Delta \hat{m}$ por el **Diferencial Ajustado por Riesgo Salarial**:

$$\Delta \hat{m}_{\text{ajustado}}(h_A, h_B) = \Delta \hat{m}(h_A, h_B) - \lambda_{\text{riesgo}} \cdot \hat{\sigma}_{f(\{h_A, h_B\})}$$

Donde $\lambda_{\text{riesgo}} \ge 0$ actúa como el coeficiente de aversión al riesgo del profesional.

---

## 6. Formalización Topológica del Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)

### 6.1 Especificación Formal de la Estructura

El **Bayesian Skill Transition Graph** se define como la 4-tupla:

$$\mathcal{G}_{\text{BSTG}} = (V, E, W_Z, C)$$

Con las siguientes **propiedades invariantes de grafo**:

1. **Dirigido e Invariante a Bucles:** $(V, E)$ es un grafo dirigido sin auto-lazos: $\forall (h_A, h_B) \in E \implies h_A \neq h_B$.
2. **Sin Multi-Aristas:** Existe a lo sumo una arista dirigida en cada sentido entre cualquier par de vértices.
3. **Dispersión Controlada (Poda por Umbral):** $E = \{ (h_A, h_B) \in V \times V \mid h_A \neq h_B \text{ y } Z(h_A \to h_B) \ge \tau_{\text{threshold}} \}$.
4. **Positividad Estricta de Costos:** Todos los pesos de transición ponderados son estrictamente positivos $w(e) > 0$.
5. **No Conexidad Fuerte Necesaria:** $\mathcal{G}_{\text{BSTG}}$ admite componentes fuertemente conexas disjuntas o nodos sumidero/fuente.

---

## 7. Formulación y Demostración del Optimizador de Rutas

### 7.1 Definición de la Función Objetivo

Sea una ruta de aprendizaje $C = (v_1, v_2, \dots, v_L)$ una secuencia ordenada de vértices en $V$ donde $(v_i, v_{i+1}) \in E$. Definimos la utilidad acumulada de la trayectoria $J(C)$ como:

$$J(C) = \prod_{i=1}^{L-1} Z(v_i \to v_{i+1})$$

Buscamos hallar la ruta óptima $C^*$ que maximiza la utilidad:

$$C^* = \arg\max_{C} J(C)$$

### 7.2 Demostración Formal de Equivalencia a Camino Mínimo

#### Teorema:

*La maximización del producto de scores $Z$ sobre la trayectoria $C$ es estrictamente equivalente a la minimización de la suma de costos logarítmicos negativos sobre un algoritmo de camino mínimo (Dijkstra).*

#### Demostración:

1. Dado que $Z(v_i \to v_{i+1}) \in (0, 1)$, $J(C) \in (0, 1)$ para todo $L > 1$.
2. Aplicamos la función logaritmo natural ($\ln$), la cual es una transformación **estrictamente creciente**:

$$\arg\max_{C} J(C) \iff \arg\max_{C} \ln\left( J(C) \right)$$


3. Aplicando propiedades de logaritmos sobre productos:

$$\ln\left( J(C) \right) = \ln\left( \prod_{i=1}^{L-1} Z(v_i \to v_{i+1}) \right) = \sum_{i=1}^{L-1} \ln\left( Z(v_i \to v_{i+1}) \right)$$


4. Multiplicando por $-1$, invertimos el problema de maximización a **minimización**:

$$\arg\max_{C} \ln\left( J(C) \right) \iff \arg\min_{C} \left[ -\sum_{i=1}^{L-1} \ln\left( Z(v_i \to v_{i+1}) \right) \right]$$


5. Distribuyendo el signo negativo dentro de la sumatoria y definiendo la función de costo de arista $w_{\text{costo}}(u \to v) = -\ln(Z(u \to v))$:

$$\arg\min_{C} \sum_{i=1}^{L-1} w_{\text{costo}}(v_i \to v_{i+1})$$



Puesto que $0 < Z < 1 \implies -\ln(Z) > 0$, la función de costo $w_{\text{costo}}$ es estrictamente positiva, lo que **garantiza la ausencia de ciclos de costo negativo** y demuestra la convergencia determinista del algoritmo de Dijkstra. $\blacksquare$

---

## 8. Protocolo de Validación Experimental & Pruebas Estadística ($H_5$)

Para transformar esta especificación en un marco metodológico publicable, el Hito $H_5$ implementará el siguiente protocolo de tres capas:

```
+-----------------------------------------------------------------------------------+
|                        PROTOCOLO DE VALIDACIÓN EXPERIMENTAL (H5)                  |
+-----------------------------------------------------------------------------------+
| 1. ANÁLISIS DE SENSIBILIDAD  | 2. VALIDACIÓN BOOTSTRAP       | 3. ABLATION STUDY  |
|    - Variación hiperparámetros - Remuestreo (100 iteraciones)|    - Modelo A (Freq)|
|    - Impacto en Diámetro,     - Intervalos de Confianza   |    - Modelo B (+NLP)|
|      PageRank y Densidad        sobre Z y Rutas             |    - Modelo C (+Sal)|
|                                                              |    - Modelo D (Full)|
+-----------------------------------------------------------------------------------+

```

### 8.1 Análisis de Sensibilidad Topológica

Se variarán sistemáticamente los hiperparámetros en los rangos: $\alpha \in [0.5, 2.0]$, $\beta \in [0.5, 2.0]$, $\gamma \in [1.0, 5.0]$, $k_0 \in [5, 50]$, $\tau_{\text{threshold}} \in [0.01, 0.20]$. Se medirán las siguientes métricas globales del grafo:

* Densidad del grafo $\vert{}\mathcal{E}\vert{} / (\vert{}V\vert{}(\vert{}V\vert{}-1))$.
* Diámetro del grafo y distancia media entre nodos.
* Estabilidad del ranking de centralidad (PageRank) mediante la correlación de rango de Spearman.

### 8.2 Validación por Bootstrapping (100 Iteraciones)

Se ejecutará un proceso de remuestreo con reemplazo sobre `mock_data.json` ($B=100$ réplicas de tamaño $N=100$). Para cada arista $e = (h_A, h_B)$, se calculará:

* Error estándar empírico $\hat{SE}(Z_{e})$.
* Intervalo de Confianza Percentil del 95% para $Z(h_A \to h_B)$.
* Ratio de Persistencia Topológica: Porcentaje de réplicas en las cuales la arista $e$ supera el umbral $\tau_{\text{threshold}}$.

### 8.3 Estudio de Ablación (*Ablation Study*)

Se evaluarán cuatro variantes del sistema para aislar la contribución de cada componente matemático:

* **Modelo A (Baseline Frecuencial Puro):** $\alpha=1, \beta=0, w(n)=1$ (Solo $P(h_B \mid h_A)$).
* **Modelo B (Frecuencial + Prior NLP):** $\alpha=1, \beta=0, w(n) = n / (n + k_0)$ (Sincronización $S_{\text{híbrida}}$ sin salario).
* **Modelo C (Frecuencial + Financiero):** $\alpha=1, \beta=1.5, w(n)=1$ (Sin smoothing semántico NLP).
* **Modelo D (Modelo Completo $\mathcal{G}_{\text{BSTG}}$):** $\alpha=1, \beta=1.5, w(n) = n / (n + k_0)$, $S_{\text{ROI}}$ activado.

---

## 9. Resumen de Hiperparámetros de Referencia

| Hiperparámetro | Símbolo | Default | Propósito en $\mathcal{G}_{\text{BSTG}}$ |
| --- | --- | --- | --- |
| **Prior Salarial** | $k$ | `10.0` | Suavizado Shrinkage hacia la mediana global. |
| **Prior Varianza** | $k_v$ | `5.0` | Grados de libertad para la varianza posterior. |
| **Laplace Epsilon** | $\epsilon$ | `0.01` | Suavizado aditivo contra frecuencias nulas. |
| **Semisaturación** | $k_0$ | `20.0` | Constante de inflexión empírica vs semántica. |
| **Sensibilidad ROI** | $\gamma$ | `3.0` | Escala sigmoidal ante el delta salarial $\Delta \hat{m}$. |
| **Confianza Muestral** | $k_c$ | `15.0` | Constante de saturación para la confianza de arista $C$. |
| **Penalización Varianza** | $\mu_{\sigma}$ | `0.5` | Factor de atenuación de confianza por volatilidad salarial. |
| **Exponente Grafos** | $\alpha$ | `1.0` | Ponderador de la probabilidad híbrida. |
| **Exponente ROI** | $\beta$ | `1.5` | Ponderador del rendimiento económico. |
| **Umbral Arista** | $\tau_{\text{threshold}}$ | `0.05` | Filtro de dispersión y poda del grafo. |
