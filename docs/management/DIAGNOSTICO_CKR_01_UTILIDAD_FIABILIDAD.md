---
id: DOC-CKR-01-DIAGNOSTICO-2026
titulo: CKR-01 — Diagnóstico dirigido de utilidad y fiabilidad
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-01B/C — Diagnóstico dirigido de utilidad y fiabilidad

## Alcance y método

Se mantiene la muestra de la [unidad A](./PROTOCOLO_CKR_01_UTILIDAD_FIABILIDAD.md), 15 recetas y 12 documentos relacionados, leídos en el corte 25c8eb7288c50cb69073140ffd32d2b8ef51ece6. La PR #418 quedó integrada en main (4d6602f7914596009b3e901b564ffe75b2a8e9fa), con [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48094375386), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48094375363) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48094375359) satisfactorios. No se han cocinado platos, ejecutado recorridos específicos de navegador ni generado proyecciones nuevas. Se contrasta Markdown y código del corte mediante inspección; los resultados operacionales son límites de diseño observados estáticamente, no resultados de ejecución. En cada caso, la prueba dinámica se mantiene NE. No estimar prevalencia en todo el recetario.

Entradas de cada escenario se declaran como supuestos de contraste, sin datos personales. R3/R2/R1/R0 se aplican a la necesidad concreta; en la columna operacional se valora el contrato observable en código, no una ejecución. En las operaciones no verificables estáticamente se conserva NE. Los controles positivos no implican validación gastronómica.

## Matriz de casos

