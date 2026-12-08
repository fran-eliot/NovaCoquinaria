---
id: DOC-CKR-04A-RESULTADOS-2026
titulo: CKR-04A — Resultados de evaluación documental y sostenibilidad
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-04A — Resultados de evaluación documental y sostenibilidad

## Alcance y método

El [protocolo prospectivo](./PROTOCOLO_CKR_04A_COSTE_EDITORIAL.md) quedó integrado mediante [#425](https://github.com/fran-eliot/NovaCoquinaria/pull/425) en 7021c7abc2251197d1695a93bb2b5443c45a5172. Los tres workflows concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48117420623), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48117420301) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48117420260).

Se ejecutó una comparación documental asistida sobre el snapshot fijado d27687ff3fc7fcfb947f93da611893d4c0139d41, con exposición previa a las fichas y un único evaluador. Se leyeron los pasajes originales, se contrastaron con posiciones de la proyección y se redactaron borradores aislados de explicación, sin consultar anotaciones históricas. No se realizó un ensayo ciego, una evaluación por usuarios independientes ni una prueba de cocina. No se agregaron anotaciones al fixture ni se validó un nuevo informe CKR-03 completo; los borradores son un contraste conceptual de CKR-02.

## Fuentes verificadas

| Caso | ID | SHA-256 |
|---|---|---|
| C1 | REC-0009 | b6455d0b823ea2b08e0d597c2dd0ccfde3195ad32b3ab77b5b59d58794be4338 |
| C2 | REC-0252 | 09bb3574a5dc58a938fe5574296f8f09ceac6a308ec1d054802ba53226d86f85 |
| C3 | REC-0111 | 68776594ef40c6c74ba4fc7f2326157fe5cea80cd25a8b7f69048d448b1e4db9 |
| C4 | REC-0017 | 17b2b007ea772da55e9dc5cfaa32df31939c34c5e6edfa406c3905aeff2f99d3 |
| Referencia C1 | PLA-0012 | 60aa09c39a6b1e62b0b548de390f9c9ebbc409cf58aa27c2681a9366097f2c6c |

Rutas según el protocolo; la referencia es 12_Plantillas/02_Salsas/salsa_teriyaki_base.md. No se expanden sus cantidades.

## Comparación documental

| Caso | Lectura base y evidencia | Consulta del borrador y contraste | Utilidad diferencial estimada |
|---|---|---|---|
| C1 | L65–69, 73–79, 90, 104–105: «A elegir», cinco guarniciones; salsa de plantilla orientativa y glaseado parcial. | Choice de cardinalidad y obligatoriedad no determinadas; referencia a preparación ligera, sin dosis ni reparto calculados. Evita tratar cinco opciones como requisitos simultáneos y confundir proporción de plantilla con dosis. | Sí |
| C2 | L37, 49–50, 56: «1–1,1 litros de caldo de pollo caliente, ajustables» y adición «si hiciera falta». | Intervalo original y reposición condicionada; cantidad adicional y volumen final desconocidos. No suma una segunda dosis ni fija un promedio. Integra ingrediente y elaboración. | Sí, localizada |
| C3 | L34, 36, 52, 74, 82: garbanzos cocidos y escurridos; espinacas frescas o congeladas; enjuague si procede y condición para congeladas. | 650 g en estado cocido/escurrido; 200 g de espinacas en estado alternativo, no dos cantidades; condición de preparación no evaluada. La información ya es explícita y legible. | Principalmente presentación |
| C4 | L48, 59, 66–70, 80, 92, 97, 103, 105: alternativa de pollo; azúcar, cilantro y lima opcionales; arroz bajo «Opcional» pero servicio «Servir acompañado de arroz basmati recién cocido». | Cantidad compartida de 600 g para pechuga o contramuslo; azúcar, cilantro y lima opcionales; presencia del arroz indeterminada por tensión entre secciones. No se inventa una obligación ni se resuelve editorialmente la discrepancia. | Sí |

Las respuestas conservan incertidumbres ya detectables en la lectura base; no se observó un error crítico en los borradores tras el contraste asistido. No se demuestra una reducción real de errores de usuarios ni se atribuye a un motor automático. C4 identifica una limitación semántico-editorial concreta, no justifica corregir unilateralmente la formulación.

| Caso | Posiciones revisadas (base cero) | Cobertura | Bloques documentales |
|---|---|---|---:|
| C1 | 2–7 | 6/8 | 2 |
| C2 | 6 | 1/10 | 1 |
| C3 | 0, 2 | 2/13 | 2 |
| C4 | 0, 8, 11–13 | 5/14 | 4 |
| Total | — | 14/45 | 9 |

Se verificaron correspondencia de posiciones con líneas de ingredientes y ausencia de solapamiento. Las 31 ocurrencias restantes quedan fuera del contraste. Los bloques no son afirmaciones ejecutables certificadas. Abstenciones explícitas: cardinalidad y presencia de guarnición, distribución y dosis de salsa, reposición de caldo, presencia de arroz. No se contabilizan como errores. No se registró una corrección posterior de los borradores; no hubo revisión independiente.

## Mantenimiento simulado

Se utilizó la función select de CKR-04A con borradores aislados y la proyección original; únicamente se sustituyeron bytes en memoria en el lector de fuente, sin editar el repositorio. Los cuatro cambios rechazaron la explicación; al restaurar bytes originales se recuperó la salida original.

| Caso | Cambio formal | Cambio de significado | Rechazo |
|---|---|---|---|
| C1 | «A elegir:» → «A elegir (guarnición):» | «A elegir:» → «Todas las guarniciones:» | 2/2 |
| C2 | «ajustables;» → «ajustables según textura;» | «1–1,1 litros» → «2–2,1 litros» | 2/2 |

El primer cambio de cada par conserva intención; el segundo requeriría revisar choice y cantidades respectivamente. La recuperación comprobada es por restauración de bytes, no por reconstrucción de anotaciones revisadas sobre el nuevo significado; esa parte del criterio queda NE. No se simula la preparación real.

## Costes y puertas de decisión

Registro de sesión asistida (UTC, 08-12-2026): extracción de pasajes y huellas 17:30:03; proyección y posiciones 17:30:09–17:30:12; elaboración y contraste de borradores entre esa entrega y 17:30:34; verificación de posiciones y simulaciones 17:30:34–17:30:38. Las marcas son de sesión, no tiempos humanos activos ni tiempos comparables por caso. Proyección automática 3,453 s y comprobación automática de posiciones/abstenciones 0,029 s medidos con reloj monotónico. No representan esfuerzo editorial.

| Caso | Lectura base | Búsqueda | Anotación | Revisión | Corrección | Consulta | Mantenimiento |
|---|---|---|---|---|---|---|---|
| C1 | NE | NE | NE | NE | NE | NE | NE |
| C2 | NE | NE | NE | NE | NE | NE | NE |
| C3 | NE | NE | NE | NE | NE | NE | No aplica |
| C4 | NE | NE | NE | NE | NE | NE | No aplica |

Todas las columnas son segundos humanos activos; no se pueden aislar en esta evaluación asistida. No procede calcular mediana, ahorro, frecuencia o punto de equilibrio.

| Puerta del protocolo | Resultado |
|---|---|
| Fiabilidad | Sin errores críticos observados en el contraste documental; revisión humana independiente NE |
| Utilidad | 3/4 casos con beneficio semántico diferencial estimado; no aceptación humana |
| Mantenimiento | 4/4 rechazos correctos; recuperación por restauración; reanotación sobre fuente modificada NE |
| Coste | NE; sin medición humana comparable ni frecuencia de consulta |

## Disposición estratégica propuesta

No se acredita sostenibilidad para integración productiva. Conservar CKR-04A como prototipo local y sus controles, sin ampliar anotaciones ni iniciar CKR-04B. La alternativa de conocimiento culinario reutilizable merece prioridad para una definición acotada: técnicas, plantillas y relaciones existentes, evidencia de aplicación y utilidad de consulta, sin asumir equivalencia ni generar nuevas obligaciones. Comparar primero necesidades concretas y reutilización real; no repetir auditorías generales ni crear otro motor paralelo. La selección de un nuevo incremento requiere acuerdo explícito. La release v1.8.0 permanece vigente.
