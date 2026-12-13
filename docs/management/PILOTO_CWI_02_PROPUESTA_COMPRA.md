---
id: DOC-CWI-02-PILOTO-2026
titulo: CWI-02 — Piloto local de propuesta de compra
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-13
---

# CWI-02 — Piloto local de propuesta de compra

## Alcance fijado

Conforme al [contrato CWI-01](./CONTRATO_CWI_01_DECISIONES_CULINARIAS.md), se contrasta una propuesta temporal para dos comidas planificadas. Corte documental: `bef5d1ff298dba5388619892b11ae28b46bfba44` (merge #439). Dos recetas, seis ocurrencias revisadas de 21 líneas de ingredientes; las otras 15 quedan fuera del fixture, no se califican como innecesarias. Los lotes y confirmaciones son sintéticos. No se modifica la fuente ni se prueba la preparación real.

| Receta | Posición base cero | Línea | Evidencia | Cantidad admisible |
|---|---:|---:|---|---|
| [REC-0157](../../01_Arroces/arroz_con_pollo_y_verduras.md) | 6 | 40 | 2 dientes de ajo | 2 dientes |
| REC-0157 | 7 | 41 | 3 cucharadas de aceite de oliva virgen extra | 3 cucharadas |
| REC-0157 | 8 | 42 | 900–1100 ml de caldo de pollo caliente, ajustables | No |
| [REC-0178](../../01_Arroces/arroz_seco_de_verduras_con_azafran.md) | 5 | 39 | 2 dientes de ajo picados | 2 dientes |
| REC-0178 | 6 | 40 | 3 cucharadas de aceite de oliva virgen extra | 3 cucharadas |
| REC-0178 | 7 | 41 | aproximadamente 800–900 ml de caldo de verduras caliente, ajustable según arroz y recipiente | No |

La identidad de compra del ajo se confirma para el caso concreto, antes de picarlo; no se generaliza una equivalencia de estados. El arroz de las fichas no se agrupa: su variedad y alternativas no se resuelven en este piloto.

## Resultado esperado y contraste

| Caso | Esperado |
|---|---|
| T01 | 4 dientes seleccionados menos 1 declarado = 3; dos procedencias |
| T02 | 4 dientes de dos entradas diferentes de la misma receta; selección duplicada rechazada |
| T03 | Identidad no confirmada, estado incompatible o identidad distinta: abstención |
| T04 | Caldo con intervalo y unidades incompatibles: sin saldo |
| T05 | Inventario desconocido o cero no confirmado: sin saldo; cero confirmado: 4 |
| T06 | Excedente: 0; lote repetido dentro o entre agrupaciones: rechazo |
| T07 | Documento alterado, factor distinto de uno o plato libre: no evaluable |
| T08 | Repetición determinista, cambio de snapshot o de lote invalida, cancelación sin escritura |

## Implementación experimental

`tools/experiment_cwi02.py`: catálogo acotado, verificación de bytes frente a Git, texto literal y posiciones, aritmética decimal, confirmaciones, exclusiones y agrupaciones, comprobación de vigencia por huella del contexto y comparación del resultado. No hay parser general, persistencia, interfaz ni transferencia. El cálculo se refiere únicamente a ocurrencias seleccionadas. La aptitud de los lotes no se evalúa.

`tools/test_cwi02.py`: ocho contrastes en el descubrimiento ordinario de unittest de Knowledge audit. Desde un clon con historial, ejecutar `python -m unittest discover -s tools -p 'test_cwi02.py' -v`. La verificación compara fuentes del commit fijado con las del árbol de trabajo; cualquier cambio en una fuente excluye sus ocurrencias. El primer contraste local sobre copias de las fuentes recuperadas verificó ocho pruebas; la comprobación de bytes mediante Git corresponde a CI.

## Límites y decisión

No se mide todavía ahorro de acciones, tiempo humano, frecuencia, coste editorial ni aceptación funcional; no se acredita la puerta de utilidad de CWI-03. No se extrapola a otras recetas, no se modifica Shopping ni Pantry, no hay release ni integración. Los resultados de CI y la evaluación diferencial se registrarán separadamente.