| Caso | Entrada y necesidad | Conocimiento | Operación (inspección) | Evidencia, resultado esperado y límite observado |
|---|---|---|---|---|
| UC-01 | S07 y S09, cuatro raciones de cada una; seguir orden y punto | R2 | R2 | S07 Ingredientes/Elaboración: 320 g arroz, 350 g setas, caldo aproximado, incorporación gradual; S09 Ingredientes/Elaboración: 600 g patata, 6 huevos, aceite recuperable. Las instrucciones son legibles pero el punto y la cantidad efectiva requieren juicio. Assistant guía pasos; no calcula textura ni aceite consumido. |
| UC-02 | S01 2→4 raciones; S06 4→8 vasos; S15 8→4 raciones | R2 | R2 | S01 Ingredientes: 400 g de carne de referencia → 800 g; no implica duplicar toda la salsa K01. S06 agua total 850 ml → 1700 ml, incluye reserva de 200 ml; rango azúcar 50–75 → 100–150 g como cálculo aritmético, no garantía. S15 200 g harina → 100 g, 3 huevos → 1,5, molde 22 cm no escalable por regla lineal. scalingBasis exige ración/porción exacta; scaleIngredient solo unidades admitidas exactas y conteos enteros. No se presume que el extractor entregue los valores esperados. |
| UC-03 | S04: consultar cocción y ligado; S07: consultar control de arroz | R3 | R2 | S04 declara K03/K04 y acabado fuera del fuego; K03 patrón y K04 reserva de agua. S07 relata adición gradual y textura; el vínculo a técnica específica no queda acreditado por K04 (pasta). Buscar por título o menciones en Explorer no equivale a recuperar una técnica por intención. Fuente y enlaces permiten lectura humana. |
| UC-04 | S03 vs S15 y S11 vs S13; distinguir formulaciones | R3 | R2 | S03 Descripción/Experiencia: textura húmeda sin impulsor frente a S15 miga aireada con 12 g de levadura química; K07 distingue estructura. S11 curry amarillo, 600 g pollo y 400 ml coco frente a S13 verde con pasta 1–2 cucharadas y verduras; K09 es patrón, no equivalencia. Comparación manual; no hay operador comparativo documentado en búsqueda textual. |
| UC-05 | Inventario ficticio: caballa, garbanzos secos, 400 ml coco, gambas, arroz; determinar faltantes de S02/S10/S12 | R1 | R1 | S02 salsa K02 y guarnición a elegir, no todas obligatorias; S10 exige 650 g cocidos y escurridos, presencia seca no acredita disponibilidad equivalente; S12 300 ml leche coco y 450 g gambas, salsa pescado opcional. K11 distingue producto. Pantry transfiere términos; Explorer devuelve menciones AND, no faltantes, cantidades ni compatibilidad. Abstenerse de afirmar cocinabilidad. |
| UC-06 | S02, S08, S12: distinguir elección, ajuste y condición | R2 | R1 | S02 Guarnición cinco opciones y salsa ajustable; S08 Ingredientes 1–1,1 l caldo ajustables y setas alternativas; S12 salsa pescado opcional y preparación de gambas condicionada al producto. Deben preservarse roles y alcance. La recuperación textual no los representa como lógica de requisitos. |
| UC-07 | Menú S10+S11+S12 en rendimientos de fuente; compra de leche de coco | R2 | R2 | 300+400+300 = 1000 ml nominales de coco, sujetos a confirmar producto y selección; K11 diferencia leche y otras formulaciones. No unir automáticamente curry seco/pasta ni fresco/congelado. Shopping transfiere ocurrencias seleccionadas con posición/commit y sugerencia de escalado solo si procede; Planner registra comidas, no genera agregación. La suma es contraste manual, no salida de aplicación. |
| UC-08 | S05 y S14 para una comida futura; identificar dependencias | R3 | R2 | S05 remojo 8–12 h, cocción 75–120 min o más; variante conserva cambia proceso (K05/K06). S14 35 min activos, fermentación 75–120, reposo 30–45, horno 45–60, enfriado mínimo 2 h; K08 señales de expansión. No sumar como total exacto ni inferir hora de inicio sin supuestos. Planner registra fecha/comida, Assistant pasos; no cronograma de dependencias. |
| UC-09 | S01, S02, S11, S13: localizar bases reutilizables | R3 | R2 | S01 referencia salsa china K01 sin dosis consumida; S02 K02 glaseado ligero; S11 aplica K09 explícitamente; S13 enlaza K10, no afirma aplicar K09. Recuperación por navegación y lectura; un enlace no es una instancia operacional ni autoriza copiar cantidades. |
| UC-10 | S08 y cuatro currys S10–S13: comparar proporciones y contexto | R2 | R2 | S08 arroz/caldo ajustable, K12 reposición por textura; S10 650 g garbanzo cocido/300 ml coco, S11 600 g pollo/400 ml, S12 450 g gambas/300 ml, S13 600 g pollo/400 ml. K09/K10 distinguen pasta y especias, momento de proteína y ajuste; K11 producto. Proporciones descriptivas no universales: no equiparar masas ni dilución. |
| UC-11 | S01/S02/S03/S09: distinguir experiencia de formulación | R3 | R2 | S01 recuerda dos hamburguesas de 200 g, no dos asiáticas; S02 valoración satisfactoria sin dosis/tiempos reales; S03 experiencia negativa con lemon curd diluido, alternativa mermelada por contrastar; S09 pendiente explícita. Explorer dispone de prepared/pending/unknown pero no se verificó proyección por ficha; una etiqueta no transmite todos los matices. |
| UC-12 | Nota hipotética no confirmada S03 y S01, sin fecha, conservar mejor versión | R3 | R2 | S03 Experiencia/Variantes y S01 Estado de experiencia. feedbackMarkdown exige status explícito, ID/ruta/commit y fecha solo confirmada; separa resultado, diferencias, preferencia y propuesta. Simulación editorial: no sustituir fórmula por propuesta, no sobrescribir experiencia. Exportación no modifica fuente, requiere revisión humana. |

Resultado documental: 6 casos R3, 5 R2 y 1 R1 en conocimiento (UC-03/04/08/09/11/12; UC-01/02/06/07/10; UC-05). Contraste estático operacional: 10 R2, 2 R1; ejecución específica 12 NE. No agregar estos niveles como nota de cocinabilidad.

## Limitaciones y oportunidades

