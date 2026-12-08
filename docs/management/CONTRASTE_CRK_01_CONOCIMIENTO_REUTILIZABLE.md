---
id: DOC-CRK-01-2026
titulo: CRK-01 — Contraste documental del conocimiento reutilizable
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-01 — Contraste documental del conocimiento reutilizable

## Corte y método

La [definición CRK](./DEFINICION_CULINARY_REUSABLE_KNOWLEDGE.md) quedó integrada mediante [#427](https://github.com/fran-eliot/NovaCoquinaria/pull/427) en ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69. Los tres workflows concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48121202669), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48121202738) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48121202819).

Corte fijo: mismo commit. Se seleccionaron once recetas mediante el listado de referencias resueltas y una receta de contraste sin enlace entrante a los destinos de la familia de arroz (incluida en las once). Selección dirigida, no ciega ni aleatoria; varias fichas ya se habían estudiado en CKR. Se fijaron los IDs/rutas antes de examinar los pasajes de elaboración; la expectativa por familia es localizar ejemplos diferenciables sin afirmar aplicación por el mero enlace. Se conserva el caso sin enlaces inversos de PLA-0213; no se sustituye por un destino más conectado. Comparación documental asistida, no navegación dinámica, ensayo de usuario o prueba de cocina.

## Destinos canónicos y resultados inversos

Consulta sobre build_projection: seleccionar referencias con status resolved y target_id en los siete destinos, contar ocurrencias y recetas distintas por destino. La tabla incluye todo el snapshot, no solo la muestra. Las huellas identifican los bytes de los destinos en ese corte.

| ID | Ruta | Recetas / enlaces | SHA-256 |
|---|---|---:|---|
| TEC-0009 | 00_Bases/03_Tecnicas/cocer_legumbres.md | 42/42 | aeeddefc25463e6277db4c04db46575e20356418bda6a6d7d1fa476f9d943239 |
| PLA-0005 | 12_Plantillas/04_Cocciones/guiso_de_legumbres.md | 13/13 | 089dcd2eb6699435ca7e7f0206cc0071aa8387ca4caf964e98897b907f20d958 |
| TEC-0004 | 00_Bases/03_Tecnicas/cocinar_curry.md | 8/11 | ffb40d76be4d767336d08edf365a42847d523bbf39b8412350a26ecca4c13f42 |
| PLA-0002 | 12_Plantillas/04_Cocciones/curry_base.md | 2/4 | 8d22e9bd43352814cd16b0d8550022c3788e631f908ee8a8171f6a6eb5b4c584 |
| TEC-0030 | 00_Bases/03_Tecnicas/controlar_arroz_meloso_y_caldoso.md | 6/6 | e335d007e7629302c8fbbf0945c6b98f9bb5ad1c8a6c740a7f3565d1ab29a418 |
| PLA-0213 | 12_Plantillas/05_Arroces/arroz_meloso_o_caldoso_base.md | 0/0 | f870588b997ba0d40a68962215024fdb81834675c2234d097b4717ad7710f03e |
| PLA-0012 | 12_Plantillas/02_Salsas/salsa_teriyaki_base.md | 2/3 | 60aa09c39a6b1e62b0b548de390f9c9ebbc409cf58aa27c2681a9366097f2c6c |

## Muestra y evidencia

Las referencias de esta tabla son receta → destino, localizadas por línea según la proyección y contrastadas con Markdown. Todas están resueltas. Distinguir declaración explícita de aplicación (D), referencia operativa en ingredientes/preparación (O) y relación documental (R); son categorías de lectura de la evidencia, no nuevas aristas semánticas ni clasificación automática.

| Familia | ID y ruta de receta | Referencias y contexto |
|---|---|---|
| Legumbres | REC-0032 · 03_Legumbres/lentejas_estofadas_con_verduras.md | TEC-0009 L125, PLA-0005 L126 (R) |
| Legumbres | REC-0033 · 03_Legumbres/garbanzos_con_espinacas.md | TEC-0009 L114, PLA-0005 L115 (R) |
| Legumbres | REC-0035 · 03_Legumbres/hummus_de_garbanzos.md | TEC-0009 L110 (R) |
| Curry | REC-0017 · 05_Carnes/curry_amarillo_de_pollo.md | PLA-0002 L28 (D), L197 (R) |
| Curry | REC-0023 · 05_Carnes/curry_verde_de_pollo.md | PLA-0002 L22 (D), L520 (R); TEC-0004 L22 (D), L150/330/515 (otras referencias, no nuevas aplicaciones) |
| Curry | REC-0071 · 07_Cocina_Asiatica/curry_verde_de_pollo.md | TEC-0004 L57 (R) |
| Arroz | REC-0252 · 01_Arroces/arroz_caldoso_de_pollo_y_setas.md | TEC-0030 L74 (R) |
| Arroz | REC-0179 · 01_Arroces/arroz_meloso_de_bacalao_y_espinacas.md | TEC-0030 L110 (R) |
| Arroz | REC-0158 · 01_Arroces/arroz_meloso_de_calabaza_y_setas.md | Sin enlace a TEC-0030/PLA-0213 en receta |
| Teriyaki | REC-0009 · 06_Pescados_y_Mariscos/caballa_japonesa.md | PLA-0012 L67 (O), L154 (R) |
| Teriyaki | REC-362 · 06_Pescados_y_Mariscos/salmon_teriyaki_al_horno_con_sesamo.md | PLA-0012 L72 (R) |

19 ocurrencias, 13 pares únicos, 10 recetas con referencias dirigidas; una sin ellas. Las rutas y líneas son reproducibles en el commit fijado. Huellas SHA-256 de las recetas:

| ID | SHA-256 |
|---|---|
| REC-0032 | fe80815711dc909204dbd5c61c9f46ed49e71b061c989491fde5d254778a1f3d |
| REC-0033 | 2377d093a58ae5ead5ba4f94d3d88faefca34d30bdf482538d7cb94c5ae19f95 |
| REC-0035 | 33506a174d20d5f88dd4e944019b98ebfaeb111367284fd90932dc445459194a |
| REC-0017 | 17b2b007ea772da55e9dc5cfaa32df31939c34c5e6edfa406c3905aeff2f99d3 |
| REC-0023 | ed61f9c4f9a918b891d1b7ae138df5f708dfb7d69f4461f954cc7e87068e3525 |
| REC-0071 | 6fe410186014abc70451993d1fac405a4265d2c0687669ea89e583dfdd1d0033 |
| REC-0252 | 09bb3574a5dc58a938fe5574296f8f09ceac6a308ec1d054802ba53226d86f85 |
| REC-0179 | d0aafc2e3c13d70a671b92124ee5ab44a24c409e49ac721279e18eea71fa69e2 |
| REC-0158 | 604f3668e4e63122d6ef28c00cd162e57964664e6dfd0f014208a50ab37039a0 |
| REC-0009 | b6455d0b823ea2b08e0d597c2dd0ccfde3195ad32b3ab77b5b59d58794be4338 |
| REC-362 | 1bd89854c14d5fd16a6be03480e8e75955322dc5e12dd4c19b376b317def5ea5 |

## Contraste por necesidad

| Familia | Evidencia y comparación | Límite y mejora de consulta |
|---|---|---|
| Legumbres | PLA-0005 distingue patrón seco (L57–68) y cocido (L69–79). REC-0032 L34,67–75 parte de lentejas secas; REC-0033 L34,62–76 incorpora garbanzos cocidos tarde. Hummus L34,48,58 parte de cocidos con eventual recocción, no de secos. | Los tres enlaces a cocer legumbres no prueban cocción desde seco. Mostrar contexto y ejemplos diferenciables desde plantilla/técnica; no transferir tiempos ni dosis. |
| Curry | TEC-0004 L69–178 describe capas, desarrollo de mezcla, líquido y cocción suave; REC-0017 L28 y REC-0023 L22 declaran uso de PLA-0002, segunda además de TEC-0004. REC-0071 enlaza en Relaciones. | Distinguir declaraciones de uso de enlaces; recetas de curry verde con títulos próximos e IDs diferentes no son equivalentes. No deducir mismo producto ni dosis. |
| Arroz | TEC-0030 L29–37 y 59 separa control de líquido y texturas; REC-0252 L37,49–56 conserva caldo abundante; REC-0179 L41,64–72 busca melosidad e incorpora pescado al final. REC-0158 L62–76 describe reposición y textura. PLA-0213 L36–46 distingue ambos destinos. | PLA-0213 L60–61 enlaza a REC-0158 y REC-0252, pero ninguna enlaza a ella; L65 niega equivalencia de cantidades. TEC-0030 L53 enlaza a REC-0158 sin reciprocidad. Consulta debe incluir dirección y no fabricar arista inversa semántica. |
| Teriyaki | PLA-0012 L55–93 describe roles y patrón. REC-0009 L65–69 pide versión ligera de plantilla, dosis no fijada; L104–105 glaseado parcial. REC-362 L32–37,46–49 documenta formulación y reducción propia y enlaza plantilla en L72. | Comparar ejemplos sin afirmar misma formulación ni atribuir al recuerdo doméstico de caballa cantidades que no se recuperaron (L36,69). |

Resultado: cuatro familias con ejemplos localizables y diferencia culinaria explícita. El valor diferencial estimado es navegación inversa y comparación contextual, no una nueva interpretación automática. El índice de recetas conserva referencias y Assistant muestra enlaces directos a técnicas; hoy la navegación desde un destino depende de listas Markdown mantenidas manualmente o consulta del grafo genérico, sin agrupación inversa por receta con todas las evidencias. No se midió ahorro humano ni se ejecutó una nueva interfaz.

## Negativos dirigidos

| Control | Entrada y expectativa | Resultado documental |
|---|---|---|
| N1 | REC-0033 → TEC-0009: relación no implica cocción desde seco | Correcto: L114 relación, L34 y L64 cocidos |
| N2 | Consulta «curry verde de pollo» sin ID inequívoco: no fusionar identidad | Correcto: REC-0023 y REC-0071 son IDs/rutas distintos; resolver por ID o pedir selección. Es un caso de identidad de consulta ambigua, no un enlace roto observado. |
| N3 | REC-0009 → PLA-0012: no convertir proporción orientativa en dosis | Correcto: L69 y L104–105 no fijan cantidad aplicada |
| N4 | REC-0158 sin enlace saliente a TEC-0030: no afirmar ausencia de uso ni crear enlace | Correcto: L62–76 describen técnica y TEC-0030 L53 enlaza en sentido contrario |

4/4 contrastes documentales; cero usos o equivalencias falsos en las respuestas propuestas. No son pruebas automatizadas de un nuevo motor. El control de identidad no resuelta deberá incluir además un ID inexistente y un destino con identidad ausente simulados en CRK-02/03.

## Decisión

Proponer CRK-02 como contrato mínimo de consulta documental bidireccional, no como motor de inferencia:

- Reutilizar registros y enlaces extraídos, sin anotaciones por receta. Para destinos reutilizables, considerar extraer también enlaces salientes mediante el mismo analizador y resolver identidad por ID y ruta.
- Separar explícitamente «recetas que referencian este documento» y «recetas enlazadas desde este documento»; una coincidencia en ambos sentidos no prueba aplicación. Agrupar por ID literal y conservar todas las ocurrencias/ubicaciones.
- Mostrar sección, fragmento literal, fuente, dirección y destino verificables; no etiquetar D/O/R automáticamente sin evidencia y contrato específico. Conservar desconocido, ausencia y colisiones.
- La primera interfaz candidata es Explorer, no una sexta aplicación; validar primero consulta reproducible y negativa reservada. No cambiar fuentes ni aceptar integración productiva.

Se satisface la puerta documental de CRK-01 con la salvedad de que PLA-0213 tiene cero entradas: el caso demuestra la necesidad de dirección explícita, no cobertura completa. CRK-02 requiere aprobación independiente. No se autoriza CRK-03/04 ni nueva release.
