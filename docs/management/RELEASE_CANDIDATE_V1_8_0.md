---
id: DOC-RELEASE-CANDIDATE-180-2026
titulo: Candidata de publicación v1.8.0 — NovaCoquinaria
tipo: gestion
version: 0.1.0
estado: borrador-no-publicado
ultima_revision: 2026-12-07
---

# Candidata v1.8.0 — Culinary Quality & Recipe Assistant

> **BORRADOR DE RELEASE — NO PUBLICADA.** La etiqueta, la versión definitiva y el commit de publicación no están autorizados. Estas notas no acreditan que `v1.8.0` exista en GitHub Releases.

## Resumen propuesto para GitHub Releases

NovaCoquinaria amplía la utilidad práctica del conocimiento culinario con una revisión editorial dirigida y un Recipe Assistant consolidado para acompañar la preparación de una receta, sin sustituir el Markdown canónico ni afirmar resultados culinarios que no se han probado.

**Principales mejoras incluidas en la candidata:**

- **Recipe Assistant más práctico:** seguimiento de ingredientes y pasos con barras de progreso, selección de pasos, filtros de pendientes, acciones de completar/continuar y reinicios selectivos.
- **Observaciones personales exportables:** notas sobre elaboraciones declaradas, diferencias, preferencias y propuestas; copia y descarga de Markdown, con aviso del navegador ante cambios sin exportar.
- **Navegación más cuidada:** confirmaciones integradas para acciones habituales, controles con foco de teclado, tarjetas del Explorador con acciones separadas y enlaces legibles a fichas de ingredientes.
- **Mejora editorial basada en muestras:** revisión de suficiencia práctica, calidad de indicaciones culinarias y señales editoriales; incorpora cambios selectivos de recetas, sin confundir revisión con preparación real.
- **Verificación reproducible:** recorridos Chromium ampliados, pruebas de integración entre aplicaciones y comprobación HTTP tras el despliegue.

**Alcance y límites:** las cinco aplicaciones mantienen su carácter estático y la separación de datos personales en el navegador; no se añade backend ni sincronización entre dispositivos. Las recomendaciones, cantidades y tiempos siguen siendo orientativos y requieren criterio culinario. El corpus consultable se ha observado con 590 recetas; las revisiones selectivas no equivalen a certificar su calidad integral.

## Evidencia del corte de preparación

