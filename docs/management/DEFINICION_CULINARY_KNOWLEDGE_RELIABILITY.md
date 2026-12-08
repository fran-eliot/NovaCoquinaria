---
id: DOC-CKR-DEFINICION-2026
titulo: Culinary Knowledge Reliability & Intelligence Foundations
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# Culinary Knowledge Reliability & Intelligence Foundations

## Propósito y alcance

Tras la publicación de v1.8.0, orientar la evolución desde aplicaciones consolidadas hacia conocimiento culinario operacional, fiable, trazable y reutilizable. La unidad de análisis es la tarea culinaria, no la calidad global de una ficha ni la cantidad de funcionalidades.

La aprobación provisional de CKR se limita a CKR-01. La selección de una capacidad posterior dependerá de su evidencia y de una decisión independiente.

| Fase | Resultado previsto |
|---|---|
| CKR-01 | Diagnóstico dirigido de utilidad y fiabilidad |
| CKR-02 | Contrato operacional para una capacidad seleccionada |
| CKR-03 | Piloto de conocimiento estructurado y acotado |
| CKR-04 | Capacidad de inteligencia culinaria explicable |
| CKR-05 | Evaluación del valor, errores, abstenciones y mantenimiento |

## CKR-01

- A: fijar contexto, evidencias, muestra y protocolo.
- B: contrastar doce casos de uso en seis ámbitos: cocinar, consultar, disponibilidad, planificar, reutilizar y aprender.
- C: clasificar limitaciones por naturaleza, impacto, riesgo y dependencia.
- D: comparar alternativas y recomendar una única capacidad para CKR-02, o aplazar la elección si la evidencia es insuficiente.

Límites: 15 recetas y 12 documentos culinarios relacionados; muestra dirigida, sin inferencia estadística. Reutilizar auditorías, contratos y pilotos previos; no repetir una auditoría global. No modificar recetas, esquemas, aplicaciones ni introducir motores productivos, backend, RAG o nuevas releases durante CKR-01. Registrar incidencias separadamente.

## Hipótesis de evolución

| Alternativa | Valor potencial | Dependencia o riesgo principal |
|---|---|---|
| A · Culinary Requirements Intelligence | Requisitos, cantidades y opciones útiles para las cinco aplicaciones | Identidades, alcance de condiciones y abstención ante ambigüedad |
| B · Culinary Preparation & Dependency Intelligence | Preparaciones previas y secuencia de trabajo | Dependencias y tiempos no explícitos |
| C · Reusable Culinary Knowledge | Bases, técnicas, patrones y variantes reutilizables | Diferenciar relación documental de equivalencia operacional |
| D · Culinary Evidence & Learning | Conservar experiencia y mejores versiones | Confirmación humana y procedencia |
| E · Semantic Culinary Assistant | Consultas complejas con fuentes | Fiabilidad de recuperación e interpretación; no exigir LLM |

A es una hipótesis inicial, no una decisión. La comparación puntuará cada criterio de 0 a 4 con razones y evidencias: utilidad real 30%, impacto transversal 20%, viabilidad/madurez 15%, fiabilidad alcanzable 15%, mantenimiento 10%, alineación arquitectónica 10%. Resultado ponderado = suma de peso por puntuación / 4; sin evidencia suficiente no se inventará puntuación y se declarará incompleta la comparación. Los empates se resolverán por utilidad y fiabilidad documentadas o se aplazará la decisión.

Condiciones excluyentes: inferencias culinarias presentadas como hechos, pérdida de Markdown canónico, transformación masiva sin valor demostrado, mantenimiento desproporcionado o sustitución injustificada de mejores versiones. Evaluar explícitamente complejidad, riesgos y dependencias, además de puntuaciones.

## Cierre

CKR-01 requiere fuente fijada, muestra justificada, doce casos evaluados (incluidas abstenciones justificadas), hallazgos trazables y clasificados, separación de evidencia técnica y culinaria, comparación de alternativas y decisión motivada con alcance y exclusiones de CKR-02 o aplazamiento explícito. Integridad y workflows satisfactorios no acreditan calidad gastronómica.

El [protocolo CKR-01](./PROTOCOLO_CKR_01_UTILIDAD_FIABILIDAD.md) fija el método. Los resultados B/C y la decisión D se recogerán separadamente. La versión publicada sigue siendo v1.8.0.

## Principios

Markdown es fuente canónica; índices y modelos son derivados. Conservar identificadores literales, rutas, procedencia y contexto. Una mención no significa requisito, disponibilidad ni sustitución; una marca de progreso no acredita elaboración real. Preservar las mejores formulaciones, variantes y observaciones negativas. La inteligencia puede ser determinista y debe poder explicar y abstenerse.
