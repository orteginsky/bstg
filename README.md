# Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)
> **Sistema Inteligente de Recomendación Profesional y Análisis de Mercado Laboral (Tech Sector)**

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Architecture](https://img.shields.io/badge/Architecture-Clean%20%2F%20DDD-green.svg)](#-arquitectura-del-proyecto)
[![Math-Core](https://img.shields.io/badge/Math--Engine-Bayesian%20Empirical-orange.svg)](#-fundamentación-matemática-dsm-v110)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📌 Visión General

El **Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)** es un motor de recomendación de carreras y análisis de mercado laboral diseñado para el sector tecnológico. A través de un **Crawler Dirigido** sobre plataformas de empleo y un **Motor de Grafo Probabilístico Dirigido**, el sistema modela las relaciones de dependencia entre habilidades tecnológicas ($H_p$) y calcula rutas óptimas de aprendizaje ($C_1 \subset C_2 \subset \dots \subset C$) que maximizan el **Retorno de Inversión (ROI) Salarial esperado** y la factibilidad de transición técnica.

A diferencia de los sistemas tradicionales basados en filtrado colaborativo o similitud simétrica de Jaccard, $\mathcal{G}_{\text{BSTG}}$ utiliza **probabilidades condicionales dirigidas suavizadas**, **estimadores Bayesianos-Empíricos** contra *Cold Start*, y una **métrica híbrida dinámica** que sincroniza el análisis semántico de NLP con la evidencia empírica real del mercado laboral.

---

## 📐 Fundamentación Matemática (DSM v1.1.0)

El sistema formaliza el mercado laboral como una 4-tupla $\mathcal{G}_{\text{BSTG}} = (V, E, W_Z, C)$ sobre el espacio de habilidades $H_p$ y vacantes $T_p$:

### 1. Estimación Salarial Suavizada Robustecida ($\hat{m}$)
Utiliza la mediana global de salarios $\tilde{s}_{T_p}$ como Prior Logarítmico $\mu_0 = \ln(\tilde{s}_{T_p})$ y aplica un suavizado de amortiguación ($k$):
$$\hat{m}(E, k) = \frac{\sum_{t \in E} \ln(s(t)) + k \cdot \ln(\tilde{s}_{T_p})}{\vert{}E\vert{} + k}$$

### 2. Probabilidad Condicional Dirigida Suavizada ($P_{\text{smoothed}}$)
Mide la asimetría de dependencia entre dos habilidades mediante un suavizado Laplaciano aditivo ($\epsilon$):
$$P_{\text{smoothed}}(h_B \mid h_A) = \frac{\vert{}f(h_A) \cap f(h_B)\vert{} + \epsilon}{\vert{}f(h_A)\vert{} + \epsilon \cdot \vert{}T_p\vert{}}$$

### 3. Transición Semántico-Empírica Híbrida ($S_{\text{híbrida}}$)
Combina la similitud semántica en el espacio vectorial latent NLP ($\text{Sim}_{\text{NLP}}$) con la evidencia empírica mediante la función de masa $w(n) = \frac{n}{n + k_0}$:
$$S_{\text{híbrida}}(h_A, h_B) = w(\vert{}f(h_A)\vert{}) \cdot P_{\text{smoothed}}(h_B \mid h_A) + \left(1 - w(\vert{}f(h_A)\vert{})\right) \cdot \text{Sim}_{\text{NLP}}(h_A, h_B)$$

### 4. Score Multivariable Dirigido ($Z$) y ROI Sigmoidal ($S_{\text{ROI}}$)
$$S_{\text{ROI}}(h_A, h_B; \gamma) = \frac{1}{1 + \exp\left(-\gamma \cdot \Delta \hat{m}(h_A, h_B)\right)}$$

$$Z(h_A \to h_B; \alpha, \beta, \gamma) = \left[ S_{\text{híbrida}}(h_A, h_B) \right]^\alpha \cdot \left[ S_{\text{ROI}}(h_A, h_B; \gamma) \right]^\beta \in (0, 1)$$

### 5. Optimización de Rutas (Demostración Teórica)
La maximización de la utilidad compuesta $\prod Z$ se reduce a la minimización de la suma aditiva de costos strictly positivos sobre el grafo utilizando el algoritmo de Dijkstra:
$$\max \prod_{i=1}^{L-1} Z(v_i \to v_{i+1}) \iff \min \sum_{i=1}^{L-1} w_{\text{costo}}(v_i \to v_{i+1}), \quad w_{\text{costo}} = -\ln(Z)$$

---

## 🏗 Arquitectura del Proyecto

El código está estructurado bajo **Clean Architecture** y **Domain-Driven Design (DDD)**, garantizando que el núcleo matemático de dominio y aplicación se mantenga 100% independiente de bases de datos, librerías de scraping o frameworks web.

```text
src/
├── domain/            # Modelos Pydantic v2 inmutables, Value Objects y Agregados (Sin I/O)
│   ├── value_objects.py
│   ├── skills.py
│   ├── vacancies.py
│   └── graph.py
│
├── application/       # Motor Matemático Puro, Construcción de Grafo y Optimizador
│   ├── salary.py
│   ├── probability.py
│   ├── roi.py
│   ├── metrics.py
│   ├── uncertainty.py
│   ├── graph_engine.py
│   ├── optimizer.py
│   └── simulation.py  # Protocolo experimental (Sensibilidad, Bootstrap 100x, Ablación)
│
├── mock/              # Generador de datos sintéticos con distribuciones Zipf + Log-Normal
│   ├── generator.py
│   └── mock_data.json
│
├── adapters/          # (Fases Futuras) Persistencia SQLAlchemy ORM y Playwright Scraper
└── infrastructure/    # (Fases Futuras) FastAPI Endpoints, DB Pooling y DI

tests/                 # Suite de PyTest y pruebas de validación estadística

```

---

## 🗺 Hoja de Ruta Global del Proyecto

El desarrollo del proyecto se divide en 5 grandes etapas secuenciales:

* [x] **FASE 0: Núcleo Matemático y Simulación Local** *(Actual)*
* [x] **H0:** Diseño Formal del Dominio (`src/domain/`)
* [x] **H1:** Dataset Sintético y Generador Zipf/Log-Normal (`src/mock/`)
* [x] **H2:** Motor Matemático Puro (`src/application/`)
* [x] **H3:** Constructor del Grafo In-Memory (`src/application/graph_engine.py`)
* [x] **H4:** Optimizador de Rutas de Aprendizaje (`src/application/optimizer.py`)
* [x] **H5:** Protocolo de Validación Estadística & Tests (`src/application/simulation.py`, `tests/`)


* [ ] **FASE 1: Crawler Dirigido (Playwright)**
* [ ] **FASE 2: Persistencia y Almacenamiento (PostgreSQL & SQLAlchemy)**
* [ ] **FASE 3: API RESTful (FastAPI & Async Engine)**
* [ ] **FASE 4: Dashboard Interactivo y Visualización de Grafos (Frontend)**

---

## 🚀 Guía de Inicio Rápido (Fase 0 - Simulación Local)

### Requisitos Previos

* Python 3.11+
* Gestor de paquetes `pip` o `poetry`

### 1. Instalación del Entorno

```bash
# Clonar el repositorio
git clone [https://github.com/tu-usuario/bstg-recommendation-engine.git](https://github.com/tu-usuario/bstg-recommendation-engine.git)
cd bstg-recommendation-engine

# Crear y activar entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias puras para Fase 0
pip install -r requirements.txt

```

### 2. Generación del Dataset Sintético

Para generar o regenerar el archivo `mock_data.json` con 100 vacantes y 30 skills bajo la Ley de Zipf y distribución Log-Normal:

```bash
python -m src.mock.generator

```

### 3. Ejecución de la Batería de Pruebas y Validación Estadística ($H_5$)

```bash
# Ejecutar todas las pruebas unitarias e integradas
pytest tests/ -v

# Ejecutar el protocolo de validación experimental (Sensibilidad, Bootstrap y Ablación)
python -m src.application.simulation

```

### 4. Ejemplo de Búsqueda de Ruta Óptima (Python Script)

```python
from src.mock.generator import load_mock_data
from src.application.graph_engine import build_skill_graph
from src.application.optimizer import get_next_best_steps

# 1. Cargar datos y construir el BSTG
vacancies, skills = load_mock_data("src/mock/mock_data.json")
graph = build_skill_graph(vacancies, skills)

# 2. Consultar el "Next Best Step" para un profesional en Python
recommendations = get_next_best_steps(graph, source_skill_id="python", top_k=3)

for rec in recommendations:
    print(f"Skill: {rec.target_name} | Score Z: {rec.score_z:.4f} | Delta Salario: +${rec.expected_delta:.2f} USD")

```

---

## 🔬 Especificaciones de Validación Experimental ($H_5$)

El sistema incluye tres baterías de pruebas de rigor científico:

1. **Análisis de Sensibilidad Topológica:** Evaluación de la densidad y diámetro del grafo al fluctuar hiperparámetros ($\alpha, \beta, \gamma, k_0$).
2. **Bootstrapping (100 Réplicas):** Medición de varianza, error estándar $\hat{SE}(Z_e)$ e Intervalos de Confianza del 95% mediante remuestreo de vacantes.
3. **Estudio de Ablación:** Análisis comparativo de 4 modelos (A: Frecuencial Puro, B: Frecuencial+NLP, C: Frecuencial+Salario, D: Modelo Completo $\mathcal{G}_{\text{BSTG}}$).

---

## 📄 Licencia

Este proyecto se distribuye bajo los términos de la Licencia **MIT**. Consulta el archivo `LICENSE` para más información.