- Última release documentada en gestión: `v1.7.0`, publicada el **22-11-2026**; el tag apunta a `86e778e8cd9ee8a46fa34fdebc1b8bdb336e114f`.
- Corte funcional analizado: `main` en `16a91fc031ab5df68f7ef7b44b2e0022840c0064` (merge de [#412](https://github.com/fran-eliot/NovaCoquinaria/pull/412)). Diferencia respecto del tag: **391 commits, 172 archivos cambiados**. Es una medición del corte, no del commit futuro de la release.
- [#413](https://github.com/fran-eliot/NovaCoquinaria/pull/413) está fusionada: aceptación dirigida favorable y kit de continuidad 3.4.0; Knowledge integrity, Knowledge audit y Culinary Explorer site en `success` para su head de PR.
- [Protocolo de aceptación de Recipe Assistant](./PROTOCOLO_ACEPTACION_MANUAL_RECIPE_ASSISTANT.md): 18/18 casos de escritorio, 6/6 recorridos comunicados en Android y 2/2 verificaciones visuales finales. Son resultados manuales comunicados, sin ficha completa de versiones y capturas.
- [Evaluación de preparación](./EVALUACION_RELEASE_POST_ACEPTACION_RECIPE_ASSISTANT.md): propuesta de versión menor condicional. No se ha enumerado la lista completa de Releases/Tags.

## Checklist de publicación

| Comprobación | Estado | Evidencia necesaria |
|---|---|---|
| Confirmación de última release real y disponibilidad de `v1.8.0` | Pendiente | Listado actual de GitHub Releases y Tags |
| Revisión y fusión de la PR de preparación documental | Pendiente | Merge y tres workflows satisfactorios |
| SHA final de `main` y pruebas de la versión candidata | Pendiente | Commit exacto y pipelines correspondientes |
| Correspondencia del sitio público con el SHA candidato | Pendiente | Resultado del workflow `Culinary Post-Deploy HTTP Assurance` asociado al despliegue |
| Aceptación dirigida y corrección de incidencias UX | Favorable, con limitaciones de trazabilidad | Protocolo manual y cierre de #412 |
| Redacción definitiva del changelog y notas de release | Borrador preparado | Ajustar una vez fijado el commit |
| Aprobación expresa del propietario para etiqueta y publicación | **No autorizada** | Decisión explícita, separada del merge |

**Puerta final: NO PUBLICAR** hasta completar las pendientes. No crear tag `v1.8.0`, ni presentar estas notas como release oficial, ni trasladarlas a la sección histórica de `RELEASES.md` antes de la publicación real.

## Trabajo posterior

Conservar la separación entre la preparación del producto y la evidencia culinaria. Las futuras mejoras deben partir de utilidad observada o deuda editorial justificada, evitando multiplicar controles sin valor probado.

## Verificación posterior a la fusión de #414 — 07-12-2026

**Corte actual de integración:** `ac43c8c2724211613c43df9ac001eef5dc149035` (merge de [#414](https://github.com/fran-eliot/NovaCoquinaria/pull/414)). La comparación `ac43c8c2...main` confirmó `identical`, con **0 commits por delante y 0 por detrás** en el momento de la consulta. Este corte sustituye al SHA de #412 como referencia de preparación, sin convertirlo en una etiqueta publicada.

**Checks de la PR #414:** los tres workflows **Knowledge integrity**, **Knowledge audit** y **Culinary Explorer site** finalizaron en `success` sobre el commit de su rama `3d5050226088d22ed18ffd4656c78e3cac026e38`. No se recuperaron ejecuciones asociadas directamente al SHA de merge; el éxito de PR no demuestra por sí solo la finalización de la verificación posdespliegue.

**Evolución desde la última versión documentada:** `v1.7.0...main` arroja **399 commits por delante y 0 por detrás** en este corte; la referencia `v1.7.0` existe sobre `86e778e8cd9ee8a46fa34fdebc1b8bdb336e114f`.

**Versión candidata:** la referencia exacta `v1.8.0` devuelve `404 Not Found` al intentar comparar con `main`, de modo que **no existe como ref resoluble en la consulta realizada**. Esto no sustituye la revisión completa de GitHub Releases y Tags ni descarta denominaciones/versiones diferentes que puedan haberse publicado.

**Bloqueo de verificación pública:** la consulta a GitHub Releases, al listado de Tags y al manifiesto HTTP público del asistente no estuvo disponible desde el entorno de verificación. Por tanto, **no puede certificarse todavía** cuál es la release más reciente del sitio ni que el despliegue actual corresponda exactamente a `ac43c8c2`. Se mantiene pendiente comprobar el resultado del workflow `Culinary Post-Deploy HTTP Assurance` correspondiente al SHA final.

### Estado actualizado de las puertas

| Puerta | Resultado |
|---|---|
| PR documental #414 fusionada y CI en verde | **Confirmado** |
| `main` sin diferencias respecto de merge #414 | **Confirmado al corte** |
| Tag `v1.7.0` existente | **Confirmado** |
| Ref `v1.8.0` no existente al corte | **Confirmado** |
| Historial exhaustivo de GitHub Releases y Tags | **Pendiente** |
| Despliegue público y post-deploy HTTP del SHA final | **Pendiente** |
| Autorización para etiquetar/publicar | **No autorizada** |

**Dictamen:** continuar en **candidata condicional / NO PUBLICAR**. Resolver las dos verificaciones externas pendientes y someter después la release a aprobación. No crear un tag basándose solo en los checks de la PR.

## Preparación de publicación solicitada — 07-12-2026

El propietario ha indicado **avanzar con v1.8.0**. Esta decisión permite preparar la publicación, pero **la release aún no se ha creado**, y se deben completar las verificaciones técnicas previas a etiquetar.

- PR [#415](https://github.com/fran-eliot/NovaCoquinaria/pull/415) fusionada; sus tres workflows de PR terminaron en `success`.
- Último `main` verificado antes de este paquete documental: `991714ca2db5b2051ae5f0678b0cea0b1a4797d4` (merge #415), sin divergencias. Al fusionar el paquete, **actualizar este SHA** para la publicación.
- No se recuperó un listado exhaustivo de GitHub Releases ni confirmación del post-deploy público para el SHA final. La referencia exacta `v1.8.0` no existía en la comparación disponible antes de la preparación.
- [Notas definitivas para GitHub Releases y procedimiento de publicación](./RELEASE_NOTES_V1_8_0.md) preparadas. El `CHANGELOG.md` permanece en `Unreleased` hasta que exista una release oficial.
- **Limitación de ejecución:** la conexión GitHub actual no dispone de una acción de creación de tags o GitHub Releases. La publicación debe realizarse desde la interfaz de GitHub una vez comprobados los controles señalados.

**Estado:** paquete de publicación preparado; **tag y release sin crear**. No considerar este documento como confirmación de publicación.
