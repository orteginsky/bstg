# Instrucciones para actualizar la documentación de los hitos

## Corrección H0 — Diseño del Dominio (`H0_DOMAIN_DESIGN.md`)

### Objetivo

Eliminar la inconsistencia en la representación del estado **Cold Start**.

### Cambios requeridos

1. Revisar toda la documentación del hito H0.
2. Eliminar cualquier referencia al tipo `ColdStartFlag` como `Enum`.
3. Unificar la representación utilizando exclusivamente:

```python
cold_start: bool
```

4. Actualizar todos los ejemplos, diagramas y tablas donde aparezca `ColdStartFlag`.
5. Asegurar que todos los modelos que representen una arista (`SkillEdge`) utilicen únicamente el atributo:

```python
cold_start: bool
```

No debe existir ninguna referencia restante al enum.

---

## Corrección H1 — Dataset Sintético (`H1_SYNTHETIC_DATASET.md`)

### Objetivo

Documentar completamente el ciclo de vida del dataset sintético.

### Cambios requeridos

Agregar una nueva sección titulada:

> **Carga y Deserialización del Dataset**

Esta sección debe especificar formalmente la existencia de una función pública:

```python
load_mock_data(filepath: str) -> tuple[list[JobVacancy], list[Skill]]
```

La documentación debe indicar que dicha función:

* lee `mock_data.json`,
* valida los datos mediante Pydantic,
* construye objetos de dominio,
* devuelve las colecciones de `JobVacancy` y `Skill`.

No implementar código.

Solo documentar el contrato de la función.

---

## Corrección H2 — Motor Matemático (`H2_MATHEMATICAL_ENGINE.md`)

### Corrección 1

Agregar la especificación formal de la función pura:

```python
calculate_p_conditional()
```

Debe documentarse que implementa exactamente:

[
P(h_B|h_A)=
\frac{|f(h_A)\cap f(h_B)|}
{|f(h_A)|}
]

Debe indicarse explícitamente que:

* retorna `0.0` cuando el denominador es cero,
* no aplica suavizado,
* representa únicamente la probabilidad empírica.

---

### Corrección 2

Actualizar la documentación de la función:

```python
calculate_sigma_hat_squared()
```

Debe documentarse explícitamente el comportamiento para:

```text
|E| = 0
```

La documentación debe dejar perfectamente definido cuál es el comportamiento esperado en ausencia total de evidencia.

Debe evitarse dejar este caso implícito.

(No modificar la ecuación del DSM sin una decisión metodológica explícita; únicamente documentar el comportamiento esperado.)

---

## Corrección H3 — Constructor del Grafo (`H3_GRAPH_ENGINE.md`)

### Objetivo

Sincronizar la firma pública con el DSM y H2.

### Cambios requeridos

Actualizar la firma documentada de:

```python
build_skill_graph(...)
```

incluyendo explícitamente todos los hiperparámetros utilizados por el motor matemático.

Entre ellos:

* k
* kv
* epsilon
* gamma
* alpha
* beta
* k0
* kc
* mu_sigma
* tau_threshold

La documentación debe indicar claramente que el constructor del grafo únicamente orquesta llamadas al motor matemático y no implementa lógica estadística propia.

---

## Corrección H4 — Optimizador (`H4_PATH_OPTIMIZER.md`)

### Corrección 1

Actualizar toda la documentación para que la función pública:

```python
get_next_best_steps(...)
```

reciba explícitamente:

```python
graph: SkillGraph
```

como primer argumento.

Todos los ejemplos del documento deben utilizar esa firma.

---

### Corrección 2

Agregar un nuevo Value Object.

Debe documentarse un modelo denominado:

```python
NextBestStepResult
```

La documentación debe describir todos los campos que devuelve una recomendación inmediata.

Debe distinguirse claramente de:

```python
LearningPathResult
```

ya que ambos representan conceptos diferentes.

No reutilizar el mismo modelo para ambos casos.

---

## Corrección H5 — Validación Estadística (`H5_STATISTICAL_VALIDATION.md`)

### Objetivo

Restaurar la trazabilidad completa respecto al DSM.

### Cambios requeridos

Actualizar el Experimento 1.

Actualmente solo considera:

* gamma

Debe ampliarse para incluir análisis de sensibilidad sobre todos los hiperparámetros definidos en el DSM.

Como mínimo:

* alpha
* beta
* gamma
* k0
* tau_threshold

La documentación debe indicar que el objetivo es analizar el efecto de dichos parámetros sobre:

* densidad del grafo,
* número de aristas,
* diámetro,
* distribución de pesos,
* estabilidad del ranking.

No es necesario definir todavía el procedimiento experimental detallado.

Solo ampliar el alcance metodológico.

---

# Corrección transversal (todos los hitos)

Revisar la coherencia documental entre:

* DSM
* README
* AGENTS
* H0
* H1
* H2
* H3
* H4
* H5

Verificar que:

* todas las funciones públicas poseen exactamente la misma firma en todos los documentos;
* todos los hiperparámetros aparecen con el mismo nombre;
* todos los Value Objects poseen exactamente los mismos atributos;
* ningún documento referencia funciones inexistentes;
* ningún ejemplo utiliza APIs distintas a las documentadas;
* toda referencia al modelo matemático coincide con el DSM, que debe mantenerse como única fuente de verdad.

