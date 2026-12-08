---
id: DOC-CRK-02-CONTRATO-2026
titulo: CRK-02 — Contrato de consulta bidireccional del conocimiento culinario
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-02 — Contrato de consulta bidireccional

## Corte y decisión

El [contraste CRK-01](./CONTRASTE_CRK_01_CONOCIMIENTO_REUTILIZABLE.md) se integró mediante [#428](https://github.com/fran-eliot/NovaCoquinaria/pull/428) en 2d41f83eb5401f19ef8730017a12e29f86097934. Los workflows de [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48123448665), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48123448648) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48123448526) concluyeron en success. Once recetas, siete destinos, 19 ocurrencias, cuatro contrastes negativos documentales. No acredita aceptación de interfaz ni comportamiento de un nuevo motor.

El contrato responde a una necesidad concreta: consultar técnicas y plantillas canónicas y navegar entre ellas y las recetas sin inventar enlaces ni afirmar que una referencia demuestra aplicación. No se modifica la ontología, el índice de recetas 0.2.0, la proyección 0.4.6 o sus consumidores.

## Alcance y arquitectura

| Componente | Responsabilidad |
|---|---|
| Markdown de recetas y documentos reutilizables | Fuente canónica de identidad, contenido y relación documental |
| extract_recipe_metadata.build_projection | Recetas, secciones, referencias, localizadores y procedencia por snapshot |
| extract_recipe_content.extract_sections y extract_recipe_details.extract_references | Reutilizar para los documentos de técnicas y plantillas; misma semántica y límites del analizador |
| Vista derivada CRK (propuesta 0.1.0) | Catálogo de documentos reutilizables, ocurrencias verificadas y listas de referencias por extremo |
| Consulta CRK | Buscar por identidad exacta, presentar dirección y evidencia, sin inferencia ni mutación |
| Explorer/Assistant | Consumidores candidatos futuros; no dependencia productiva en CRK-02/03 |

Alcance de destinos reutilizables: Markdown bajo 00_Bases/03_Tecnicas con tipo tecnica y bajo 12_Plantillas con tipo plantilla. Recetas: mismo conjunto que la proyección existente. No indexar otros dominios, referencias entre técnicas/plantillas, índices README, enlaces externos o anclas locales como relaciones receta-documento. No descartar silenciosamente enlaces no resueltos; conservar diagnóstico acotado y no convertirlos en ocurrencias válidas. Las referencias entre documentos reutilizables quedan para una decisión posterior.

## Identidad y procedencia

Un snapshot Git inmutable por ejecución; no mezclar HEAD, árbol de trabajo y otro commit. Resolver referencia a commit completo, leer Markdown por snapshot, no seguir rutas fuera de él. Consumir proyección existente con versión compatible y calcular SHA-256 de su serialización exacta mediante el serializador vigente. Verificar identidad, tipo, ruta, título, versión documental y huella SHA-256 de cada extremo contra bytes del snapshot. Los IDs son literales, distinguen ceros iniciales y no se normalizan mediante título, número o coincidencia textual. Rechazar ID duplicado, ruta duplicada o discrepancia de ID/ruta; incluir documentos sin enlaces válidos en el catálogo, no inventar nodos por etiqueta.

Construir tabla de rutas conocidas e identidades a partir del mismo snapshot conforme al extractor; una ruta resuelta sin identidad válida o de tipo fuera de alcance no produce arista. Reutilizar analizador de enlaces: conservar comportamiento de enlaces relativos, espacios codificados, fragmentos y bloques de código; los formatos no reconocidos no son cobertura demostrada. No añadir expresiones regulares alternativas para enriquecer semántica.

## Contrato de datos propuesto (vista experimental, no esquema productivo)

| Elemento | Campos y reglas |
|---|---|
| Cabecera | crk_version=0.1.0, stage=reusable_knowledge_preview, source_commit, contract_version, extractor_version, projection_sha256; no fecha, ruta absoluta ni estado mutable |
| Catálogo | Mapas de recetas y documentos reutilizables por ID literal; descriptor id, tipo, titulo, version, path, sha256. Los registros de receta pueden limitarse al descriptor; no duplicar ingredientes ni pasos. |
| Ocurrencia | source_id, target_id, ordinal (base cero en lista de referencias extraídas del origen), label, raw_target, source_location (líneas base uno, inclusivas), heading (literal o null), heading_location (línea de encabezado o null), evidence (línea literal completa). Dirección deriva de tipos de extremos. |
| Índices | por receta y por documento reutilizable, con listas de claves de ocurrencia; clave compuesta source_id + ordinal, sin colisiones; no duplicar evidencia en cada índice |
| Diagnóstico | identidad/ruta/origen localizador, motivo estable y estado; referencias no válidas fuera de aristas; distinguir enlace fuera de alcance de destino no resuelto |
| Inventario | nodos por tipo, ocurrencias por dirección, pares únicos dirigidos, documentos sin entradas/salidas; reconciliables, no estimar usos |

No almacenar dos aristas para un solo enlace. Agrupar por ID del otro extremo para la respuesta, conservar todas las ocurrencias (también varias en una línea, distinguidas por ordinal); no deduplicar enlaces solo por texto. El encabezado corresponde a la sección que contiene el enlace, no a una clasificación semántica; verificar localizador y fragmento leyendo bytes originales. Si no puede establecerse encabezado, usar null; no inventarlo. Un enlace en Relaciones y uno en Elaboración permanecen referencias documentales; no generar etiquetas de uso demostrado, aplicación, equivalencia, experiencia, dosis ni obligatoriedad. Cuando se requiera interpretar el contexto, el lector dispone de fuente completa.

## Operaciones de lectura

Entrada: ID exacto y clase solicitada (receta/documento reutilizable); no búsqueda difusa ni desambiguación automática. Para un documento reutilizable, devolver descriptor, grupos receta → documento (recetas que lo referencian) y documento → receta (recetas enlazadas desde él), con evidencias por grupo. Para receta, devolver los grupos simétricos con rótulos según la dirección real. No unir grupos recíprocos en un supuesto uso compartido; un mismo ID puede aparecer en ambos con evidencia diferente. Orden de grupos por ID literal; dentro de grupo por posición de origen. Sin paginación ni ranking en piloto local; no prometer rendimiento productivo.

Estados: ok (al menos una referencia válida), empty (identidad válida, ningún enlace válido en el ámbito), unknown_id, wrong_type, incompatible_snapshot. Diagnóstico de destinos omitidos no se presenta como resultado válido; empty no significa que la técnica no se aplique. Una clase/ID inexistente no equivale a resultado vacío. Ante versión, huella o procedencia incompatibles, rechazar la vista antes de consultar; ante identidad conflictiva, no resolver por aproximación. Si faltan datos indispensables, no emitir aristas parciales como válidas.

Salida incluye source_commit, huella de vista o referencia verificable de procedencia, estado y descriptor cuando corresponda, ambos grupos diferenciados, cantidades de recetas/documentos y ocurrencias por grupo; no devolver inferencias. El artefacto reconstruible es local, fuera de documentos canónicos y del despliegue. Serialización UTF-8 determinista, claves ordenadas, listas con orden estable y sin marcas temporales; dos ejecuciones iguales deben dar bytes iguales.

## Casos de contrato

| Consulta | Resultado esperado |
|---|---|
| PLA-0213 | Cero referencias receta → plantilla; al menos REC-0158 y REC-0252 en sentido plantilla → receta (L60–61 del destino). No fabricar reciprocidad. |
| PLA-0012 | Dos recetas entrantes en corte CRK-01 (REC-0009 con dos enlaces y REC-362 con uno); mostrar por separado cualquier referencia saliente real. No inferir dosis. |
| REC-0033 | Referencias a TEC-0009 y PLA-0005 (L114–115); contexto Relaciones, no afirmar cocción desde seco. |
| REC-0023 | Referencias a PLA-0002 y TEC-0004; conservar múltiples enlaces por destino, sin fusionar REC-0071 por título parecido. |
| ID inexistente | unknown_id, sin grupos ni descriptor inventado |
| Documento válido sin enlaces en ambas direcciones | empty, descriptor presente; ausencia documental acotada |

## CRK-03 — piloto técnico condicionado

Si se aprueba: construir una vista local derivada de todos los nodos del alcance (590 recetas, 52 técnicas y 33 plantillas en el corte conocido), sin revisar ni anotar cada ficha. La construcción global es mecánica; evaluación humana/documental acotada. Usar snapshot de referencia CRK-01 ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69 para reproducir recuentos, y snapshot actual para demostrar reconstrucción. No publicar artefactos ni cambiar las aplicaciones.

Fijar antes de ejecutar: controles conocidos de tabla anterior; casos positivos reservados respecto a la muestra detallada CRK-01: REC-0034 → TEC-0009 L123 y PLA-0005 L124, REC-0065 → TEC-0004 L86, REC-371 → TEC-0030 L74; verificar destino, dirección, localizador y evidencia contra Markdown. Estos casos se conocieron por listado preliminar, no son ciegos. Contrastar el otro sentido en PLA-0213 L60–61. Negativos simulados: ID inexistente, tipo erróneo, ruta resuelta sin ID, conflicto ID/ruta, hash distinto, snapshot incompatible, enlace externo, enlace dentro de bloque de código, ancla local y duplicidad de ID. No crear archivos canónicos inválidos para ensayarlos.

Criterios de salida: igualdad de bytes en dos reconstrucciones; reconciliación íntegra de ocurrencias e índices; todas las pruebas dirigidas correctas, referencias omitidas diagnosticadas, cero enlaces inventados o fusionados por título, evidencia verificable en cada resultado; mantener los controles existentes. Medir tamaño/tiempo de reconstrucción como datos técnicos, no coste humano. No afirmar utilidad de interfaz por éxito de pruebas. Si exige nuevo extractor semántico, anotación masiva o infraestructura, detener y reevaluar.

CRK-04 (interfaz) necesita aprobación independiente tras el piloto; no hay autorización para integrar en Explorer o Assistant, cambiar publicación, ampliar recetas ni lanzar una release. v1.8.0 permanece vigente.
