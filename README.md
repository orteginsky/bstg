# Bayesian Skill Transition Graph (BSTG)

> **A Bayesian Graph Machine Learning engine for modeling the technology job market and recommending optimal learning paths.**

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/)
[![Architecture](https://img.shields.io/badge/Architecture-Clean%20Architecture-green.svg)]()
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange.svg)]()
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

# Why BSTG?

Modern job platforms can answer questions such as:

- Which jobs match my current skills?
- Which companies are hiring?

However, they **cannot answer** questions like:

- What should I learn next?
- Which skill is most likely to increase my salary?
- Which learning path maximizes long-term career growth?
- How are technical skills actually connected in the labor market?

**Bayesian Skill Transition Graph (BSTG)** addresses these questions by modeling the labor market as a **directed probabilistic graph of skill transitions**, where each edge combines:

- empirical evidence extracted from job postings,
- semantic similarity from NLP embeddings,
- expected salary improvement,
- Bayesian statistical smoothing for sparse observations.

The result is an explainable recommendation engine capable of suggesting the **Next Best Skill** instead of simply recommending job vacancies.

---

# Project Overview

```text
              Job Platforms
          (OCC, LinkedIn, etc.)
                    │
                    ▼
           Directed Web Crawler
                    │
                    ▼
          Skill & Salary Extraction
                    │
                    ▼
      Bayesian Skill Transition Graph
                    │
                    ▼
         Learning Path Optimizer
                    │
                    ▼
      Career Recommendations & Analytics
```

---

# Key Features

- Directed probabilistic skill graph
- Bayesian empirical salary estimation
- Cold Start mitigation using NLP embeddings
- Directed conditional probabilities instead of symmetric similarity metrics
- Expected Salary ROI estimation
- Optimal learning path computation
- Explainable recommendations
- Clean Architecture + Domain-Driven Design
- Fully testable mathematical core

---

# Mathematical Foundation

BSTG combines concepts from:

- Bayesian Statistics
- Graph Machine Learning
- Natural Language Processing
- Optimization
- Empirical Bayes
- Directed Graph Theory

The mathematical specification is documented separately in

```text
docs/DSM.md
```

The core model is based on:

- Bayesian salary estimation
- Directed conditional probability

\[
P(h_B|h_A)
\]

- Hybrid semantic-empirical transition score

- Expected Salary ROI

- Directed edge score

\[
Z(h_A \rightarrow h_B)
\]

- Shortest-path optimization over transformed graph costs

Complete derivations and proofs are intentionally kept outside the README.

---

# Repository Structure

```text
src/
│
├── domain/
│   ├── skills.py
│   ├── vacancies.py
│   ├── graph.py
│   └── value_objects.py
│
├── application/
│   ├── salary.py
│   ├── probability.py
│   ├── roi.py
│   ├── metrics.py
│   ├── uncertainty.py
│   ├── graph_engine.py
│   ├── optimizer.py
│   └── simulation.py
│
├── mock/
│   ├── generator.py
│   └── mock_data.json
│
├── adapters/
│
└── infrastructure/
│
tests/
docs/
```

The mathematical engine lives entirely inside:

```text
src/application/
```

and is intentionally independent from:

- databases
- web frameworks
- crawlers
- APIs

---

# Current Development Stage

| Phase | Status |
|--------|--------|
| Domain Model | ✅ Completed |
| Mathematical Specification (DSM) | ✅ Completed |
| Mock Dataset Generator | 🚧 In Progress |
| Mathematical Engine | 🚧 In Progress |
| Graph Builder | ⏳ Planned |
| Route Optimizer | ⏳ Planned |
| Statistical Validation | ⏳ Planned |
| Playwright Crawler | ⏳ Planned |
| PostgreSQL Integration | ⏳ Planned |
| FastAPI | ⏳ Planned |
| Frontend Dashboard | ⏳ Planned |

---

# Example Recommendation

Suppose a software engineer currently knows

```text
Python
```

BSTG may recommend

```text
Python
      │
      ▼
SQL
      │
      ▼
Docker
      │
      ▼
AWS
      │
      ▼
MLOps
```

Each transition is selected by maximizing a probabilistic score that combines:

- technical feasibility,
- observed market transitions,
- semantic similarity,
- expected salary increase.

---

# Running the Project

## Clone

```bash
git clone https://github.com/your-user/bstg.git
cd bstg
```

## Create Environment

```bash
python -m venv venv

source venv/bin/activate
```

Windows

```powershell
venv\Scripts\activate
```

## Install

```bash
pip install -r requirements.txt
```

---

# Roadmap

## Phase 0 — Mathematical Core

- Domain model
- Synthetic dataset generator
- Bayesian estimators
- Graph construction
- Route optimizer
- Statistical validation

## Phase 1 — Directed Web Crawler

- Playwright
- HTML parsers
- Data normalization

## Phase 2 — Persistence Layer

- PostgreSQL
- SQLAlchemy
- Repository Pattern

## Phase 3 — API

- FastAPI
- Async Services
- Dependency Injection

## Phase 4 — Visualization

- Interactive graph visualization
- Dashboard
- Career recommendation interface

---

# Scientific Validation

The project includes an experimental validation protocol composed of:

- Sensitivity Analysis
- Bootstrap Resampling
- Ablation Study
- Unit Testing
- Integration Testing

The complete methodology is documented in

```text
docs/Validation.md
```

---

# Documentation

| Document | Description |
|-----------|-------------|
| `README.md` | Project overview |
| `docs/DSM.md` | Mathematical specification |
| `docs/Architecture.md` | Software architecture |
| `docs/Roadmap.md` | Development roadmap |
| `docs/Validation.md` | Experimental protocol |

---

# Long-Term Vision

BSTG is designed to evolve from a recommendation engine into a complete research platform for:

- Bayesian Graph Learning
- Labor Market Analytics
- Skill Graph Mining
- Explainable AI
- Multi-objective Career Optimization
- Graph Neural Networks
- Temporal Labor Graphs

---

# License

Released under the MIT License.

See the `LICENSE` file for details.