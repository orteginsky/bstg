# Hito H1: Dataset Sintético y Script Generador (`src/mock/`)
**Proyecto:** Bayesian Skill Transition Graph ($\mathcal{G}_{\text{BSTG}}$)  
**Fase:** Fase 0 — Simulación Local  
**Objetivo:** Implementar el generador de datos sintéticos `generator.py` y producir el dataset de prueba `mock_data.json` respetando las distribuciones estocásticas del mercado laboral (Zipfiana para habilidades, Log-Normal para salarios).

---

## 1. Especificaciones Estadísticas del Generador

Para garantizar que el dataset no sea aleatorio uniforme y refleje la estructura del mercado real, el generador debe aplicar los siguientes modelos probabilísticos:

1. **Distribución de Frecuencia de Habilidades (Ley de Zipf):**
   * El universo consta de **30 habilidades tecnológicas** ($\vert{}H_p\vert{} = 30$).
   * Las frecuencias de aparición deben seguir la distribución:
     $$P(\text{rank} = r) = \frac{1 / r^s}{\sum_{n=1}^{M} (1 / n^s)}, \quad s \approx 1.1$$
   * Habilidades de alta frecuencia (*core*): `Python`, `SQL`, `Git`, `Linux`, `Docker`.
   * Habilidades de baja frecuencia (*cold start / specialized*): `Snowflake`, `Terraform`, `MLOps`, `Scala`.

2. **Distribución Salarial de Vacantes (Distribución Log-Normal):**
   * El universo consta de **100 vacantes laborales** ($\vert{}T_p\vert{} = 100$).
   * Los salarios de las vacantes $s(t)$ deben muestrearse de una distribución Log-Normal:
     $$s(t) \sim \text{LogNormal}(\mu_{\text{sal}}, \sigma_{\text{sal}})$$
   * Parámetros de referencia (en USD anuales o su equivalente mensualizado):
     * Median global esperada $\tilde{s}_{T_p} \approx \$45,000$ USD/año ($\mu_{\text{sal}} = \ln(45000) \approx 10.71$).
     * Varianza $\sigma_{\text{sal}} = 0.35$ (simula dispersión realista sin valores negativos).
   * **Prima por Habilidad (Premium Bonus):** Cada vacante añade un sesgo positivo en $\mu_{\text{sal}}$ proporcional a la rareza o especialización de las skills requeridas (ej: vacantes con `MLOps` + `LLM` o `Spark` tienen un salario esperado más alto).

3. **Tamaño y Coocurrencia por Vacante:**
   * Cada vacante debe incluir entre **5 y 12 habilidades** ($\vert{}x(t)\vert{} \in [5, 12]$).
   * Las habilidades no deben seleccionarse de forma puramente independiente; deben existir **clusters de coocurrencia semántica** (ej. si una vacante incluye `PyTorch`, la probabilidad de incluir `Python` o `NLP` aumenta).

4. **Embeddings Semánticos Sintéticos ($e_h \in \mathbb{R}^d$):**
   * Se asignará a cada una de las 30 habilidades un vector estático de dimensión $d = 128$.
   * Los vectores deben pertenecer a clusters vectoriales sintéticos pero coherentes (ej. embeddings de `PostgreSQL` y `MongoDB` deben tener mayor similitud coseno entre sí que con `Terraform`).

---

## 2. Estructura de Archivos a Generar en H1

```text
src/
└── mock/
    ├── __init__.py
    ├── generator.py      # Script autónomo con semilla fija (random seed)
    └── mock_data.json    # Artefacto generado (100 vacantes, 30 skills)

```

---

## 3. Estructura del JSON Resultante (`mock_data.json`)

El archivo JSON generado debe cumplir estrictamente con el siguiente esquema:

```json
{
  "metadata": {
    "generated_at": "2026-07-30T00:00:00Z",
    "total_vacancies": 100,
    "total_skills": 30,
    "seed": 42,
    "global_median_salary": 45120.50
  },
  "skills": [
    {
      "id": "python",
      "name": "Python",
      "category": "PROGRAMMING_LANGUAGE",
      "embedding": [0.012, -0.045, "...", 0.118],
      "metadata": { "zipf_rank": 1 }
    }
  ],
  "vacancies": [
    {
      "id": "vac-001",
      "title": "Senior Data Engineer",
      "company": "Tech Corp",
      "salary": {
        "amount": 65000.00,
        "currency": "USD"
      },
      "skill_ids": ["python", "sql", "spark", "docker", "aws", "airflow"],
      "location": "Remote",
      "experience_level": "Senior",
      "posted_date": "2026-07-15T08:00:00Z"
    }
  ]
}

```

