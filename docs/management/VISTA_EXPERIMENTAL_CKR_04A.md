---
id: DOC-CKR-04A-VISTA-2026
titulo: CKR-04A — Vista experimental local
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-04A — Vista experimental local

## Alcance

Prototipo independiente de Recipe Assistant, no integrado ni publicado. Reutiliza exclusivamente las 21 afirmaciones del [piloto CKR-03](./PILOTO_CKR_03_REQUISITOS.md), sin nuevas anotaciones, recetas ni cambios de expectativas. El Markdown original completo permanece visible, incluidos ingredientes y elaboración. La cobertura se indica por ocurrencias, no por porcentaje de calidad; la evidencia literal se despliega mediante controles nativos. No hay acciones de compra, disponibilidad, escala o modificación.

Generación reproducible desde el repositorio: `python tools/experiment_ckr04a_view.py --output /tmp/nova-ckr04a`. Abrir una de las seis páginas HTML locales. El parámetro opcional `--ref` selecciona un snapshot Git; la vista no observa cambios posteriores ni ficheros sin commit. Regenerar para evaluar otro snapshot. No se incorpora HTML experimental a site, site_docs o a la publicación.

La comparación exige coincidencia de versión de contrato y extractor, contenido completo de la proyección por receta (salvo identificador del snapshot), huella Markdown y huellas de referencias anotadas. Ante ausencia, incompatibilidad o modificación se omite toda afirmación de la receta, conservando el original si está disponible.

## Contrastes dirigidos

| Necesidad | Resultado esperado |
|---|---|
| Salmón: alternativa | Azúcar o miel, no dos obligaciones |
| Limonada: total y partes | 750 ml, sin sumar de nuevo 250 y 500 ml |
| Gazpacho: opcionalidad | Ingrediente opcional no convertido en obligatorio |
| Hummus: estado | Garbanzos cocidos y escurridos |

La comprobación automatizada de Chromium verifica que estos textos son visibles, las seis vistas con cobertura, originales, apertura por teclado, ausencia de desbordamiento horizontal en 390 px y cinco condiciones de abstención. No equivale a comprensión humana, evaluación de cocina ni aceptación funcional de Recipe Assistant. Se ejecuta mediante `python tools/check_ckr04a_browser.py` en el workflow existente, sin publicar la vista. Los controles unitarios verifican adicionalmente escape HTML y cambios en bytes y disponibilidad de fuente.

La [evaluación de sostenibilidad](./EVALUACION_CKR_03_UTILIDAD_SOSTENIBILIDAD.md) sigue vigente: no se acredita coste editorial ni se autoriza CKR-04B, integración productiva, extensión del recetario o release.
