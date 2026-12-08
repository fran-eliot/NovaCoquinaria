---
id: DOC-CKR-02-CONTRATO-2026
titulo: CKR-02 — Contrato operacional de requisitos culinarios
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-02 — Contrato operacional de requisitos culinarios

## Alcance y evidencias

La [decisión CKR-01D](./DECISION_ESTRATEGICA_POST_CKR_01.md) quedó integrada mediante #420. Fuente fijada: [38585920b3e802de011b97d36595eeecf54df93c](https://github.com/fran-eliot/NovaCoquinaria/commit/38585920b3e802de011b97d36595eeecf54df93c); los workflows de #420 finalizaron correctamente ([integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48097283936), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48097283625), [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48097283683)). El contrato es conceptual, no cambia el esquema publicado, recetas ni aplicaciones. Los ejemplos son lecturas manuales, no salida de un motor ni prueba doméstica.

Operación candidata: explicar los requisitos de una receta a su rendimiento de referencia, con decisiones pendientes y límites. Consumidor inicial candidato: Recipe Assistant, como bloque informativo de solo lectura junto a ingredientes, no nueva aplicación. Antes de interfaz, CKR-03 deberá contrastar una representación aislada y explicaciones textuales reproducibles. No decidir disponibilidad, compras definitivas, sustitución, seguridad, escalado, optimización de menú ni expansión automática de plantillas.

## Análisis de brechas y reutilización

| Capa | Disponible | Incremento mínimo propuesto |
|---|---|---|
| [Contrato de recetas](../specifications/knowledge/CONTRATO_DE_DATOS_DE_RECETAS.md) | Ocurrencia ordenada, raw/group/name, cantidad exact/range/qualitative/missing/ambiguous, resolución explícita o no resuelta, opcionalidad, localizadores, secciones/referencias | Conservar todo; distinguir aproximación y función semántica de cantidad sin modificar extractor; revisar evidencia contextual. |
| [Contrato de índice](../specifications/knowledge/CONTRATO_DEL_INDICE_DE_CONOCIMIENTO.md) | ID literal y posición base cero, fuente, recuperación textual e identidad explícita/candidata separadas | Consumir registro y huella; no usar coincidencia textual/candidata como hecho. |
| [CRM](./INVESTIGACION_REQUISITOS_CULINARIOS.md) | Árbol híbrido atom/all/any/choice/opaque; presencia, rol, qualifiers, conditions, quantity_scope shared/base, adaptación; partición de cobertura | Reutilizar árboles y validaciones; añadir capa explicativa con evidencia por afirmación, alcance de cantidad total/parcial y referencias a preparación. |
| CCE/CRR y [deuda](./DEUDA_REQUISITOS_CULINARIOS.md) | Abstención, anotaciones y reconocimiento experimental | Reusar evidencias, no promover propuestas automáticamente ni repetir reconocimiento global. |

El prototipo CRM (tools/experiment_culinary_requirements.py) exige huella de proyección, commit, posiciones y texto de líneas; valida tipos, profundidad, condiciones, aridad, roles y cantidades compartidas. Los fixtures tools/fixtures/requirements_reviewed_annotations.json y requirements_model_expectations.json están ligados a un corte histórico; no reutilizar sus posiciones o líneas sin verificar. Ejemplo C11 de caballa tiene líneas históricas 69–77; el corte actual tiene guarnición 71–79. Conserva choice con presencia desconocida, no obliga ni fija cardinalidad. El prototipo no valida significado completo de cada evidencia, no renderiza explicación ni representa asignaciones parciales. No se introduce otro árbol o extractor paralelo.

## Contrato conceptual

Entrada: registro de receta derivado, identidad literal, rendimiento original (texto y normalización existente), source_commit, ruta, huella de proyección y de fuente, ocurrencias y secciones/referencias; conjunto de anotaciones revisadas ligado a esa huella. Si no coincide la fuente, rechazar antes de explicar. La cobertura parcial se declara: las ocurrencias no revisadas siguen visibles como texto original sin clasificación adicional.

### Representación mínima (no es un esquema JSON aprobado)

