---
id: DOC-CRK-04B-ACEPTACION-2026
titulo: CRK-04B — Verificación pública dirigida de Conocimiento
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-04B — Verificación pública dirigida

## Cierre de integración

La [integración CRK-04B](./INTEGRACION_CRK_04B_EXPLORER.md) se fusionó mediante [#433](https://github.com/fran-eliot/NovaCoquinaria/pull/433) en 2a9c5ecf924d3112afa3bb78b0d2ca37680c12d9. Tras corregir la comprobación de deshabilitación (atributo del fieldset y controles reales), finalizaron correctamente [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48131983752), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48131983852) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48131984059). El paso 17 de Explorer (Check integrated CRK knowledge mode) concluyó en success, incluyendo escritorio y 390 px, seis estados de error, carga diferida y preservación de búsqueda. El [despliegue de MkDocs](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48133031092) de main concluyó en success. Un despliegue correcto no demuestra que el CDN sirva ya todos los recursos del mismo snapshot.

## Verificación pública incorporada

El control HTTP existente se amplía con versión de CRK, coincidencia de commit y huella de índice entre catálogos, identidad de recetas, reconciliación de ocurrencias en ambos índices, módulo versionado y tres destinos canónicos fijos (técnica, plantilla, receta). No sigue rutas arbitrarias del catálogo. Se conserva el cotejo con el commit que disparó el despliegue y el intervalo acotado de reintentos. La primera consulta HTTP local durante la publicación devolvió discrepancia de commit catálogo/manifest; no se acepta como éxito.

El recorrido Chromium público en contexto desechable incluye acceso por modo Conocimiento, ausencia de descarga antes de activar, búsqueda de PLA-0213, evidencia de dirección real, navegación a REC-0158, retorno a Recetas conservando el filtro y flujo existente hacia Assistant y Planner. No crea datos persistentes. Se ejecuta en el workflow público y no sustituye aceptación visual de dispositivo real.

## Aceptación dirigida pendiente

| Caso | Tarea | Criterio |
|---|---|---|
| CRK-PUB-01 | Abrir Explorer en escritorio y Android | Recetas predeterminado; acceso a Conocimiento visible y comprensible |
| CRK-PUB-02 | Buscar «salsa teriyaki» en Conocimiento | Plantilla PLA-0012; caballa y salmón como referencias entrantes; evidencia desplegable |
| CRK-PUB-03 | Buscar PLA-0213 y navegar al arroz de calabaza | Direcciones independientes; fuente original accesible |
| CRK-PUB-04 | Cambiar a Recetas | Filtros y resultados anteriores conservados; no desbordamiento ni controles superpuestos |

Los casos son de consulta, no requieren preparación de recetas, almacenamiento personal, compras ni planificación real. Estado de aceptación visual manual: NE hasta disponer de observación. No publicar release por la mera ejecución de CI. v1.8.0 permanece vigente.

## Observación manual comunicada (08-12-2026)

El propietario comunica resultados satisfactorios para CRK-PUB-01, 02 y 04, sin desglose por dispositivo. CRK-PUB-03 queda pendiente: no localizó PLA-0213 ni el arroz mediante «arroz de calabaza». La captura de la evidencia de teriyaki muestra el enlace Markdown literal. No se acredita todavía aceptación completa.

La búsqueda se ajusta para combinar palabras del título o identificador, aunque no sean contiguas, y restablecer un filtro incompatible al introducir un identificador completo existente. Si una búsqueda sin resultados tiene filtro activo, se recuerda la opción Todos. La evidencia presenta un enlace al destino canónico validado y conserva el fragmento original en un desplegable separado, sin interpretar HTML ni rutas arbitrarias del fragmento. Se mantiene la procedencia y la dirección de cada ocurrencia. Repetir los casos afectados tras el despliegue.


## Confirmación posterior a la corrección (08-12-2026)

La [PR #435](https://github.com/fran-eliot/NovaCoquinaria/pull/435) quedó fusionada en 39c77a7a3a67a75389e8c20741d56181998fabe8; los tres workflows de PR y el [despliegue público](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48141322099) concluyeron correctamente. El propietario confirma las comprobaciones pendientes de búsqueda y presentación; los cuatro casos CRK-PUB quedan aceptados según comunicación directa, sin desglose por dispositivo ni certificación culinaria.

Como refinamiento final de navegación se añade un enlace canónico al documento de origen de cada ocurrencia, distinto del enlace al destino. La ruta Markdown exacta se conserva junto al fragmento original. La mejora queda pendiente de verificación del nuevo commit y despliegue; no modifica el índice ni la evidencia.
