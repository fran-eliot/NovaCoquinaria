---
id: DOC-CKR-03-EVALUACION-2026
titulo: CKR-03 — Evaluación de utilidad y sostenibilidad
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-03 — Evaluación de utilidad y sostenibilidad

## Corte y alcance

La PR #422 quedó integrada en main (412d11709d7e2ad9dc03acda96a26d7baa1b5a33). Los tres workflows de PR concluyeron en success: [Knowledge integrity](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48100847319), [Knowledge audit](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48100847572) y [Culinary Explorer site](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48100847371). El paso experimental CKR de Knowledge audit se verificó en success. Se regeneró localmente el informe mediante tools/experiment_ckr03_requirements.py --output site/ckr03-evaluation.json; misma fuente y 28/28 controles. Se revisó cada salida frente a los pasajes originales de ingredientes y elaboración de las seis recetas fijadas en el [contrato CKR-02](./CONTRATO_OPERACIONAL_CKR_02_REQUISITOS.md) y el [piloto](./PILOTO_CKR_03_REQUISITOS.md).

No es una evaluación de usuarios, una prueba de cocina, una revisión ciega ni una medición de productividad humana. No se modifican las anotaciones, expectativas, recetas y aplicaciones del experimento al evaluar sus resultados.

## Utilidad dirigida

Pregunta común: ¿qué información adicional clarifica la explicación respecto de leer la lista de ingredientes y su contexto? Criterio previo de evaluación: alto si explicita una relación entre varias expresiones que evita una posible duplicación u obligación errónea; moderado si explicita estado u opcionalidad ya fácilmente legible pero conserva una distinción útil. Insuficiente si induce conclusión equivocada o no responde al caso. Comparar únicamente la necesidad revisada, no todas las decisiones de cocina.

| Receta | Lectura base | Explicación y beneficio | Límite de presentación | Utilidad estimada |
|---|---|---|---|---|
| REC-362 salmón | L32–39,46–49,72: alternativa, composición y distribución de salsa, plantilla | R1a/R1b separan 10 g compartidos, referencia sin expansión y cantidades parciales desconocidas | El azúcar/miel se presenta en raíz separada de los otros componentes de salsa; no es una lista completa ni explica la reserva limpia de L54 | Alta |
| REC-0158 arroz meloso | L40–41,62,66,70: rango, entrada inicial y ajuste | R2a/R2b conservan intervalo y opcionalidad | No incluye los aproximadamente 900 ml iniciales de L62 ni relaciona la reposición de L66; texto «ajustables» se repite | Moderada |
| REC-0174 espaguetis | L34,38–39,46: estado de gambas y opcionales | R3a–c preservan requisito y condición no evaluada, dos opcionales | No explica el aceite parcial ni el limón compuesto; no sustituye mise en place. Estado alternativo no es orden universal de descongelar | Moderada |
| REC-0035 hummus | L34,48: garbanzos cocidos/escurridos y condición de ternura | R4a conecta cantidad, estado y preparación condicional | Otras ocho ocurrencias opacas; no ofrece equivalencia seco/cocido ni selección completa | Moderada |
| REC-0220 gazpacho | L36,38–39,47–49: ajo, vinagre, reparto de agua | R5a–c distinguen opcional, ajuste e intervalo con partes desconocidas | No añade nueva cantidad ni determina proporción; mantener etiqueta de parcialidad | Alta |
| REC-321 limonada | L32,43–46: total y distribución del agua | R6a hace explícitos 750 ml = 250 + 500, sin sumar de nuevo; ajuste sin dosis | Solo se explica el agua; azúcar y demás ingredientes permanecen opacos | Alta |

Resultado de revisión: tres casos de utilidad alta y tres moderada; no se identificó un error crítico en las afirmaciones revisadas. No se atribuye precisión automática ni utilidad global. El contraste confirma valor diferencial en composición, opciones y cantidades parciales; en otros casos el valor es principalmente presentación de información ya legible. La salida aún necesita agrupar de forma más natural y evitar repetir literalmente los calificadores.

## Carga de revisión

Se contaron las raíces, ocurrencias, afirmaciones y líneas distintas de evidencia del informe regenerado. Constituyen medidas de carga documental, no estimación de tiempo editorial humano.

