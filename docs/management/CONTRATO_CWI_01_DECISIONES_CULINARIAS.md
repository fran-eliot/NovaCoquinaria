---
id: DOC-CWI-01-CONTRATO-2026
titulo: CWI-01 — Contrato de decisiones culinarias
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-13
---

# CWI-01 — Contrato de decisiones culinarias

## Decisión estratégica y alcance

Culinary Workflow Intelligence & Knowledge-Driven Decisions (CWI) prioriza la utilidad operacional del conocimiento existente. Sobre v1.9.0, se aprueba la definición de un único flujo: **preparar una propuesta de compra revisable a partir de varias comidas planificadas**. Esta unidad define el contrato; no implementa ni publica una capacidad.

La necesidad diferencial es evitar la selección repetida de ingredientes receta por receta, conservar sus orígenes y facilitar una revisión conjunta frente a existencias explícitamente declaradas. El recorrido integrado ya existente no necesita otra demostración general. El piloto no reabre la clasificación de recetas cocinables ni el prototipo CKR de interpretación semántica. Una lista más cómoda no demuestra suficiencia culinaria.

## Alternativas y elección

| Alternativa | Valor | Decisión |
|---|---|---|
| Propuesta conjunta desde Planner | Reduce trabajo repetitivo y conecta conocimiento, inventario y compra | Prioritaria |
| Clasificación de recetas según despensa | Requiere identidad, requisitos y cantidades fiables a escala | Diferida |
| Explicaciones semánticas automáticas | Coste editorial humano no acreditado en CKR-04A | Mantener experimental |
| API, base de datos o sincronización | Potencial reutilización, sin necesidad demostrada en este flujo | Diferida |

## Entradas y límites

- Selección explícita de dos entradas planificadas vinculadas a recetas; nunca toda la semana por defecto. Conservar ID de entrada incluso si las dos corresponden a la misma receta.
- Catálogo y fuentes Markdown fijados a un commit verificable. Cada ocurrencia conserva ID de receta, posición, ruta, intervalo de líneas, texto original y commit. Si faltan referencias, cambian fuentes o no puede verificarse su correspondencia, no calcular sobre ellas.
- Selección expresa de ocurrencias por el usuario dentro de cada entrada. Los ingredientes no seleccionados quedan fuera del cálculo, no se califican como innecesarios. Los platos libres se muestran como no evaluables.
- Cantidades originales exactas y positivas únicamente. Si se declara un factor de raciones diferente de uno, exigir rendimiento original numérico verificable y una razón explícita; no usar estimaciones. El primer piloto acepta solo factor uno; otros factores quedan fuera del cálculo.
- Existencias: snapshot declarado de lotes seleccionados, ID de lote, nombre, cantidad, unidad y estado observado. No deducir inventario completo, aptitud para consumo, caducidad ni equivalencia culinaria.
- La identidad compartida se confirma expresamente para las ocurrencias y los lotes de esta sesión. El texto idéntico es una sugerencia de agrupación, nunca una equivalencia probada; respetar estado, preparación y variante (p. ej., seco frente a cocido).
- Solo misma unidad literal reconocida tras validación y misma identidad/estado confirmados; sin conversiones, aproximaciones, densidades o sustituciones. Cantidades exactas con aritmética decimal, no redondear para cerrar discrepancias.

## Salida y estados

La unidad de revisión es una agrupación de ocurrencias confirmadas. La salida contiene lista de contribuciones por entrada, cantidades originales, suma cuando sea admisible, lotes declarados aplicados una sola vez, cálculo y enlaces a fuentes, además de exclusiones y motivos de abstención.

| Estado | Significado |
|---|---|
| Pendiente de confirmación | Identidad, estado, selección o alcance de inventario no confirmados |
| Necesidad cuantificada | Suma exacta de las ocurrencias seleccionadas y compatibles |
| Saldo declarado | Diferencia entre necesidad cuantificada y existencias comparables, con alcance completo confirmado para esa agrupación |
| Sin saldo adicional declarado | Diferencia igual o inferior a cero, limitada a la agrupación y snapshot; no acredita suficiencia de receta |
| No cuantificable | Rango, alternativa, cantidad implícita, incompatibilidad, referencia obsoleta u otro dato insuficiente |

Para una agrupación elegible, necesidad = suma de cantidades de ocurrencias seleccionadas; saldo = máximo de cero y necesidad menos suma de cantidades de lotes seleccionados y confirmados. Un lote solo puede contribuir a una agrupación; una ocurrencia solo una vez por entrada de plan. Si las existencias son desconocidas o parciales, no convertirlas automáticamente en cero; mostrar necesidad bruta y abstenerse del saldo. Un cero explícito confirmado sí permite calcular. No sumar simultáneamente alternativas ni resolver dependencias de plantillas. Si una ocurrencia seleccionada no cuantificable impide determinar el total de una agrupación, mostrar únicamente subtotal identificado y abstenerse del saldo global.

