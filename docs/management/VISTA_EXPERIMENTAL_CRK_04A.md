---
id: DOC-CRK-04A-VISTA-2026
titulo: CRK-04A — Vista experimental de conocimiento culinario
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-04A — Vista experimental local

## Corte

El [piloto CRK-03](./PILOTO_CRK_03_CONSULTA_BIDIRECCIONAL.md) quedó integrado mediante [#430](https://github.com/fran-eliot/NovaCoquinaria/pull/430) en 37f89d6e935259b31dbf9e634fc63c49e789a2ac; [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48126168333), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48126167736) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48126167602) concluyeron en success.

## Presentación

Vista independiente de solo lectura y sin servidor: catálogo de 675 documentos, filtro de título/ID (texto no implica identidad), filtro por tipo, fichas enlazadas, grupos de entrada y salida independientes, conteos de documentos/enlaces y evidencia desplegable. La fuente original completa conserva Markdown, versión, ruta, snapshot y huella. La generación reconstruye CRK-03 desde Git y verifica bytes de cada ficha. No se reutiliza directorio no vacío para evitar archivos obsoletos. No observa modificaciones no confirmadas ni cambios posteriores: regenerar desde el snapshot deseado.

Generar con `python tools/experiment_crk04a_view.py --output /tmp/crk04a` (directorio nuevo o vacío fuera del repositorio), abrir index.html. No se incorpora ninguna de las 676 páginas generadas al portal, ni se cambian recetas o aplicaciones. No se requieren conexiones externas.

## Tareas dirigidas y criterios

| Tarea | Resultado esperado |
|---|---|
| Localizar técnicas y plantillas | Catálogo 675; filtros 52 técnicas y 33 plantillas |
| Explorar patrón de arroz | PLA-0213 sin entradas, con REC-0158/REC-0252 en salidas; navegación a receta conserva sentido sin fabricar reciprocidad |
| Distinguir curris de título similar | REC-0023 y REC-0071 visibles como IDs independientes |
| Explorar salsa teriyaki | Dos recetas entrantes, tres enlaces; evidencia por ocurrencia |
| Consultar ausencia | Búsqueda sin coincidencia y PLA-0014 sin enlaces en ambas direcciones; no afirmar ausencia de uso |
| Acceso a evidencia y original | Controles nativos desplegables, teclado y ancho de 390 px sin desbordamiento |

La generación local produjo 676 páginas (catálogo más 675 activos), con 820 ocurrencias dirigidas. Los tres nuevos controles unitarios verificaron catálogo, escape del original y rechazo de huella incompatible. El contraste Chromium utiliza el snapshot fijo de CRK-01 y está incorporado al workflow Explorer, pendiente de ejecución en la PR; no se dispone de binario Chromium funcional localmente. La evaluación es técnica, no aceptación humana ni prueba de cocina.

## Disposición

La posibilidad de integrar una consulta semejante en Explorer se evaluará después del contraste; mantener una interfaz compacta, sin duplicar la navegación actual ni crear una sexta aplicación. No se autoriza integración pública, modificación de recetas, expansión de ontología, inferencias de aplicación ni una nueva release. v1.8.0 permanece vigente.
