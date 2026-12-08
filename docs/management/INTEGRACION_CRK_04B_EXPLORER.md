---
id: DOC-CRK-04B-INTEGRACION-2026
titulo: CRK-04B — Integración funcional de conocimiento en Explorer
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-04B — Integración funcional en Culinary Explorer

La [evaluación de integración](./EVALUACION_CRK_04B_INTEGRACION_EXPLORER.md) quedó incorporada mediante [#432](https://github.com/fran-eliot/NovaCoquinaria/pull/432) en dc5e65e0c7dccc123b9d23767aa5252ab0246197. Los tres workflows concluyeron en success.

## Capacidad

El modo Recetas conserva filtros, resultados y recorridos existentes y sigue siendo el predeterminado. El modo Conocimiento carga culinary_knowledge.json exclusivamente cuando se activa, valida versiones, commit, huellas de procedencia, identidad, rutas e inventario reconciliado y presenta filtros por título/ID y tipo, 24 resultados por página, detalle y grupos independientes por dirección. Se conserva el estado de búsqueda de Recetas. La ficha enlaza al Markdown publicado (HTML canónico) y muestra evidencia literal, sección, localizador y procedencia sin interpretar relaciones como aplicaciones. No se crean acciones de compra, preparación o planificación nuevas.

tools/build_culinary_knowledge.py reutiliza CRK-03, verifica coincidencia de huella de proyección y del índice con Explorer, correspondencia de recetas y rutas publicables; omite diagnósticos internos del transporte. La representación de 556.461 bytes en el corte dc5e65e contiene 675 activos, 820 ocurrencias y 772 pares dirigidos. Dos reconstrucciones locales fueron idénticas. No se modifica el contrato de catálogo existente. Los assets se versionan por el mecanismo vigente; no se añade infraestructura.

## Validación

- Construcción de site_docs y determinismo local; tres pruebas de transporte (incluidas rutas incompatibles y fuente ausente).
- Validación del cliente sobre datos generados y rechazo de commit, ruta manipulada e índice incompleto.
- Knowledge audit conserva contraste experimental; Culinary Explorer site compara el nuevo artefacto en dos builds y ejecuta recorridos dedicados en Chromium, con subdirectorio, escritorio, 390 px, teclado, filtros, agrupación, fuente original y seis estados de error de carga. El control de publicación comprueba todos los destinos.
- MkDocs y Chromium no están disponibles funcionalmente en el entorno local; sus comprobaciones están pendientes del workflow de la PR. No se declara aceptación pública ni móvil real.

## Límites

El nuevo modo no demuestra uso, equivalencia, experiencia doméstica ni seguridad. La procedencia compartida detecta incompatibilidad, no autentica por sí sola el contenido recibido. La aceptación posterior al merge incluye comprobación HTTP de artefacto y rutas, compatibilidad del portal servido y recorrido dirigido. No se modifica ni amplía el recetario. No se decide release; v1.8.0 permanece vigente.