| ID | Tipo | Evidencia | Impacto / riesgo | Dependencia y oportunidad |
|---|---|---|---|---|
| L01 | SEM | UC-05/06, S02/K02, S08/S12 | alto/alto | Representar elección, opcionalidad, ajuste y alcance sin inferir obligatoriedad; reutilizar CRM y deuda DR-02. |
| L02 | SEM/DAT | UC-05/07, S05/S10, K05/K06/K11 | alto/alto | Identidad y estado de producto (seco/cocido, escurrido, pasta/polvo); equivalencia solo si explícita. |
| L03 | REL | UC-09, S01/S02/S11/S13, K01/K02/K09/K10 | alto/medio | Distinguir referencia, aplicación explícita, analogía y dosis consumida; recuperar bases reutilizables sin expandirlas automáticamente. |
| L04 | SEM/FUN | UC-02/07, S06/S15, scaling y Shopping | medio/medio | Mantener abstención para rangos, conteos fraccionarios, vasos, molde y cantidades anidadas; no duplicar escalado existente. |
| L05 | REL/FUN | UC-08, S05/S14/K08 | alto/medio | Orden, espera, condiciones y duración relativa; no sumar tiempos incompatibles. |
| L06 | EVI | UC-11/12, S01–S03/S09 | alto/alto | Procedencia por afirmación; separar formulación, recuerdo y propuesta; revisión editorial posterior a nota. |
| L07 | FUN | UC-03/04/09/10, Explorer | medio/medio | Consultas guiadas sobre relaciones y diferencias; no reemplazar búsqueda textual ni prometer equivalencias. |
| L08 | DAT/FUN | UC-07, Shopping/Planner/Pantry | alto/alto | Agregación por identidad/unidad confirmadas; selección explícita, sin mutar inventario ni prometer atomicidad. |
| L09 | ED/EVI | UC-01/02, S01/S07/S09 | medio/medio | Dosis ajustables y puntos finales son información legítima; completar solo si necesidad demostrada y evidencia suficiente. No hay corrección masiva propuesta. |

Los impactos se refieren a bloqueo o intervención en los casos evaluados. Riesgo alto implica posibilidad de conclusión engañosa con consecuencias prácticas o de pérdida de evidencia; medio, resultado revisable con intervención. No son recuentos de incidencias del corpus.

## Síntesis y controles

- Control positivo: cantidades nominales, texto de técnica y relaciones explícitas permiten decisiones manuales útiles. El escalado conservador y la exportación de observaciones ya aportan valor; no deben reconstruirse.
- La mayor brecha transversal observada está entre el significado de una ocurrencia o relación en Markdown y su interpretación operacional. La búsqueda de menciones no es un motor de requisitos. La alternativa de producto seco/cocido y el alcance de una preparación no son simples sinónimos.
- Las bases son un activo diferencial: K01/K02 describen roles y proporciones orientativas; K03/K04 distinguen ligado y cocción; K05/K06 separan patrones seco/cocido; K07/K08 describen señales de ejecución; K09/K10 contienen patrón y condiciones de curry; K11 distingue productos; K12 controla textura. No convertir automáticamente toda la plantilla en lista de compras.
- No se atribuye un error a cada campo desconocido ni se propone cambiar recetas. La información ajustable puede ser mejor conocimiento que una cifra inventada.
- Reutilizar [deuda de requisitos](./DEUDA_REQUISITOS_CULINARIOS.md), resultados RPC y contrato de datos antes de diseñar otra extracción. CKR-01D deberá comparar A–E y determinar si un piloto dirigido puede demostrar valor frente a los resultados modestos de CCE/CRM/CRR. No se selecciona todavía un motor ni se autoriza CKR-02.

## Referencias técnicas

