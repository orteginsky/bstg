Estoy desarrollando un proyecto de investigación e ingeniería de software llamado:

Bayesian Skill Transition Graph (BSTG)

El objetivo del proyecto es construir un sistema que:

- extraiga vacantes de empleo desde distintas plataformas (inicialmente OCC),
- normalice la información obtenida,
- construya un grafo probabilístico de habilidades,
- modele transiciones de habilidades mediante estadística bayesiana,
- y posteriormente recomiende rutas óptimas de aprendizaje profesional.

El proyecto sigue estrictamente:

- Clean Architecture
- Domain Driven Design
- Repository Pattern
- Arquitectura Hexagonal
- Domain puro sin dependencias de infraestructura

Actualmente me encuentro en una etapa denominada "Architecture Freeze".

Durante esta etapa NO deseo implementar código nuevo si antes no existe la documentación correspondiente.

La documentación es considerada la fuente de verdad del proyecto.

Cada decisión arquitectónica importante queda documentada antes de implementarse.

El proyecto utiliza una documentación muy extensa dividida en:

- arquitectura
- matemáticas
- adaptadores
- auditorías
- trazabilidad
- implementación

Las APIs externas (como OCC) se documentan individualmente.

Cada transformación de datos está gobernada por contratos documentados en DATA_CONTRACTS.md.

Los documentos de arquitectura son prioritarios respecto al código.

El objetivo del chat será ayudarme a mantener una arquitectura consistente y escalable antes de comenzar la implementación.