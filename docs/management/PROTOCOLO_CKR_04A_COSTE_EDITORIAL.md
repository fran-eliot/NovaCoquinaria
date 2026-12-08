---
id: DOC-CKR-04A-COSTE-2026
titulo: CKR-04A — Protocolo prospectivo de sostenibilidad editorial
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-04A — Protocolo prospectivo de sostenibilidad editorial

## Cierre técnico de la vista

La [PR #424](https://github.com/fran-eliot/NovaCoquinaria/pull/424) está integrada en main (d27687ff3fc7fcfb947f93da611893d4c0139d41). Los workflows de [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48115494067), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48115494052) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48115494068) concluyeron en success. El paso 15 del job Explorer, Check CKR-04A local experimental view, concluyó en success; incluye las seis vistas, pantalla de 390 px, teclado, cuatro contrastes dirigidos y cinco condiciones de abstención. No acredita comprensión humana, accesibilidad exhaustiva ni aceptación culinaria. La vista sigue fuera de publicación.

## Pregunta y alcance

¿Compensa la explicación revisada el esfuerzo de crearla, comprobarla y mantenerla para necesidades concretas? La [evaluación CKR-03](./EVALUACION_CKR_03_UTILIDAD_SOSTENIBILIDAD.md) aporta utilidad documental y carga estructural, pero no coste de anotación inicial. Este protocolo predeclara una medición; no constituye su resultado.

No se requiere preparar alimentos, modificar fuentes canónicas ni solicitar al propietario una tarea de evaluación. Los ejercicios son documentales. No se amplía el piloto público ni su fixture; los borradores de evaluación, si se generan, son aislados y desechables. No emplear las seis recetas anotadas como muestra nueva.

## Muestra fija

Fuente: commit d27687ff3fc7fcfb947f93da611893d4c0139d41. Cuatro fichas existentes seleccionadas de CKR-01 por diversidad de necesidades; no son una muestra aleatoria. Ya se inspeccionaron para verificar pertinencia, por lo que tampoco es un ensayo ciego.

| Caso | ID | Ruta | Necesidad documental |
|---|---|---|---|
| C1 | REC-0009 | `06_Pescados_y_Mariscos/caballa_japonesa.md` | Guarnición a elegir y relación con plantilla; no inferir cardinalidad ni dosis. |
| C2 | REC-0252 | `01_Arroces/arroz_caldoso_de_pollo_y_setas.md` | Intervalo de caldo y reposición; no convertir ajuste en cantidad fija. |
| C3 | REC-0111 | `03_Legumbres/garbanzos_al_curry_con_coco_y_espinacas.md` | Estado de legumbre, alternativas de espinacas y condiciones; no confundir presencia con preparación. |
| C4 | REC-0017 | `05_Carnes/curry_amarillo_de_pollo.md` | Alternativa de proteína, opcionales; no sumar alternativas ni imponer acompañamiento. |

Registrar huellas SHA-256 de cada ficha y de referencias efectivamente utilizadas antes de medir. Limitar a una necesidad por ficha y a las ocurrencias mínimas que respondan a ella; no anotar toda la receta. No usar anotaciones históricas de CRM, CCE o CRR como respuesta inicial; si se consultan después, registrar su coste y la dependencia. Registrar exposición previa.

## Diseño

1. **Lectura base:** resolver la necesidad con Markdown e índice actual, registrando respuesta, evidencia, incertidumbres y minutos activos. No utilizar prototipo ni anotaciones anteriores.
2. **Anotación:** partir de la misma fuente; registrar búsqueda/localización, elaboración de borrador según CKR-02, revisión contra fuente, corrección y validación por separado. Utilizar solo tipos ya definidos, detenerse si requieren extensión.
3. **Consulta de la explicación:** responder la misma pregunta usando explicación y original. Contrastar contra evidencia; evaluar si reduce duplicación de cantidades, obligación errónea o ambigüedad, o si meramente repite el texto.
4. **Mantenimiento simulado:** para dos casos (C1 y C2), modificar una copia aislada de una línea de evidencia sin alterar intención, después simular un cambio de significado. Verificar abstención y registrar el esfuerzo de localizar, revisar, corregir y revalidar. No publicar los cambios ni tratar la simulación como receta revisada.

Si intervienen evaluadores distintos, alternar orden lectura/consulta y separar revisión de autoría. Si solo existe un evaluador, registrar el efecto aprendizaje y no atribuir causalidad a una diferencia temporal. No repetir casos fallidos hasta obtener un resultado favorable sin registrar todos los intentos.

## Medición y registro

Una fila por caso y modalidad; registrar identidad del snapshot, huellas, perfil de evaluador (humano, asistido o automatizado), fecha, exposición previa, resultado, evidencia literal, errores, abstenciones, ocurrencias revisadas/total, correcciones y tiempos:

| Métrica | Unidad |
|---|---|
| Lectura base y consulta de explicación | segundos activos separados |
| Búsqueda, anotación, revisión y corrección | segundos activos por etapa |
| Validación y espera de herramientas | segundos de máquina/espera, separados |
| Mantenimiento simulado | segundos activos por etapa y número de afirmaciones afectadas |
| Exactitud | errores críticos, menores, abstenciones justificadas |

Registrar inicio/fin antes y después de cada tramo, interrupciones y método de medición; no estimar tiempos retrospectivamente. Para una medición asistida, el reloj de pared de la sesión es un indicador de proceso, no de trabajo humano activo. Si no se puede aislar tiempo humano, consignar NE; no rellenar con latencia, longitud de texto ni estimaciones. Presentar resultados por caso y mediana/rango solo para observaciones comparables.

Coste inicial C = búsqueda + anotación + revisión + corrección; coste de mantenimiento M según simulación; ahorro por consulta A = lectura base − consulta de explicación, únicamente si ambas son comparables y correctas. Si A > 0, punto de equilibrio orientativo para la muestra = (C + M) / A consultas, sin asumir frecuencia de uso. Si A no es positivo o hay NE, no calcularlo. La reducción de errores puede justificar utilidad aun sin ahorro temporal, pero no constituye evidencia de coste sostenible.

## Puertas de decisión propuestas

- Fiabilidad: cero errores críticos (obligación inventada, doble cantidad, evidencia incorrecta o falsa equivalencia); cualquier error crítico bloquea integración.
- Utilidad: al menos dos de cuatro necesidades deben mostrar beneficio semántico diferencial (no solo presentación), y ninguna debe inducir a una respuesta peor. Las abstenciones justificadas se conservan.
- Mantenimiento: ambas simulaciones deben invalidar la explicación obsoleta; recuperación revisada sin pérdida de evidencia. No extrapolar la carga de dos ejercicios.
- Coste: para recomendar integración, disponer de mediciones humanas activas comparables y justificar frecuencia de consulta frente a coste inicial y de mantenimiento. Si solo existen mediciones asistidas o automáticas, resultado NE para sostenibilidad humana; no abrir integración por éxito técnico.
- Si no se acredita lo anterior, conservar la capacidad local experimental y considerar la alternativa de conocimiento reutilizable, sin ampliar automáticamente anotaciones.

Estos umbrales son criterios de decisión de este piloto, no indicadores estadísticos del corpus. La prueba prospectiva se ejecutará en un incremento separado para no modificar las reglas tras conocer los resultados. No se autoriza CKR-04B, CKR-05 ni una nueva release.
