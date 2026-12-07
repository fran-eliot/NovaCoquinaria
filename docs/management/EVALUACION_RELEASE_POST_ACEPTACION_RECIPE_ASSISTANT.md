---
id: DOC-EVALUACION-RELEASE-RECIPE-ASSISTANT-2026
titulo: Evaluación de preparación de release tras la aceptación de Recipe Assistant
tipo: gestion
version: 0.1.0
estado: evaluacion-condicionada
ultima_revision: 2026-12-07
---

# Evaluación de preparación de release — 07-12-2026

## Alcance y corte verificado

Esta revisión es **de preparación**, no una publicación. Corte verificado de `main`: `16a91fc031ab5df68f7ef7b44b2e0022840c0064` (merge de [#412](https://github.com/fran-eliot/NovaCoquinaria/pull/412)). La comparación entre ese commit y `main` dio `identical`, con cero commits por delante y cero por detrás en la consulta realizada.

La referencia de publicación documentada en `docs/management/RELEASES.md` y `CHANGELOG.md` es [v1.7.0](https://github.com/fran-eliot/NovaCoquinaria/releases/tag/v1.7.0) (22-11-2026); su tag existe y apunta a `86e778e8cd9ee8a46fa34fdebc1b8bdb336e114f`. Se comprobó que `v1.8.0`, `v1.9.0` y `v2.0.0` no estaban disponibles como refs. **No se ha podido enumerar la lista completa de GitHub Releases**, de modo que no se certifica que v1.7.0 sea la última release efectiva ni que todos los números superiores estén libres. Consultar Releases y Tags antes de reservar una versión.

La comparación `v1.7.0...main` indica **391 commits por delante, cero por detrás y 172 archivos cambiados**: 125 archivos bajo módulos culinarios, 22 documentos de gestión, 14 herramientas, 7 archivos de `assets`, 3 workflows y `CHANGELOG.md`. **125 archivos de conocimiento cambiados no significa 125 recetas nuevas**; los cambios incluyen incorporaciones y revisiones. El último inventario público observado en Explorer muestra 590 recetas; esta revisión no ejecuta un inventario nuevo.

## Aceptación dirigida de Recipe Assistant

| Evidencia | Resultado | Límite |
|---|---|---|
| Protocolo manual en Google Chrome de escritorio | RA-M01–RA-M18, **18/18** comunicados como correctos | No se aportaron versión exacta de navegador, capturas, receta/commit ni ficha completa |
| Teléfono Android real con Google Chrome | MOB-01–MOB-06, **6/6** comunicados como correctos | Sin modelo, versiones, capturas ni reproducción en otros dispositivos |
| Verificación visual posterior a [#412](https://github.com/fran-eliot/NovaCoquinaria/pull/412) | Acciones de tarjetas del Explorer y enlaces a fichas de ingredientes: **ambas correctas**, según comprobación comunicada | Resultado dirigido, no prueba de usabilidad completa |
| CI de [#412](https://github.com/fran-eliot/NovaCoquinaria/pull/412) | Knowledge integrity, Knowledge audit y Culinary Explorer site: **success** | CI sobre la PR; no certifica por sí solo el despliegue público del commit candidato |

**Decisión de aceptación funcional dirigida: FAVORABLE** para los escenarios comunicados; sin incidencias funcionales abiertas. La observación de enlaces Markdown en Android se corrigió en #411 y su legibilidad/visibilidad se confirmó tras #412. Se conserva la distinción entre resultado comunicado y evidencia técnica verificable. No se proclama una auditoría WCAG completa, cobertura exhaustiva de dispositivos ni validación culinaria real.

## Valor entregado desde v1.7.0

- **Uso durante la preparación:** progreso independiente de pasos e ingredientes, filtros, selección y salto entre pasos, restablecimientos selectivos y temporizador.
- **Feedback local:** registro voluntario de observaciones, distinción entre preparación declarada y propuesta, vista previa, copia, descarga y protección nativa de cambios no exportados.
- **Interacción y accesibilidad dirigida:** confirmaciones integradas para operaciones habituales, recuperación del foco tras reinicios, navegación por secciones y ajustes visuales de botones y enlaces.
- **Calidad editorial y conocimiento:** revisión de muestras de recetas, análisis de suficiencia práctica, señales editoriales y cambios en fichas culinarias. La revisión de muestras no se extrapola a la calidad de las 590 recetas.
- **Entrega y verificación:** ampliación de recorridos Chromium, matriz responsive, verificaciones de integridad, auditoría y aseguramiento HTTP posterior al despliegue (workflow condicionado a un despliegue satisfactorio).

Los cambios amplían capacidades de usuario y calidad del producto; **una candidata v1.8.0 resulta razonable en términos de alcance**, condicionada a corroborar el historial de releases y el esquema de versionado antes de publicar. No supone autorización para crear la etiqueta.

## Puertas de decisión

| Puerta | Estado al corte | Acción antes de publicar |
|---|---|---|
| Integridad y pruebas de la última PR funcional | **Satisfecha en #412** | Verificar CI de la integración exacta que se etiquete |
| Aceptación manual de escenarios prioritarios en escritorio y Android | **Favorable y comunicada** | Conservar el protocolo y registrar commit/entorno completos cuando estén disponibles |
| Verificación de la revisión visual final | **Satisfecha según comunicación** | No reabrir sin regresión nueva |
| Release vigente y disponibilidad de versión | **Pendiente de confirmación exhaustiva** | Consultar GitHub Releases/Tags y confirmar nomenclatura |
| Despliegue público del SHA candidato | **No verificado en esta revisión** | Revisar resultado del workflow post-deploy HTTP y correspondencia del commit publicado |
| Notas de release y changelog | **Pendientes de preparar y revisar** | Describir cambios con alcance real, límites y referencias |
| Autorización de publicación | **No otorgada** | Solicitar decisión explícita y separar la PR documental de tag/release |

## Decisión

**RELEASE CANDIDATE — CONDICIONAL; NO PUBLICAR TODAVÍA.** Proponer `v1.8.0` únicamente si la lista completa de Releases/Tags confirma que esa versión está libre y la integración final satisface las puertas anteriores.

Las comprobaciones de marcado, notas y temporizador son de operación del software, no evidencia de cocina efectiva; Markdown continúa siendo la fuente canónica. Ni las observaciones locales ni los datos de Pantry, Shopping y Planner se sincronizan automáticamente.