---

## 4. Guía de Implementación Paso a Paso (`generator.py`)

### Paso 1: Definir la Lista Máster de 30 Habilidades y Categorías

Crear una estructura con los 30 nombres, IDs (slugs) y sus categorías correspondientes:

* **Lenguajes:** `Python`, `R`, `C++`, `Java`, `Scala`.
* **Bases de Datos:** `PostgreSQL`, `MongoDB`, `Redis`, `Snowflake`.
* **DevOps / Cloud:** `Docker`, `Kubernetes`, `AWS`, `Azure`, `Terraform`, `CI/CD`, `Linux`, `Git`.
* **Data / AI / ML:** `Spark`, `Kafka`, `Airflow`, `TensorFlow`, `PyTorch`, `NLP`, `LLM`, `MLOps`, `Power BI`, `Tableau`.
* **Frameworks:** `FastAPI`, `Django`.

### Paso 2: Generar Embeddings Sintéticos en Clusters

1. Fijar semilla global (`numpy.random.seed(42)` y `random.seed(42)`).
2. Definir centroides de dominio en $\mathbb{R}^{128}$ (Cluster Data, Cluster DevOps, Cluster Web, etc.).
3. Generar el vector $e_h$ de cada habilidad como el centroide de su categoría más un ruido gaussiano leve ($\mathcal{N}(0, 0.1)$), y luego **normalizar a longitud unitaria** ($\|e_h\|_2 = 1$).

### Paso 3: Implementar el Muestreo de Vacantes

1. Calcular las probabilidades de la Ley de Zipf para las 30 skills.
2. Para cada una de las 100 vacantes:
* Muestrear el tamaño del conjunto de habilidades $k \in [5, 12]$.
* Muestrear $k$ habilidades usando las probabilidades Zipfianas y aplicando un sesgo de coocurrencia (aumentar la probabilidad de skills con alta similitud coseno respecto a la primera skill seleccionada).
* Calcular el salario base muestreando de $\text{LogNormal}(10.71, 0.35)$ y multiplicando por un factor de ajuste según las skills seleccionadas.



### Paso 4: Exportación y Validación

1. Instanciar y validar cada objeto contra los modelos Pydantic definidos en `src/domain/` (Hito H0) para asegurar que el JSON generado sea 100% compatible con la capa de dominio.
2. Escribir el resultado formateado en `src/mock/mock_data.json`.

---

## 5. Carga y Deserialización del Dataset

Para permitir el consumo del dataset sintético por parte de los motores de la capa de aplicación (`graph_engine.py`, `simulation.py`), el módulo `generator.py` expone la función pública de deserialización:

```python
def load_mock_data(filepath: str = "src/mock/mock_data.json") -> tuple[list[JobVacancy], list[Skill]]:
    """
    Lee el archivo JSON sintético desde la ruta especificada, deserializa sus secciones 
    'vacancies' y 'skills' utilizando los modelos inmutables de Pydantic v2 de src.domain, 
    y retorna la tupla con las colecciones validadas de objetos de dominio JobVacancy y Skill.
    """
    ...
```

* **Comportamiento Requerido:**
  * Cargar el archivo JSON desde `filepath`.
  * Instanciar y validar cada entrada contra `Skill` (`src.domain.skills.Skill`) y `JobVacancy` (`src.domain.vacancies.JobVacancy`).
  * Elevar excepciones de validación si el esquema no coincide.
  * Retornar `(vacancies, skills)`.

---

## 6. Matriz de Verificación y Criterios de Aceptación (Checklist)

| Criterio | Validación |
| --- | --- |
| **Reproducibilidad** | El script `generator.py` con `seed=42` debe producir **exactamente** el mismo `mock_data.json` en cada ejecución. |
| **Distribución Zipf** | Las skills *top* (`Python`, `SQL`) deben aparecer en $>50\%$ de las vacantes, mientras que skills de nicho (`Snowflake`, `Scala`) en $<10\%$. |
| **Distribución Salarial** | Todos los salarios deben ser $>0$, con una mediana global en el rango $\$40,000 - \$50,000$ USD. |
| **Compatibilidad H0** | El archivo `mock_data.json` y la función `load_mock_data` deben deserializar exitosamente mediante los modelos de `src/domain/` sin lanzar excepciones de validación Pydantic. |

---

## 7. Próximo Paso Operativo

Al concluir este hito, se contará con el dataset sintético oficial y la función de deserialización para alimentar el **Hito H2: Motor Matemático Puro (`src/application/`)**.