| Receta | Raíces | Ocurrencias revisadas/total | Afirmaciones | Líneas distintas de evidencia | Revisión asistida (s, aprox.) |
|---|---:|---:|---:|---:|---:|
| REC-362 | 2 | 6/9 | 4 | 10 | 3,4 |
| REC-0158 | 2 | 2/9 | 3 | 2 | 3,9 |
| REC-0174 | 3 | 3/8 | 4 | 3 | 3,1 |
| REC-0035 | 1 | 1/9 | 2 | 2 | 3,1 |
| REC-0220 | 3 | 3/9 | 5 | 5 | 2,7 |
| REC-321 | 1 | 1/6 | 3 | 4 | 1,8 |
| Total | 12 | 16/50 | 21 | 26 | 18,0 |

La última columna es tiempo de contraste asistido, desde la entrega de fuente/salida ya preparadas hasta el inicio del siguiente caso (reloj de pared), redondeado a décimas. No incluye preparación inicial, búsqueda, anotación original, corrección, construcción o aprendizaje; no es tiempo efectivo de un editor humano ni comparación controlada con lectura base. No se recuperan retrospectivamente los minutos de anotación inicial. El coste real por ficha sigue sin determinarse. No extrapolar estos segundos ni el 32% de cobertura dirigida a las 590 recetas. No se requieren cambios correctivos en el fixture para mantener las expectativas iniciales; las limitaciones de presentación se registran como propuestas.

## Riesgos de sostenibilidad

- 34/50 ocurrencias no revisadas: ocultarlas o presentar la salida como inventario completo sería engañoso.
- Las anotaciones se vinculan a commit, huellas y líneas; una edición futura puede invalidarlas. En vez de reutilizar evidencia obsoleta, una integración debe comprobar correspondencia íntegra de fuente y abstenerse ante cambios. El SHA global de proyección es adecuado para un experimento reproducible, pero no es un criterio suficiente para seleccionar vigencia de cada ficha publicada.
- Una anotación parcial manual puede aportar valor alto sin justificar revisar toda la ficha ni todo el corpus. No se demuestra aún que mantenimiento masivo sea sostenible.
- La salida técnica conserva cantidades/resolución y fragmentos; una presentación debe separar información conocida, opaca y desconocida, sin duplicar la lista normal ni ocultar la receta canónica.

## Disposición y siguiente incremento recomendado

CKR-03 queda técnicamente contrastado en su alcance: 28/28 controles, 21 afirmaciones con fuente verificable, seis familias y ausencia de mutación. La utilidad documental está respaldada de forma dirigida; la aceptación de presentación por usuarios y coste de anotación inicial siguen pendientes. No declarar superados todos los criterios de sostenibilidad.

Se recomienda considerar **CKR-04A — vista experimental local de explicación trazable**, sujeta a aprobación independiente: únicamente las seis recetas existentes, sin añadir anotaciones ni variar expectativas, sin publicar en la web. Presentar las afirmaciones en una sección informativa, indicador de cobertura y evidencia accesible; originales de ingredientes y pasos siempre disponibles. Deshabilitar para fuentes cambiadas, recetas ausentes o proyección incompatible; explicitar que los resultados no sirven para determinar disponibilidad, compra definitiva ni cocinabilidad. Contrastar seis estados positivos, ausencia de datos y fuente obsoleta, navegación por teclado y viewport estrecho mediante pruebas reproducibles. Verificar comprensión de alternativa, total/parcial, opcional y estado del ingrediente mediante tareas dirigidas, no cocina doméstica.

Antes de difusión pública, medir de forma prospectiva el esfuerzo de anotación y revisión de una muestra acotada con registro diferenciado de búsqueda, anotación, revisión y corrección; comparar con lectura manual de la misma necesidad sin reutilizar tiempos de máquina. Si no puede obtenerse esa evidencia, conservar el piloto como experimental o reconsiderar la alternativa de conocimiento reutilizable, sin ampliar automáticamente el corpus. No seleccionar todavía un esquema productivo ni autorizar CKR-04B/CKR-05. v1.8.0 permanece vigente.