La salida es una propuesta temporal explicable, no una lista comprada ni una modificación de Pantry. Antes de toda futura transferencia deberá revisarse cada artículo y comprobarse que fuentes, selección y snapshot siguen vigentes; cambios invalidan la propuesta. Cancelar no escribe. El piloto no realiza ninguna escritura personal, ni siquiera confirmada. La eventual integración deberá definir un contrato de procedencia múltiple compatible con Shopping antes de persistir artículos; no perder referencias ni reutilizar el campo de procedencia singular de manera ambigua.

## Ejemplo ilustrativo (datos ficticios)

Dos entradas seleccionadas aportan 200 g y 150 g de arroz seco, con identidad y unidad confirmadas; el usuario declara 100 g disponibles para el grupo y confirma el alcance de su inventario. Resultado: necesidad seleccionada 350 g, saldo declarado 250 g, dos contribuciones trazables. Si el segundo ingrediente fuera arroz cocido, no debe agruparse con el seco. Si la despensa se desconoce, solo se muestran los 350 g de necesidad seleccionada; no se propone un saldo de 350 g como faltante.

## Piloto prospectivo CWI-02

Seleccionar dos recetas reales de complejidad moderada, con al menos una coincidencia revisable y una ocurrencia no cuantificable; fijar commit, posiciones y resultados esperados antes de ejecutar. Usar datos personales sintéticos. Los ocho escenarios siguientes son requisitos, no resultados:

| Caso | Entrada | Resultado esperado |
|---|---|---|
| CWI-T01 | Dos contribuciones exactas y un lote comparable | Suma, saldo y dos orígenes correctos |
| CWI-T02 | Misma receta en dos entradas; selección parcial | Distinguir entradas y evitar duplicación accidental |
| CWI-T03 | Identidad textual igual, estado diferente o sin confirmar | Separar o abstenerse |
| CWI-T04 | Unidad distinta o cantidad no exacta, alternativa o rango | No convertir ni totalizar indebidamente |
| CWI-T05 | Inventario parcial/desconocido frente a cero confirmado | Abstención frente a saldo calculable |
| CWI-T06 | Lote repetido, saldo cero o excedente | Sin doble descuento ni saldo negativo |
| CWI-T07 | Referencia obsoleta, plato libre o factor de raciones fuera del alcance | No sustituir referencia ni estimar |
| CWI-T08 | Cambio de snapshot, cancelación o repetición de cálculo | Invalidación, ninguna escritura y reproducibilidad |

## Evaluación diferencial CWI-03

Comparar contra el recorrido vigente Planner → Assistant → selección manual → Shopping, con los mismos casos, datos y tarea. Medir acciones explícitas, tiempo activo si es observable, errores, correcciones, abstenciones justificadas, cobertura de ocurrencias y conservación de procedencia. Registrar por separado esfuerzo de confirmación y cualquier coste editorial de preparar o mantener fixtures. Distinguir evaluación técnica asistida de observación humana; lo no medido se registra NE, nunca como cero.

Puertas prospectivas:

- Fiabilidad: ocho escenarios superados; cero falsos saldos, dobles descuentos, pérdidas de procedencia, escrituras o totalizaciones no autorizadas. Cualquier fallo crítico bloquea la integración.
- Utilidad: en ambos casos positivos de uso conjunto (T01 y T02), reducción de al menos 25 % de acciones explícitas frente al flujo manual, contando confirmaciones nuevas; si la tarea no es equivalente, no comparar. No exigir reducción en casos negativos.
- Cobertura: registrar numerador y denominador de ocurrencias seleccionadas cuantificables, excluidas y pendientes; cero omisiones silenciosas. No extrapolar al corpus.
- Sostenibilidad: ninguna anotación masiva ni dependencia de un catálogo nuevo de equivalencias; coste humano real y utilidad humana pendientes si no evaluados. Una evidencia NE no acredita una puerta.
- Decisión: solo considerar integración CWI-04 tras resultados documentados y aprobación expresa. Si el beneficio no compensa la revisión adicional o requiere anotación generalizada, detener o reducir el alcance. No iniciar backend por anticipación.

## Arquitectura y exclusiones

Núcleo determinista, puro, local y separado de UI y persistencia; entrada y salida explícitas, sin dependencias de servicios externos, sin alterar Markdown ni proyecciones vigentes. El contrato permite evaluar en el futuro una API independiente si aparecen consumidores o requisitos reales de persistencia compartida.

Fuera de alcance: implementación CWI-02, cambios de esquema o navegación, modificaciones de las cinco aplicaciones, backend, sincronización, recomendador, RAG, optimización de menús, nutrición, seguridad alimentaria, clasificación de cocinabilidad, consumo de despensa, compras automáticas, ampliación del recetario y nuevas releases. No requiere cocinar las recetas. Una eventual v2.0.0 dependerá de resultados y decisión específica, no del nombre de esta etapa.

## Referencias

- [Kit de continuidad](./NOVACOQUINARIA_KIT_CONTINUITY.md)
- [Alcance de Planner](./ALCANCE_CULINARY_PLANNER.md)
- [Alcance de Shopping](./ALCANCE_CULINARY_SHOPPING.md)
- [Alcance de Pantry](./ALCANCE_CULINARY_PANTRY.md)
- [Resultados CKR-04A](./RESULTADOS_CKR_04A_COSTE_EDITORIAL.md)
