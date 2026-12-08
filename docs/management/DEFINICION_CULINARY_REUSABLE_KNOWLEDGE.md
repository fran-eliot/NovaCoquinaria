---
id: DOC-CRK-DEFINICION-2026
titulo: Culinary Reusable Knowledge — Definición estratégica
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# Culinary Reusable Knowledge (CRK)

## Decisión de partida

La [evaluación CKR-04A](./RESULTADOS_CKR_04A_COSTE_EDITORIAL.md) quedó integrada mediante [#426](https://github.com/fran-eliot/NovaCoquinaria/pull/426) en 5ac72df1d07869f1219c2a5cf47a904feb6ca145. Los tres workflows concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48119389454), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48119389328) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48119389592). El prototipo CKR se conserva localmente: utilidad documental favorable, coste humano no demostrado, sin autorización de CKR-04B ni extensión de anotaciones. CRK desarrolla la alternativa C de la [decisión CKR-01D](./DECISION_ESTRATEGICA_POST_CKR_01.md), no una sustitución de sus contratos.

## Propósito

Consultar conocimiento transversal ya documentado: qué técnica o plantilla existe, qué recetas la referencian, dónde y con qué finalidad explícita; comprender ejemplos y límites de aplicación sin tener que buscar manualmente entre cientos de fichas. La unidad de reutilización es el documento canónico de técnica o plantilla, no una copia extraída del texto de cada receta. La experiencia doméstica solo se atribuye cuando la fuente la declara inequívocamente y con su alcance.

## Base real y brechas

Inventario reproducido sobre el snapshot 5ac72df1d07869f1219c2a5cf47a904feb6ca145 mediante build_projection: 590 recetas; destinos existentes con Front Matter tipo tecnica en 00_Bases/03_Tecnicas y tipo plantilla en 12_Plantillas. Contar referencias resueltas cuyo resolved_path coincide con un destino; pares únicos receta-destino y recetas distintas por dominio, sin sumar las dos poblaciones.

| Dominio | Fichas | Destinos referenciados | Recetas con referencia | Ocurrencias de enlace | Pares únicos |
|---|---:|---:|---:|---:|---:|
| Técnicas | 52 | 51 | 504 | 599 | 577 |
| Plantillas | 33 | 20 | 70 | 108 | 82 |

Ejemplos de ocurrencias: cocinar pescado y marisco 51, cocer legumbres 42, asar en horno 33; salsa china base 16, salteado asiático 14, pasta con salsa 13 y guiso de legumbres 13. No son recuentos de aplicación, calidad o experiencia. Un destino no referenciado desde recetas puede estar conectado desde otros documentos.

| Componente existente | Reutilización y límite |
|---|---|
| [Especificación de relaciones](../specifications/knowledge/ESPECIFICACION_DE_RELACIONES.md) y [grafo](../specifications/knowledge/ESPECIFICACION_DEL_KNOWLEDGE_GRAPH.md) | Arquitectura conceptual; tools/graph.py materializa enlaces documentales, no prueba predicados culinarios. No crear otra ontología. |
| [Contrato de índice](../specifications/knowledge/CONTRATO_DEL_INDICE_DE_CONOCIMIENTO.md) | Registros con referencias, ruta, ID, localizador y fuente; consulta actual orientada a recetas e ingredientes. Reutilizar proyección y construir una vista inversa solo si aporta valor. |
| tools/extract_recipe_details.py | extract_references conserva destino, estado, etiqueta y líneas. No determina si el enlace implica uso, consulta o mera relación. |
| Recipe Assistant | build_recipe_assistant.py ya ofrece referencias directas a técnicas por ruta; no sustituir ese bloque ni duplicarlo. |
| [Índice de navegación](./INDICE_NAVEGACION_CONOCIMIENTO.md) | Entrada temática y navegación Markdown existentes; complementar, no duplicar directorios ni crear páginas canónicas paralelas. |

## Opciones y prioridad

| Capacidad | Valor previsto | Complejidad | Riesgo principal | Prioridad |
|---|---|---|---|---|
| Consulta directa e inversa con contexto verificable | Alto | Baja-media | Confundir enlace con aplicación | 1 |
| Comparación de aplicaciones y variantes con evidencia | Alto | Media | Generalizar proporciones o métodos | 2, condicionada |
| Formular patrones compartidos nuevos | Medio-alto | Alta | Duplicar plantillas, mantenimiento manual | Diferida |
| Asistente generativo o recomendaciones de sustitución | Incierto | Alta | Inferencias no fundamentadas | Fuera de alcance |

El primer incremento prueba si consultar desde técnica/plantilla hacia recetas aporta información que no ofrece la navegación directa de Assistant. Un índice inverso reconstruible puede evitar anotación masiva. La comparación semántica posterior quedaría limitada a pasajes explícitos, no a equivalencias inferidas.

## CRK-01 — Contraste documental acotado (propuesta)

Cuatro familias, máximo doce recetas existentes, al menos dos referencias verificables por familia si existen, y cuatro negativos dirigidos. No es una nueva auditoría global; usar inventario anterior para seleccionar casos y fijar muestra exacta y expectativas antes del contraste. Familias:

- Técnica de cocción de legumbres (TEC-0009) y plantilla de guiso de legumbres (PLA-0005).
- Técnica de cocinar curry (TEC-0004) y plantilla curry base (PLA-0002).
- Técnica de controlar arroz meloso y caldoso (TEC-0030) y plantilla arroz meloso o caldoso base.
- Plantilla salsa teriyaki base (PLA-0012), con contraste entre referencia explícita y aplicación no demostrada.

Tareas: localizar el documento canónico; recuperar recetas que lo referencian y localizar cada enlace en su contexto; distinguir enlace de consulta, uso descrito en ingredientes/elaboración y mera relación; comparar dos ejemplos sin extrapolar dosis, tiempos, seguridad ni equivalencia. Confirmar identidad por ID y ruta, versión/commit, huellas y líneas de origen y destino. Separar ausencia de enlace de ausencia de uso; los cuatro negativos deben incluir enlace en Relaciones sin afirmación de uso, identidad no resuelta, referencia sin dosis y técnica mencionada sin enlace verificable.

Entregable: matriz de necesidades y expectativas fijadas, muestra de registros, contraste con lectura directa y navegación actual, brechas, decisión de viabilidad. Criterios de salida: cuatro familias con al menos un resultado útil y verificable; cero falsos usos o equivalencias; cuatro negativos con abstención correcta; distinguir cobertura de enlaces de cobertura semántica; identificar una mejora concreta de navegación antes de proponer código. Si alguna familia no aporta evidencia suficiente, documentar el fallo, no sustituirla después de ver resultados.

## Evolución condicionada

- CRK-02: contrato mínimo de consulta inversa y contexto, con reconstrucción determinista, procedencia y abstención; sin anotaciones por defecto. Solo si CRK-01 confirma mejora.
- CRK-03: prototipo local de solo lectura y validación reservada; desacoplar de interfaz, no publicar.
- CRK-04: valorar integración en Explorer como consumidor inicial, enlace desde Assistant si aporta valor. Aprobación independiente después de evaluar utilidad, mantenimiento y accesibilidad. No crear una sexta aplicación.

No se autorizan automatización de equivalencias, recomendación de sustituciones, planificación automática, expansión de recetas, incorporación masiva de metadatos ni una nueva release. Cada incremento tiene una puerta de salida: si no mejora la navegación existente o exige anotaciones masivas, detener y preservar lo obtenido. Markdown permanece canónico; una vista derivada no certifica cocinabilidad, seguridad ni pruebas domésticas.
