---
id: DOC-RELEASE-NOTES-180-2026
titulo: Notas listas para GitHub Release v1.8.0
tipo: gestion
version: 0.1.0
estado: preparadas-sin-publicar
ultima_revision: 2026-12-07
---

# Notas de publicación propuestas — v1.8.0

**Estado:** contenido preparado para copiar a GitHub Releases. Esta página **no representa una release ya publicada**.

## Texto para GitHub Releases

### NovaCoquinaria v1.8.0 — Culinary Quality & Recipe Assistant

NovaCoquinaria refuerza el uso práctico de su conocimiento culinario con mejoras en Recipe Assistant, una experiencia de navegación más clara y un ciclo dirigido de revisión de calidad editorial.

**Novedades principales**

- **Preparación guiada mejorada:** avance y selección directa de pasos, seguimiento independiente de ingredientes y elaboración, barras de progreso, filtros de pendientes y restablecimientos selectivos.
- **Observaciones exportables:** registro voluntario de elaboraciones declaradas, resultados, diferencias, preferencias y propuestas; vista previa, copia y descarga de notas Markdown. Se advierte sobre cambios sin exportar al abandonar la página cuando el navegador lo permite.
- **Interfaz más clara:** confirmaciones integradas para acciones habituales; recuperación del foco de teclado, tarjetas con acciones separadas y enlaces legibles a fichas de ingredientes.
- **Revisión de conocimiento:** trabajo editorial selectivo sobre suficiencia práctica, calidad de indicaciones culinarias y señales de mejora, sin convertir las revisiones en pruebas de elaboración real.
- **Aseguramiento ampliado:** regresiones Chromium, pruebas de integración entre Explorer, Assistant, Shopping y Planner, y controles de despliegue público.

**Validación:** las pruebas automáticas de la última PR funcional finalizaron correctamente. La aceptación manual dirigida comunicada cubre 18 de 18 casos en Chrome de escritorio, seis recorridos en Android y dos verificaciones visuales finales, sin incidencias abiertas al cierre.

**Límites:** Markdown continúa como fuente canónica. La aplicación no sincroniza observaciones ni datos personales entre dispositivos, no guarda notas automáticamente en el repositorio y no proporciona garantías de seguridad alimentaria ni de suficiencia general del recetario. La aceptación dirigida no es una auditoría global de accesibilidad o compatibilidad.

**Documentación:** [CHANGELOG](../../CHANGELOG.md) · [Evaluación de preparación](./EVALUACION_RELEASE_POST_ACEPTACION_RECIPE_ASSISTANT.md) · [Protocolo de aceptación](./PROTOCOLO_ACEPTACION_MANUAL_RECIPE_ASSISTANT.md)

---

## Procedimiento de publicación (realizar después del merge de esta PR)

1. Confirmar que esta PR está **fusionada**, sus tres checks han concluido correctamente y `main` no contiene commits posteriores sin revisar.
2. En [GitHub Releases](https://github.com/fran-eliot/NovaCoquinaria/releases), comprobar la versión más reciente y que `v1.8.0` no está publicada ni existe ya como tag.
3. En [New release](https://github.com/fran-eliot/NovaCoquinaria/releases/new), crear `v1.8.0` **desde `main`**, con título `v1.8.0 — Culinary Quality & Recipe Assistant`. Copiar únicamente el texto de la sección **«Texto para GitHub Releases»**. No seleccionar «pre-release» si se aprueba publicación estable.
4. Antes de pulsar «Publish release», verificar el **SHA actual de `main`** y que sea el commit que quedará fijado por el tag, además de los controles de despliegue público del mismo corte. Si el despliegue HTTP no puede corroborarse, registrar la limitación y detener la publicación hasta resolverla o aceptar explícitamente el riesgo.
5. Publicar la release **solo después de esa revisión**. Registrar la URL de la publicación y el SHA del tag.
6. Crear una PR documental posterior a la publicación: trasladar los cambios `Unreleased` a `[1.8.0] - fecha real` en `CHANGELOG.md`, incorporar `v1.8.0` a `docs/management/RELEASES.md` y actualizar el Kit de continuidad. No hacerlo antes de la publicación real.

**Nota de responsabilidad:** se ha autorizado avanzar hacia v1.8.0, pero la herramienta GitHub conectada en esta sesión no tiene acción para crear un tag o publicar una release. La creación se realiza desde la interfaz de GitHub indicada.