| Elemento | Semántica y reglas |
|---|---|
| Fuente | ID/ruta/commit/huella; posición de ocurrencia cuando verificable, línea inicial/final, fragmento literal. Una afirmación contextual puede citar encabezado o paso adicional; no crear ocurrencia ficticia. |
| Nodo CRM | atom/all/any/choice/opaque, presencia y roles ya definidos. all exige componentes simultáneos solo si su presencia aplicable lo permite; any no implica exclusividad, choice conserva presencia/cardinalidad desconocida salvo evidencia; opaque no afirma requisito. |
| Cantidad | Reutilizar estado, min/max, unidad y raw; conservar aproximación. No sustituir intervalo por promedio, falta por cero ni transformar unidad doméstica sin evidencia. Normalización orientativa solo si explícita y compatible. |
| Alcance de cantidad | shared/base de CRM; extensión descriptiva total/part_of/adjustment con referencia local a la cantidad de origen. Una parte no añade una obligación cuantitativa nueva. No restar ni sumar si no hay total y partición explícitos. |
| Estado de producto | Qualifiers literales, por ejemplo cocido/escurrido; identidad explicit/unresolved/ambiguous del registro. No convertir candidato ni vínculo de Relaciones en identidad. |
| Condición | Scope presence/preparation/adjustment de CRM; texto literal y estado no evaluado salvo confirmación explícita. Preparación condicional no altera presencia del ingrediente. |
| Preparación referenciada | Destino e ID si verificados; uso explícito o referencia documental, dosis desconocida si no consta. No expandir ingredientes, asumir equivalencia o duplicar dosificación. |
| Afirmación | Clave local determinista, tipo (requisito, elección, opcional, condición, ajuste, referencia, desconocido), texto legible, nodos/ocurrencias y pruebas; estado documentada/revisada o desconocida con motivo. Una confirmación del usuario, si se incorpora en fase posterior, se distingue de la fuente y no la modifica. |

Salida: por receta, referencia y cobertura, bloques de requisitos explícitos, elecciones, opcionales, preparaciones/ajustes, desconocidos y referencias. Orden de origen dentro de bloques; no duplicar ocurrencias por pertenecer a un grupo; un nodo puede tener varias afirmaciones complementarias con misma evidencia. Preservar raw para consulta. No etiquetar como receta completa, disponible o probada. Si no existe representación revisada, mostrar texto de origen y motivo de abstención; no sustituir por respuesta generativa.

Validación previa: fuente y huellas coherentes, evidencia literal y destino verificables, posiciones válidas y partición sin solapamiento, referencias internas resolubles y sin ciclos de partes, partes compatibles con unidad/rol, árboles válidos según CRM. Rechazar contradicción, cantidad o identidad inventada, dosis de adaptación sin evidencia y elección tratada como all. Las ausencias, cardinalidad no especificada, condiciones no evaluadas y cantidades no determinadas son estados válidos, no errores.

## Seis ejemplos manuales de entrada y salida

Cada fila describe la afirmación esperada, no el resultado del extractor. Las cantidades normalizadas son lecturas manuales de unidades expresas; su presencia en la proyección se comprobará en CKR-03. La tabla de fuentes fija rutas y blobs; los rangos son líneas de ese corte. No es inventario completo de cada receta; el resto permanece como ocurrencias originales, no se declara cubierto.

