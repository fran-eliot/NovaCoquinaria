---
id: DOC-CRK-04B-EVALUACION-2026
titulo: CRK-04B — Evaluación y alcance de integración en Culinary Explorer
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-04B — Evaluación de integración en Culinary Explorer

## Cierre técnico de CRK-04A

La [vista experimental](./VISTA_EXPERIMENTAL_CRK_04A.md) se integró mediante [#431](https://github.com/fran-eliot/NovaCoquinaria/pull/431) en 376d1edf9de9d6d36acc25c942a5659dfa68f6ad. Los tres workflows concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48127955553), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48127955815) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48127956021). El paso 16, Check CRK-04A local knowledge view, concluyó en success; valida filtros, direcciones, títulos próximos, estados vacíos, evidencia y teclado a 390 px. 182 pruebas unitarias locales, 676 páginas generadas y enlaces locales resueltos. No equivale a aceptación humana, visual móvil real ni certificación de accesibilidad.

La capacidad resuelve las necesidades documentales de las cuatro familias CRK-01 sin anotaciones nuevas. Los datos se reconstruyen, no se mantienen individualmente por receta. No hay prueba de ahorro humano cuantificado, pero a diferencia de CKR no depende de crear o actualizar anotaciones manuales de requisitos. Persisten riesgos de presentación, semántica y disponibilidad del artefacto.

## Alternativas

| Opción | Utilidad | Complejidad | Riesgo | Decisión |
|---|---|---|---|---|
| Modo Conocimiento dentro de Explorer, carga diferida | Alta: punto de entrada existente, navegación bidireccional | Media | Estado y foco, tamaño, compatibilidad de datos | Recomendada |
| Mezclar recetas y documentos en resultados habituales | Media-alta | Alta | Rompe expectativas de filtros de ingredientes y flujos existentes | Diferida |
| Sexta aplicación independiente o 676 páginas estáticas | Media | Media-alta | Duplica navegación y fuentes, más mantenimiento | Descartada |
| Solo enlaces desde Recipe Assistant | Media | Baja | No permite descubrir conocimiento desde técnica/plantilla | Complemento futuro, no inicial |

Recomendación: dos modos claramente identificados en el mismo Explorer, Recetas (predeterminado, comportamiento conservado) y Conocimiento. El segundo presenta catálogo, filtros y ficha contextual sin copiar Markdown íntegro. La fuente canónica publicada sigue accesible. No incorporar un nuevo backend ni modificar semántica de compras, despensa, planificación o preparación.

## Evaluación de arquitectura y transporte

En snapshot 376d1edf9de9d6d36acc25c942a5659dfa68f6ad se reconstruyó CRK-03: 590 recetas, 52 técnicas, 33 plantillas, 820 ocurrencias y 772 pares dirigidos. Serialización JSON compacta UTF-8 sin espacios y con claves ordenadas: 992.235 bytes de vista completa; 515.236 bytes al excluir únicamente diagnósticos internos. Medición de tamaño sin compresión, no transferencia real ni rendimiento de navegador. La vista local no debe convertirse directamente en 676 páginas del portal.

- tools/build_site_docs.py ya construye proyección, índice, catálogo y Assistant; reutilizar el mismo snapshot e idealmente los bytes de proyección ya calculados, evitando una segunda fuente de verdad. Si se refactoriza CRK-03 para consumirlos, mantener su verificación contra el snapshot.
- Generar un artefacto derivado separado (nombre candidato culinary_knowledge.json), con versión, commit, huellas de proyección e índice, catálogo de descriptores, ocurrencias e índices. Excluir diagnósticos internos de transporte pero verificarlos en auditoría. Validar todas las rutas de publicación y correspondencia receta-ID/ruta con culinary_explorer.json.
- No modificar el esquema de culinary_explorer.json ni el contrato de las otras aplicaciones. El módulo CRK debe cargar el artefacto exclusivamente al activar Conocimiento. Verificar versión, commit e index_sha256 contra el catálogo cargado; rechazar datos mixtos, malformados o incompatibles de forma visible y permitir volver a Recetas. No presentar resultado parcial como completo. La huella identifica procedencia, no autentica por sí sola el contenido recibido.
- Generación determinista; presupuesto inicial orientativo de 650.000 bytes sin compresión para corte actual y cero peticiones CRK al iniciar Recetas. Si crece, medir y justificar, no truncar evidencia ni ocultar nodos sin enlaces.
- Reutilizar version_application_assets para módulo y CSS nuevos; respetar subdirectorio de publicación y rutas relativas codificadas, evitando dependencias externas. En DOM, construir nodos con textContent y atributos de enlace validados; no insertar Markdown como HTML sin tratamiento.

## CRK-04B — Incremento funcional propuesto

Un único modo adicional, sin sexta aplicación. Filtros título/ID y tipo (recetas, técnicas, plantillas), resultados paginados o acotados con conteo total, selección por ID literal. Ficha con título, tipo, ID, versión, enlaces a fuente canónica y dos grupos separados con conteo, evidencia desplegable y enlaces a otros documentos. Mantener títulos próximos como identidades distintas. Si una receta se selecciona, enlazar a su ficha original; no duplicar acciones Preparar/Planificar ni crear transferencias nuevas en este incremento. La navegación del modo Recetas permanece intacta. No mostrar huellas completas en tarjetas; disponer de procedencia en detalle. Advertencia explícita de que referencias no acreditan aplicación, equivalencia ni experiencia.

Estados de interfaz: carga, fallo de red, incompatibilidad/invalidación, búsqueda sin coincidencias, documento sin enlaces, resultados parciales por filtro (no por datos truncados). Permitida navegación por teclado, foco coherente al cambiar modo o seleccionar ficha, encabezados, etiquetas y avisos accesibles. A 390 px sin desbordamiento horizontal, controles de tamaño suficiente y sin depender de color. En caso de fallo CRK, Recetas y sus filtros siguen operativos y no se solicita Pantry/Shopping/Planner.

## Puertas de aceptación

| Grupo | Evidencia requerida |
|---|---|
| Construcción | Dos artefactos idénticos desde snapshot, inventario reconciliado, rutas válidas, huellas y versiones compatibles, comprobación en sitio construido y despliegue. |
| Regresión | Todos los recorridos existentes de Explorer, Assistant, Pantry, Shopping y Planner; flujo integrado y accesibilidad dirigidos. |
| Aislamiento | Inicio Recetas sin descarga CRK; fallo de fetch/JSON/versión/commit no bloquea Recetas; activo seleccionado no altera filtros de receta. |
| Conocimiento | 675 activos en corte conocido, filtros por tipo, búsqueda sin coincidencia, IDs similares, fuente original, PLA-0213 con direcciones independientes, PLA-0012 dos recetas/tres entradas y PLA-0014 vacío. |
| Seguridad y contexto | No inyectar HTML, no salir del sitio mediante ruta manipulada, no mostrar enlaces no válidos ni convertir referencias en usos. |
| Interfaz | Chromium escritorio y 390 px, teclado, foco, avisos y navegación bajo subdirectorio. |
| Posterior al despliegue | Verificación HTTP de artefacto y rutas, compatibilidad con catálogo servido, recorrido público dirigido; aceptación visual de escritorio y Android si se dispone. |

CRK-04B puede prepararse en una PR temática tras aprobación; si la integración requiere cambios incompatibles en otros consumidores, dividir y reevaluar. No publicar una nueva release por esta definición. La siguiente gran decisión de release debe esperar resultados funcionales y aceptación. No ampliar recetario ni anotar manualmente relaciones.
