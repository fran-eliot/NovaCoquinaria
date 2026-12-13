---
id: DOC-CWI-03-EVALUACION-2026
titulo: CWI-03 — Evaluación diferencial de utilidad y sostenibilidad
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-13
---

# CWI-03 — Evaluación diferencial de utilidad y sostenibilidad

## Base y evidencia

Corte 52ddcfb8ab2ef75a4c88df81770ee4a3c84b21d4, merge de [#440](https://github.com/fran-eliot/NovaCoquinaria/pull/440). Release vigente v1.9.0. El [contrato](./CONTRATO_CWI_01_DECISIONES_CULINARIAS.md) y el [piloto](./PILOTO_CWI_02_PROPUESTA_COMPRA.md) limitan el ensayo a dos entradas, seis ocurrencias revisadas y datos sintéticos. Los tres workflows de PR concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/49142033513), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/49142033511) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/49142033515). La auditoría ejecuta las ocho pruebas CWI por descubrimiento de unittest. No son ocho recorridos de usuario.

## Tarea comparable

Partir de dos comidas ya planificadas, referencias vigentes, raciones originales y un lote sintético de un diente de ajo. Obtener una propuesta temporal de compra de ajo que conserve las dos contribuciones, necesidad 4 dientes, existencia 1 y saldo 3; no guardar ni comprar. T01 usa recetas distintas; T02 dos entradas independientes de la misma receta. No cambiar el objetivo a guardar artículos ni contabilizar como ahorro el hecho de no persistir.

El flujo actual permite abrir Assistant desde cada entrada (Planner UI, L100–109), seleccionar ocurrencias individuales (Assistant UI, L217–244) y abrir Shopping con confirmación; Shopping presenta procedencia individual y campos editables de nombre, cantidad y unidad inicialmente vacíos para raciones originales (Shopping UI, L151–177). Pantry mantiene cantidades declaradas separadas. No hay agrupación entre recetas, cálculo de saldo ni propuesta con procedencia múltiple. Sin escritura, una resolución equivalente exige conservar la información de ambas revisiones por un medio auxiliar manual. No es una regresión del recorrido CWC: es una capacidad distinta.

CWI-02 recibe entradas, ocurrencias, grupos, lotes y confirmaciones ya estructurados. No existe interacción de usuario para producirlos. La escritura manual de JSON no es un sustituto razonable de una interfaz equivalente.

## Contraste de operaciones

Se usa una unidad lógica por acción deliberada, no clics ni segundos. El siguiente desglose es un modelo de trabajo mínimo explícito en ambos casos; no observación de usuario. Incluye confirmaciones nuevas del candidato y no cuenta como gratuitas las decisiones humanas. Para el flujo vigente se modela una hoja de revisión auxiliar, no dos escrituras en Shopping.

| Operación lógica | Manual asistido por fichas | Candidato hipotético |
|---|---:|---:|
| Identificar o seleccionar dos entradas | 2 | 2 |
| Seleccionar las dos ocurrencias | 2 | 2 |
| Confirmar identidad, estado y unidad compartidos | 1 | 1 |
| Localizar y confirmar lote comparable | 1 | 1 |
| Confirmar alcance de inventario | 1 | 1 |
| Sumar contribuciones | 1 | 0 |
| Restar existencias | 1 | 0 |
| Registrar las dos referencias en propuesta | 2 | 0 |
| Revisar resultado | 1 | 1 |
| Total modelado T01 | 12 | 8 |
| Total modelado T02 | 12 | 8 |

El ahorro lógico potencial es 4/12 (33,3 %) en ambos escenarios bajo las hipótesis anteriores. No se acredita reducción del 25 % de acciones de interacción: el candidato carece de interfaz y los dos procedimientos no se ejecutaron con un usuario. Sensibilidad: una acción adicional del candidato da 9/12 (25 %); dos dan 10/12 (16,7 %). Si el usuario no necesitase registrar referencias manualmente, el denominador sería 10 y el ahorro modelado 20 %, pero la tarea dejaría de exigir la misma trazabilidad. T02 no representa dos pruebas independientes de aceptación humana.

## Cobertura y fiabilidad

- Fixture: seis de 21 líneas de ingredientes (28,6 %), cuatro cantidades exactas y dos rangos/ajustes excluidos de saldo; 15 fuera del fixture. No es cobertura operacional de la receta completa.
- T01 y T02: dos de dos ocurrencias seleccionadas cuantificables en cada caso, con identidad confirmada y datos sintéticos; no extrapolar al corpus. En T01 se conservan ambos localizadores; en T02 las entradas del plan son distintas aunque la fuente sea la misma.
- Ocho escenarios técnicos superados, con rechazo de duplicaciones, referencias obsoletas, ausencia de confirmación y unidades incompatibles en los casos probados. Cero falsos saldos, escrituras o pérdidas detectadas en esos casos; no se acredita robustez de una interfaz ni de entradas externas arbitrarias.
- La propuesta distingue selección de necesidad total. El saldo no certifica disponibilidad ni cocinabilidad.
- El catálogo acotado usa revisión manual de identidad y estado, posiciones, cantidades y localizadores. La verificación conservadora invalida toda la ficha si cambia cualquier byte. No se demuestra escalabilidad del fixture: un mantenimiento editorial por receta no puede asumirse sostenible.
- Las pruebas no miden reconstrucción de anotaciones tras cambios significativos, coste humano ni frecuencia.

## Matriz de decisión

| Puerta CWI-01 | Resultado |
|---|---|
| Fiabilidad técnica en ocho escenarios | Superada dentro del fixture |
| Utilidad diferencial de interacción (25 % en ambos positivos) | NE: modelo lógico favorable, sin interfaz equivalente |
| Cobertura | Registrada en el fixture; fuera de alcance explícito |
| Sostenibilidad humana y editorial | NE |
| Integración CWI-04 | No autorizada por evidencia |

NE significa no evaluado, no cero. No se registraron tiempos activos, número de clics reales, correcciones observadas en usuarios, carga cognitiva ni aceptación autónoma.

## Decisión recomendada

No integrar directamente ni ampliar el catálogo anotado. La señal diferencial justifica considerar **CWI-03B, contraste de interacción local**, previa aprobación: una única pantalla experimental, sin persistencia, para dos entradas, seis ocurrencias y lotes sintéticos; con modo manual equivalente y modo asistido, contadores de acciones y confirmaciones, trazabilidad y cancelación. Comparar ambos en T01 y T02 con orden alternado, registrar acciones, errores, abstenciones y esfuerzo de revisión; medir tiempo humano solo si es observable. El contraste manual debe permitir producir la misma propuesta sin anticipar el cálculo del motor. También se debe registrar una modificación controlada de fuente y el esfuerzo de revisar el fixture. No requiere cocinar ni usar inventario personal.

Si el ahorro no supera la puerta en ambos casos, o si las confirmaciones y mantenimiento neutralizan el beneficio, cerrar el piloto o reducir alcance. Si se cumple, evaluar separadamente la generalización conservadora a proyecciones existentes sin anotación masiva y el contrato de procedencia múltiple antes de CWI-04. No se propone backend, nueva release, cambio de esquema ni incorporación productiva en esta unidad.

## Referencias

- [Planner](./ALCANCE_CULINARY_PLANNER.md)
- [Shopping](./ALCANCE_CULINARY_SHOPPING.md)
- [Pantry](./ALCANCE_CULINARY_PANTRY.md)
- [Kit de continuidad](./NOVACOQUINARIA_KIT_CONTINUITY.md)