| Caso | Evidencia de entrada (líneas) | Explicación esperada | Abstención o límite |
|---|---|---|---|
| C1 caballa | L60–61: dos lomos y pimienta blanca; L65–69,100,104–105: plantilla y glaseado gradual; L71–79: guarnición a elegir | Dos lomos en la fórmula, pimienta sin cantidad; preparar salsa teriyaki base, consumir parte ajustable; choice de cinco guarniciones | Cardinalidad/presencia de elección no determinada; dosis de salsa y pimienta desconocidas; no expandir plantilla ni atribuir dosis real. Referencia a PLA-0012, no identidad ingrediente. |
| C2 arroz caldoso | L31–40,50,56: champiñones o setas 250 g, caldo 1–1,1 l ajustable y reposición | any con 250 g compartidos, caldo intervalo 1–1,1 l de base, ajuste posterior condicionado por textura | No contar 250 g de cada seta ni fijar total de caldo en 1,05 l; no afirmar identidad confirmada a partir de Relaciones. |
| C3 gambas al curry | L32–41,47,51–52: 450 g peladas, descongelar si procede, salsa de pescado/cilantro opcionales, media lima o limón | Gambas requeridas, condición de preparación pendiente del estado; salsa pescado 1 cucharadita opcional, cilantro opcional sin cantidad; alternativa de ácido | No declarar gambas opcionales ni exigir descongelación universal; no cuantificar arroz de acompañamiento (L52) ni confundir vínculos de Relaciones con identidad. |
| C4 garbanzos al curry | L34–46,70,82–83: 650 g cocidos/escurridos, 300 ml coco sin azúcar, 200 g espinacas frescas o congeladas, 150–250 ml agua, entrada inicial 150 ml | Garbanzos requeridos en estado cocido/escurrido; alternativa de estado de espinaca con cantidad compartida; agua intervalo y cantidad inicial dentro del intervalo; curry ajustable; comino opcional | No equivaler 650 g secos ni contar 150 ml adicionales al intervalo; no determinar cuánto ajuste se hará. |
| C5 risotto | L34–42,54,78–80: 320 g arborio o carnaroli, 1 l caldo aproximadamente, vino 60 ml opcional; aceite total 2 cucharadas y uso de una | any arroz con cantidad compartida 320 g; caldo aproximado, no cifra exacta; vino opcional; una cucharada de las dos para saltear | No sumar dos arroces ni asumir un litro exacto; no agregar una cucharada extra ni convertir a ml sin evidencia. |
| C6 limonada | L22,27–30,34–36: 4 vasos, 850 ml total, reserva 100 ml, resto 750 ml, 50–75 g azúcar, hielo/menta opcionales | Agua total 850 ml, partes explícitas 100 y 750 ml; ajuste posterior separado; azúcar rango; hielo y menta opcionales | No sumar 850+100+750, no fijar 1 l como rendimiento exacto ni volumen por vaso; no escalar automáticamente vasos. |

Ejemplo de salida legible C6: «Agua: 850 ml en total (L28). Reservar 100 ml para disolver el azúcar (L34); los 750 ml restantes se incorporan después (L35). Ajuste posterior al gusto, cantidad no determinada (L36).» La suma de partes coincide con total declarado; no es una nueva compra. La explicación distingue hecho literal y relación de parte sin modificar la receta.

### Fuentes de diseño

| Caso | ID literal | Ruta | SHA blob |
|---|---|---|---|
| 1 | REC-0009 | `06_Pescados_y_Mariscos/caballa_japonesa.md` | `0b9a1e956bbfbad73c3cb25e58f566971cd2267b` |
| 2 | REC-0252 | `01_Arroces/arroz_caldoso_de_pollo_y_setas.md` | `5a33ef4c9fcf573be44624a33b893d814af9a8c8` |
| 3 | REC-0065 | `06_Pescados_y_Mariscos/gambas_al_curry_con_coco.md` | `8675e116da26680f0d3cbd140a5536977eb0a05e` |
| 4 | REC-0111 | `03_Legumbres/garbanzos_al_curry_con_coco_y_espinacas.md` | `59bc2b972ea617b73e2b29ccfef348342dcd4835` |
| 5 | REC-0156 | `01_Arroces/risotto_de_setas.md` | `c43a69bf6b825ef5a8dbc44e4e7fc1fbff8289e2` |
| 6 | REC-0087 | `09_Bebidas/limonada_casera.md` | `a2a503c651cc4f3876af14d69e9143e14baeb3eb` |

## Plan de contraste independiente CKR-03 (pendiente de aprobación)

Se fijan seis recetas adicionales; no forman parte de los ejemplos de diseño ni de la muestra CKR-01. Se comprobaron rutas y pasajes; expectativas previas al piloto. No ajustar las reglas con estos resultados; si se cambian tras ejecución, separar nueva iteración y nuevos casos reservados. No son muestra ciega para la persona que redacta este contrato ni prueba de generalización.