Inspección estática del mismo corte: [escalado](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/recipe-assistant-scaling.mjs), [búsqueda](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/culinary-explorer-search.mjs), [transferencia Pantry](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/culinary-pantry-transfer.mjs), [transferencia Shopping](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/culinary-shopping-recipe-transfer.mjs), [modelo Shopping](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/culinary-shopping-model.mjs), [modelo Planner](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/culinary-planner-model.mjs), [feedback](https://github.com/fran-eliot/NovaCoquinaria/blob/25c8eb7288c50cb69073140ffd32d2b8ef51ece6/assets/recipe-assistant-feedback.mjs). La aceptación histórica v1.8.0 no sustituye pruebas nuevas.

## Inventario de fuentes fijadas

| Caso | Ruta | SHA del blob |
|---|---|---|
| S01 | `05_Carnes/hamburguesa_asiatica.md` | `9dea09f32f83efbbe2f01414a4fc4b4e0b54f191` |
| S02 | `06_Pescados_y_Mariscos/caballa_japonesa.md` | `0b9a1e956bbfbad73c3cb25e58f566971cd2267b` |
| S03 | `08_Postres/pastel_de_manzana.md` | `43e9435844ac70ee88801b1f93516338a5629819` |
| S04 | `02_Pastas/espaguetis_a_la_carbonara.md` | `48539d37c62082adee18b657258af0a3645cb642` |
| S05 | `03_Legumbres/alubias_estofadas.md` | `4336411813795c4216167c40c2220cda1e8a5f04` |
| S06 | `09_Bebidas/limonada_casera.md` | `a2a503c651cc4f3876af14d69e9143e14baeb3eb` |
| S07 | `01_Arroces/risotto_de_setas.md` | `c43a69bf6b825ef5a8dbc44e4e7fc1fbff8289e2` |
| S08 | `01_Arroces/arroz_caldoso_de_pollo_y_setas.md` | `5a33ef4c9fcf573be44624a33b893d814af9a8c8` |
| S09 | `04_Verduras/tortilla_de_patatas_y_cebolla.md` | `1265a1e483d5dd871603b8ff5178b9b270528dd8` |
| S10 | `03_Legumbres/garbanzos_al_curry_con_coco_y_espinacas.md` | `59bc2b972ea617b73e2b29ccfef348342dcd4835` |
| S11 | `05_Carnes/curry_amarillo_de_pollo.md` | `07844ba7268b736fe9e09e9d4bc030fa65d0b9b6` |
| S12 | `06_Pescados_y_Mariscos/gambas_al_curry_con_coco.md` | `8675e116da26680f0d3cbd140a5536977eb0a05e` |
| S13 | `07_Cocina_Asiatica/curry_verde_de_pollo.md` | `c4808d32b7e79b14c1eb3135f06a1a55979779e0` |
| S14 | `10_Horno/broa_gallega_de_maiz_y_centeno.md` | `fc82bea616d5b916152505d556bdd01897233405` |
| S15 | `08_Postres/bizcocho_de_yogur.md` | `543140444a13f37b036a270b474e89b53b868528` |
| K01 | `12_Plantillas/02_Salsas/salsa_china_base.md` | `111b8825213fd74096c89d4bb6fddaf885db6955` |
| K02 | `12_Plantillas/02_Salsas/salsa_teriyaki_base.md` | `3d95b79fae0b27c5348b4f2c4005b5d4e9157647` |
| K03 | `12_Plantillas/04_Cocciones/pasta_con_salsa.md` | `f48882ada508902f3c52f4711a80e7d53d7fc11a` |
| K04 | `00_Bases/03_Tecnicas/cocer_pasta.md` | `296dd0c40450b1e4bb177c968b52b00fc453e132` |
| K05 | `12_Plantillas/04_Cocciones/guiso_de_legumbres.md` | `a73429a97de31d8b40b69123768a162f43c36d10` |
| K06 | `00_Bases/03_Tecnicas/cocer_legumbres.md` | `3c048732f50249f5be8c27c01375f4d7417a71f9` |
| K07 | `00_Bases/03_Tecnicas/hornear_bizcochos.md` | `687162b8e46037cbca9dd4198bc86faaf1eaef0b` |
| K08 | `00_Bases/03_Tecnicas/fermentar_masas_hidratadas.md` | `26e7a0873c95fc059cde8108df2ad44dcd780f9f` |
| K09 | `12_Plantillas/04_Cocciones/curry_base.md` | `3581e96f5a9a79a57cb2d8c2c95f0312fdf263ea` |
| K10 | `00_Bases/03_Tecnicas/cocinar_curry.md` | `60159b6bd63d3d9e8ce879d9f73498c241f5b112` |
| K11 | `11_Despensa/13_Bases_Culinarias/leche_de_coco.md` | `e8b93330608fa26f76483111ad6ade211a2bcc5e` |
| K12 | `00_Bases/03_Tecnicas/controlar_arroz_meloso_y_caldoso.md` | `309e17ae7c28df69414745a572bfa4c5c9d2701b` |

La release vigente sigue siendo v1.8.0. Esta revisión no modifica fuentes culinarias ni aplicaciones.
