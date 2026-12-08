---
id: DOC-EVALUACION-RELEASE-CRK-2026
titulo: Evaluación de preparación de release tras CRK-04B
tipo: gestion
version: 0.1.0
estado: evaluacion-condicionada
ultima_revision: 2026-12-08
---

# Evaluación de preparación de release tras CRK-04B

## Corte y alcance

Corte funcional: main, merge [#436](https://github.com/fran-eliot/NovaCoquinaria/pull/436), `1e165ed60103eb27d2b6ff23d55ac5bc142cba08`. Comparación local de tags: v1.8.0 es el tag de versión más alto disponible, con 53 commits y 51 archivos modificados entre v1.8.0 y el corte. No hay cambios en los módulos de recetas. La última release confirmada por el propietario es v1.8.0; la enumeración exhaustiva de fichas de GitHub Releases no está acreditada.

## Resultado de la etapa

| Capacidad | Estado y evidencia |
|---|---|
| Fiabilidad culinaria CKR-01 | Diagnóstico documental de 15 recetas, 12 documentos y 12 casos; no extrapolable al corpus |
| Inteligencia de requisitos CKR-02–04A | Contrato y prototipo local con abstención; beneficio diferencial acotado y coste editorial humano no evaluado; no integrado |
| Conocimiento reutilizable CRK-01–03 | Contrato de identidad y dirección; 675 activos, 820 ocurrencias, 772 pares dirigidos en el corte del piloto |
| CRK-04A/B | Modo Conocimiento integrado con carga diferida, consultas directas e inversas, procedencia, enlaces de origen y destino y conservación de filtros |
| Aceptación dirigida | Cuatro casos comunicados como satisfactorios tras correcciones de #435; nuevo refinamiento de origen #436 validado por CI de PR; no certificación culinaria ni auditoría integral |

Fuentes: [diagnóstico CKR](./DIAGNOSTICO_CKR_01_UTILIDAD_FIABILIDAD.md), [coste editorial](./RESULTADOS_CKR_04A_COSTE_EDITORIAL.md), [piloto CRK](./PILOTO_CRK_03_CONSULTA_BIDIRECCIONAL.md) y [aceptación pública](./ACEPTACION_PUBLICA_CRK_04B.md).

## Preparación

| Evidencia | Resultado al corte |
|---|---|
| Integridad PR #436 | [Success](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48146726060) |
| Auditoría PR #436 | [Success](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48146726018) |
| Explorer PR #436 | [Success](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48146725984) |
| Despliegue del corte | [Success](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48147600938) |
| Coherencia HTTP y navegador público del corte | Pendiente de comprobación posterior al despliegue |

## Decisión recomendada

Recomendar una versión menor **v1.9.0 — Culinary Knowledge Explorer**, condicionada a comprobar la publicación del candidato y a la decisión expresa del propietario. La capacidad nueva es una consulta documental utilizable en el portal, no un motor de inferencia culinaria ni una certificación de recetas. No se justifica una versión mayor: no se sustituye la arquitectura Markdown ni se altera la compatibilidad de las cinco aplicaciones.

Conservar la deuda semántica y editorial explícita: cobertura de referencias limitada a recetas, técnicas y plantillas; relación documental distinta de uso demostrado; coste humano de anotaciones CKR no determinado; aceptación manual acotada. Evitar extender el índice indiscriminadamente o comprometer nuevas funciones antes de valorar su utilidad. Tras la consolidación, revisar la estrategia de evolución y seleccionar una sola capacidad de impacto con criterios de éxito verificables.

La evaluación no constituye autorización de publicación.