| Caso | ID literal | Ruta | SHA blob |
|---|---|---|---|
| 1 | REC-362 | `06_Pescados_y_Mariscos/salmon_teriyaki_al_horno_con_sesamo.md` | `794649dc9fa42c2788ddf337bda80981bd82ff48` |
| 2 | REC-0158 | `01_Arroces/arroz_meloso_de_calabaza_y_setas.md` | `e02de60b7a22d2f394ea49d0844bc08d95ffe91b` |
| 3 | REC-0174 | `02_Pastas/espaguetis_con_gambas_y_limon.md` | `bea12741f1f316a7d0670f2477a37e946906fcbf` |
| 4 | REC-0035 | `03_Legumbres/hummus_de_garbanzos.md` | `ae98f039f081daf4cd2e26d5f12f34bc76d30833` |
| 5 | REC-0220 | `04_Verduras/gazpacho_andaluz_de_tomate_y_pimiento.md` | `a3413dacdbeb0a2c37d286aabe28e317655bbc40` |
| 6 | REC-321 | `09_Bebidas/limonada_de_jengibre_y_romero.md` | `b5e00f27745a0e044a24412967f3b4dba632a0b1` |

| Familia | Positivo esperado | Negativo que debe rechazarse o no emitirse |
|---|---|---|
| Referencia / elección (R1 salmón) | L31–39,46–49,72: azúcar o miel 10 g compartidos; salsa preparada y distribuida, vínculo a plantilla | No añadir una segunda salsa completa por vínculo ni declarar dosis de cada pincelada |
| Rango / ajuste (R2 arroz meloso) | L40–41: caldo 950–1150 ml ajustable, tomillo opcional | No fijar 1050 ml ni hacer obligatorio el tomillo |
| Condición / opcionalidad (R3 espaguetis) | L34,38–39: gambas refrigeradas o descongeladas en frío, perejil/guindilla opcionales | No marcar gambas opcionales ni requerir descongelación si ya refrigeradas |
| Estado (R4 hummus) | L34,48: 400 g cocidos/escurridos, condición de ternura y revisión | No sustituir 400 g secos ni inventar equivalencia |
| Aproximación / parte (R5 gazpacho) | L36,38–39,47–49: ajo opcional, vinagre ajustable, agua 80–150 ml dividida sin dosis parciales | No fijar partes iguales ni declarar ajo obligatorio |
| Total / partes (R6 limonada jengibre) | L32,43–45: 750 ml total, 250 y 500 ml partes explícitas | No totalizar 1500 ml ni declarar cantidad de dilución adicional |

Cada familia incluye expectativa positiva y negativa fijadas. Negativos son afirmaciones prohibidas, no necesariamente entradas independientes: añadir pruebas sintéticas de huella errónea, posición inválida, solapamiento, cantidades incompatibles y evidencia alterada. Ejecutar en artefacto aislado, comparar explicación con estas expectativas y comportamiento base textual (no clasificador). Medir por afirmación: correctas, incorrectas críticas/no críticas, omitidas, abstenciones justificadas, afirmaciones con fuente verificada; contar ocurrencias cubiertas y opacas por receta. Exigir seis familias con al menos un positivo correcto, seis negativos no emitidos, cero afirmaciones críticas infundadas, 100% de afirmaciones emitidas con evidencia verificable y cero mutaciones de entradas. No autorizar salida productiva por este resultado.

## Coste y decisión de salida

Reutilización elevada para árboles, ocurrencias y evidencia; coste medio para renderizado y validaciones; alto para identidad global, automatización y mantenimiento masivo (excluidos). Los seis ejemplos indican viabilidad conceptual acotada, no prueba de que los datos proyectados sean suficientes. El principal esfuerzo editorial es localizar pasajes contextuales, revisar alcance y mantener la anotación ligada a fuente. En CKR-03 registrar minutos efectivos por ficha, número de afirmaciones y correcciones de revisión; comparar explicación con lectura manual original y tiempo de revisión. Si no reduce ambigüedad, requiere reanotación masiva o no aporta valor frente a texto, detener y reconsiderar conocimiento reutilizable.

Se recomienda aprobar exclusivamente el piloto aislado CKR-03 con la muestra reservada y expectativas anteriores. No se modifica el contrato publicado ni se implementa interfaz, backend, esquema productivo o release. La aceptación dinámica y culinaria no se atribuyen a este documento. v1.8.0 permanece vigente.
