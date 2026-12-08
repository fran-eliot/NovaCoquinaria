---
id: DOC-CKR-01-PROTOCOLO-2026
titulo: CKR-01 — Protocolo de utilidad y fiabilidad
tipo: gestion
version: 0.1.0
estado: protocolo-de-revision
ultima_revision: 2026-12-08
---

# CKR-01A — Contexto, evidencia y protocolo

## Corte y fuentes

Fuente fijada: [main tras #417](https://github.com/fran-eliot/NovaCoquinaria/commit/25c8eb7288c50cb69073140ffd32d2b8ef51ece6), release v1.8.0 y Kit 3.5.0. Sin PR abiertas en la comprobación previa. Los cuatro workflows de push del corte finalizaron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/47891556481), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/47891556488), [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/47891556795), [MkDocs](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/47891556587). No son prueba culinaria.

Fuentes reutilizadas: [Kit](./NOVACOQUINARIA_KIT_CONTINUITY.md), [línea base](./LINEA_BASE_CALIDAD_CULINARIA.md), [muestra editorial](./MUESTRA_EDITORIAL_CALIDAD_CULINARIA.md), [RPC](./DIAGNOSTICO_RECIPE_PRACTICAL_COMPLETENESS.md), [muestra RPC](./MUESTRA_RPC_B_SUFIENCIA_PRACTICA.md), [deuda semántica](./DEUDA_REQUISITOS_CULINARIOS.md), [CPFL-A](./CONTRATO_FEEDBACK_PREPARACIONES_CPFL_A.md), [contrato de recetas](../specifications/knowledge/CONTRATO_DE_DATOS_DE_RECETAS.md), [contrato de índice](../specifications/knowledge/CONTRATO_DEL_INDICE_DE_CONOCIMIENTO.md). Las métricas históricas conservan sus denominadores y SHA; no se extrapolan al corte actual.

## Muestra fijada

Rutas e IDs comprobados en el SHA indicado. Quince recetas de los diez módulos, siete controles de los dos pilotos anteriores y ocho fichas no incluidas en esas muestras; perfiles solapados. Los motivos son hipótesis de selección, no hallazgos. No se certifica representatividad ni elaboración doméstica. El estudio es documental y técnico; no requiere que el propietario cocine ninguna de las recetas. Las experiencias reales ya registradas se conservan como evidencia declarada, sin atribuir nuevas elaboraciones. Los documentos relacionados son doce; otras fuentes podrán mencionarse como contexto sin entrar en la muestra evaluada. Toda sustitución requiere justificación antes de evaluar el sustituto.

| Caso | ID | Ruta canónica | Relación con los pilotos | Motivo |
|---|---|---|---|---|
| S01 | REC-0007 | `05_Carnes/hamburguesa_asiatica.md` | Histórico | Experiencia, variante y escalado |
| S02 | REC-0009 | `06_Pescados_y_Mariscos/caballa_japonesa.md` | Histórico | Experiencia y opciones de guarnición |
| S03 | REC-0079 | `08_Postres/pastel_de_manzana.md` | Histórico | Experiencia negativa y mejor versión |
| S04 | REC-0024 | `02_Pastas/espaguetis_a_la_carbonara.md` | Histórico | Control de formulación y técnica sensible |
| S05 | REC-0034 | `03_Legumbres/alubias_estofadas.md` | Histórico | Remojo y dependencias temporales |
| S06 | REC-0087 | `09_Bebidas/limonada_casera.md` | Histórico | Control de rendimiento y reposo opcional |
| S07 | REC-0156 | `01_Arroces/risotto_de_setas.md` | Nuevo | Control de formulación y técnica |
| S08 | REC-0252 | `01_Arroces/arroz_caldoso_de_pollo_y_setas.md` | Nuevo | Cantidad de caldo y textura |
| S09 | REC-0219 | `04_Verduras/tortilla_de_patatas_y_cebolla.md` | Nuevo | Control sencillo de preparación |
| S10 | REC-0111 | `03_Legumbres/garbanzos_al_curry_con_coco_y_espinacas.md` | Nuevo | Legumbre cocida y comparación de curry |
| S11 | REC-0017 | `05_Carnes/curry_amarillo_de_pollo.md` | Nuevo | Plantilla de curry explícita |
| S12 | REC-0065 | `06_Pescados_y_Mariscos/gambas_al_curry_con_coco.md` | Nuevo | Curry con proteína y secuencia distinta |
| S13 | REC-0071 | `07_Cocina_Asiatica/curry_verde_de_pollo.md` | Nuevo | Contraste de curry y variante |
| S14 | REC-561 | `10_Horno/broa_gallega_de_maiz_y_centeno.md` | Histórico | Fermentación y esperas |
| S15 | REC-0080 | `08_Postres/bizcocho_de_yogur.md` | Nuevo | Contraste con pastel y técnica común |

## Conocimiento relacionado

| Caso | ID | Ruta canónica |
|---|---|---|
| K01 | PLA-0010 | `12_Plantillas/02_Salsas/salsa_china_base.md` |
| K02 | PLA-0012 | `12_Plantillas/02_Salsas/salsa_teriyaki_base.md` |
| K03 | PLA-0003 | `12_Plantillas/04_Cocciones/pasta_con_salsa.md` |
| K04 | TEC-0005 | `00_Bases/03_Tecnicas/cocer_pasta.md` |
| K05 | PLA-0005 | `12_Plantillas/04_Cocciones/guiso_de_legumbres.md` |
| K06 | TEC-0009 | `00_Bases/03_Tecnicas/cocer_legumbres.md` |
| K07 | TEC-0023 | `00_Bases/03_Tecnicas/hornear_bizcochos.md` |
| K08 | TEC-0033 | `00_Bases/03_Tecnicas/fermentar_masas_hidratadas.md` |
| K09 | PLA-0002 | `12_Plantillas/04_Cocciones/curry_base.md` |
| K10 | TEC-0004 | `00_Bases/03_Tecnicas/cocinar_curry.md` |
| K11 | ING-0012 | `11_Despensa/13_Bases_Culinarias/leche_de_coco.md` |
| K12 | TEC-0030 | `00_Bases/03_Tecnicas/controlar_arroz_meloso_y_caldoso.md` |

## Doce casos de uso

| Caso | Tarea | Muestra | Contraste esperado |
|---|---|---|---|
| UC-01 | Cocinar | S07,S09 | Cantidades, orden, puntos críticos; exposición en Assistant |
| UC-02 | Adaptar raciones | S01,S06,S15 | Escalado explícito, unidades y límites |
| UC-03 | Consultar técnica | S04,S07; K03,K04 | Localización y condiciones de aplicación |
| UC-04 | Comparar variantes | S03,S15,S11,S13; K07,K09 | Diferencias explícitas, sin equiparar recetas |
| UC-05 | Evaluar faltantes | S02,S10,S12; K11 | Inventario simulado, separar mención, requisito y desconocido |
| UC-06 | Requisitos y condiciones | S02,S08,S12 | Opciones, preparaciones condicionadas, ajustes; no obligar todas las alternativas |
| UC-07 | Planificar compra | S10,S11,S12; K11 | Cantidades compatibles y revisión manual; no sumar unidades incompatibles |
| UC-08 | Preparaciones previas | S05,S14; K05,K06,K08 | Dependencias, reposos activos/transcurridos; sin inventar total |
| UC-09 | Reutilizar bases | S01,S02,S11,S13; K01,K02,K09,K10 | Diferenciar enlace, uso explícito y aplicación candidata |
| UC-10 | Reutilizar proporciones/técnicas | S08,S10,S11,S12,S13; K09,K10,K11,K12 | Comparar contexto, dosis y restricciones, no universalizar |
| UC-11 | Distinguir experiencia y propuesta | S01,S02,S03,S09 | Declaración explícita, recuerdo, propuesta y estado desconocido |
| UC-12 | Incorporar observación | S01,S03 | Simulación editorial de exportación y revisión; preservar versiones, sin modificar fuentes |

Cada caso se contrasta con la fuente completa y, donde aplique, con las aplicaciones existentes y sus representaciones derivadas. Fijar entradas antes de observar salidas (raciones, inventario ficticio, selección de menú, consulta); registrar resultado esperado basado en fuente y observado separadamente. No usar datos personales ni declarar compra, cocción o valoración real. Las pruebas de interfaz se etiquetan por entorno, fecha, commit desplegado si verificable y evidencia; si no se ejecutan, NE. No sustituir una comprobación concreta por éxito de CI general.

## Rúbrica y registro

R3: operacionalmente fiable para la operación; R2: utilizable con intervención humana; R1: insuficiente o ambiguo para automatizar; R0: información no disponible tras búsqueda acotada; NE: no evaluado o sin evidencia suficiente para clasificar. No aplica se registra con razón y se excluye del denominador. R3 no certifica cocinabilidad ni seguridad; R0 no implica defecto editorial. Evaluar conocimiento y capacidad actual por separado, con justificación explícita.

Por observación: caso, entrada, necesidad, ID/ruta/SHA de fuente, sección o líneas, evidencia (documental, técnica observada, experiencia declarada o hipótesis), resultado esperado, resultado observado, nivel de conocimiento y nivel operacional, intervención humana, limitación, impacto, riesgo, dependencia, posibilidad de reutilización. No convertir la escala en nota global ni inferir prevalencias. Clasificar limitaciones ED editorial, SEM semántica, DAT extracción/datos, REL relaciones, EVI evidencia, FUN funcional, ARQ arquitectura. Impacto alto/medio/bajo según bloqueo de la tarea, necesidad de intervención o fricción; riesgo alto/medio/bajo según consecuencias y posibilidad de detección/reversión. Registrar abstenciones, controles positivos y discrepancias.

## Cierre de A y siguientes unidades

Esta unidad fija el protocolo, no emite resultados. B/C documentará los doce casos y limitaciones; D comparará alternativas con la matriz de la [definición CKR](./DEFINICION_CULINARY_KNOWLEDGE_RELIABILITY.md). No cambiar recetas, aplicaciones ni contratos durante el diagnóstico. La publicación vigente permanece v1.8.0.
