---
id: DOC-CKR-01-DECISION-2026
titulo: CKR-01D — Decisión estratégica y siguiente capacidad
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-01D — Decisión estratégica

## Evidencia y alcance del cierre

La PR #419 está integrada en main (d99c23e201dbeebca015678c3858dc34fbbb2348) con [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48095869820), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48095869980) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48095869744) satisfactorios. Se conservan la [definición](./DEFINICION_CULINARY_KNOWLEDGE_RELIABILITY.md), el [protocolo](./PROTOCOLO_CKR_01_UTILIDAD_FIABILIDAD.md) y el [diagnóstico](./DIAGNOSTICO_CKR_01_UTILIDAD_FIABILIDAD.md).

Se han estudiado 15 recetas, 12 documentos relacionados y 12 casos de uso. Conocimiento R3/R2/R1: 6/5/1; capacidad operacional por inspección estática: 0/10/2. Los doce recorridos dinámicos específicos quedan NE (no ejecutados). Se registran nueve limitaciones. El cierre recomendado es documental y estratégico, no aceptación dinámica ni culinaria. La evidencia permite priorizar un contrato acotado; no demuestra viabilidad productiva. No se requiere elaborar recetas en casa.

## Criterios y comparación

Escala ordinal: 0 sin aportación o incompatible, 1 débil, 2 parcial, 3 favorable con límites, 4 favorable claramente respaldado en la muestra. Las puntuaciones son juicios de priorización, no mediciones de rendimiento ni probabilidad de éxito. El peso acordado se conserva. Cada alternativa se evalúa como línea acotada, no como plataforma completa; las incógnitas de implementación se reflejan en viabilidad y fiabilidad. No se dispone de evidencia para comprometer una entrega productiva.

| Alternativa | Utilidad 30 | Transversalidad 20 | Viabilidad 15 | Fiabilidad 15 | Mantenimiento 10 | Arquitectura 10 | Ponderado /100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · Inteligencia de requisitos | 4 | 4 | 2 | 3 | 2 | 4 | 83,75 |
| C · Conocimiento reutilizable | 3 | 3 | 3 | 4 | 3 | 4 | 81,25 |
| D · Evidencia y aprendizaje | 3 | 2 | 4 | 3 | 3 | 4 | 76,25 |
| B · Preparaciones y dependencias | 3 | 2 | 3 | 3 | 3 | 4 | 72,50 |
| E · Asistente semántico | 3 | 4 | 1 | 1 | 1 | 2 | 57,50 |

### Justificación por alternativa (en orden de los seis criterios)

- A: UC-05/06/07 y L01/L02/L08 bloquean decisiones prácticas; los cinco consumidores pueden beneficiarse de una representación común, aunque solamente se propone un consumidor inicial; CRM permite modelar casos manuales, CRR limita automatización; la abstención y confirmación explícitas acotan errores, no prueban precisión; anotación humana y mantenimiento son costes importantes; Markdown y representaciones derivadas encajan en la arquitectura.
- C: UC-03/04/09/10 y L03/L07 muestran utilidad de navegación y comparación; beneficia principalmente Explorer, Assistant y conocimiento; plantillas y técnicas ya existen; referencias explícitas son comprobables sin inferir equivalencias; mantenimiento de relaciones es relevante pero menor que identificación generalizada; no precisa backend.
- D: UC-11/12 y L06 muestran valor acumulativo; concentra el impacto en Assistant y edición; exportación ya implementada; procedencia es verificable, verdad de la experiencia requiere declaración; revisión humana permanente; preserva Markdown.
- B: UC-08 y L05 muestran necesidad de organizar esperas; impacto principal Planner/Assistant; secuencias y tiempos existen parcialmente; incertidumbre de paralelismo y duración impide calendario exacto; dependencias requieren mantener anotaciones; encaja como proyección.
- E: podría facilitar consulta de UC-03/04/09/10, pero no hay prueba de utilidad adicional; potencial transversal alto; depende de recuperación, contratos, evaluación y posiblemente infraestructura; no hay evidencia de precisión semántica general; coste de mantenimiento y verificación alto; arquitectura concreta no seleccionada. Se difiere por dependencias y riesgo de presentar inferencias como hechos.

Complejidad y riesgo: A alta/alto (identidad, opciones y falsa disponibilidad); C media-alta/medio (relación frente a aplicación); D media/medio (pérdida de versión o falsa confirmación); B alta/medio (orden y tiempos); E muy alta/alto (respuestas infundadas, infraestructura). Son apreciaciones prospectivas, no estimaciones de esfuerzo.

A y C respetan las condiciones excluyentes solo en su versión acotada y trazable. Se excluye toda solución que requiera completar automáticamente datos, reescribir masivamente o sustituir mejores versiones. La ventaja de A sobre C es pequeña: si viabilidad de A baja un punto, A pasa a 80,00 y C queda primera. Por ello la recomendación es condicional y debe disponer de una puerta de salida, no una autorización de implementación.

## Recomendación: A — Inteligencia de requisitos culinarios, con alcance inicial reducido

La primera operación candidata es **explicar qué requiere una receta**, distinguiendo requisito base, elección, opcionalidad, preparación condicionada y cantidad no determinada, con evidencia de fuente. No calcular automáticamente si se puede cocinar, no producir lista definitiva ni recomendar sustituciones. Es una operación útil incluso sin despensa y puede orientar después una selección de compra revisada. C es alternativa inmediata si el coste de representar requisitos resulta desproporcionado.

No repetir CCE/CRM/CRR: [CCE](./INVESTIGACION_COMPATIBILIDAD_CULINARIA.md) dejó 590 recetas indeterminadas sin confirmaciones; [CRM](./INVESTIGACION_REQUISITOS_CULINARIOS.md) contrastó 16/16 casos híbridos frente a 8/16 planos restringidos mediante anotación manual; [CRR](./INVESTIGACION_RECONOCIMIENTO_REQUISITOS.md) acertó 6/10 positivos reservados y dejó cuatro omisiones, con cinco negativos dirigidos correctos. Estos cortes no prueban reconocimiento general. La [deuda](./DEUDA_REQUISITOS_CULINARIOS.md) tiene siete propuestas no integradas. La diferencia con este incremento es priorizar una explicación útil sobre pocos casos revisados, sin buscar reconocimiento global ni clasificar cocinabilidad.

## CKR-02 — Contrato operacional acotado (propuesta pendiente)

Objetivo: especificar entradas, salidas, semántica, evidencia y límites de una explicación de requisitos, evaluando expresamente la reutilización de CRM híbrido y contratos existentes en vez de definir otro motor.

- Máximo seis recetas existentes: S02 caballa (elección y plantilla), S08 arroz (rango y ajuste), S12 gambas (condición y opcional), S10 garbanzos (estado cocido), S07 risotto (aproximación y alternativa), S06 limonada (cantidad total y reserva). No exigir cocinarlas.
- Contrato conceptual: ocurrencia con referencia ID/ruta/commit/líneas, cantidad literal y normalizada si admitida, unidad, identidad confirmada o desconocida, estado de producto si explícito, agrupación y alcance de elección/condición, rol de cantidad base frente a ajuste, referencia a preparación reutilizable sin expansión automática, certeza y motivos de abstención.
- Salida conceptual legible: requisitos explícitos, decisiones pendientes, preparaciones condicionadas y desconocidos; cada afirmación vinculada a fuente. Separar hechos, confirmaciones humanas e inferencias no autorizadas. No confundir opcionalidad de ingrediente y condición de preparación.
- Entregables: análisis de brechas del contrato de recetas y CRM, ejemplos entrada/salida manuales, criterios de representación y validación, plan de evaluación reservado para CKR-03 y estimación cualitativa del esfuerzo editorial. Una PR documental, sin nuevo esquema productivo, cambio de Markdown culinario, interfaz, backend, automatización de extracción o release.
- Criterios de salida: seis casos explicados manualmente con trazabilidad y sin afirmaciones no fundamentadas; cada dato ausente o ambiguo conserva desconocido y motivo; no sumar opciones ni convertir cantidades de plantilla en consumo; identificar el incremento mínimo sobre representaciones existentes y el consumidor candidato; definir datos de contraste independientes y costes antes de autorizar piloto.

### Puerta posterior

CKR-03, solo si se autoriza: piloto aislado sobre un máximo de seis recetas adicionales reservadas, expectativas fijadas antes de ejecución, al menos un positivo y un negativo por familia evaluada, registro de corrección por afirmación, cobertura y abstenciones. Exigir cero afirmaciones críticas infundadas en la muestra y trazabilidad de todas las afirmaciones emitidas; no usar abstención total como éxito: al menos una explicación correcta y útil en cada familia contrastada. Comparar contra lectura manual y comportamiento actual; registrar esfuerzo por ficha. La selección y los umbrales definitivos se fijarán en CKR-02, sin alterar resultados retrospectivamente. Un piloto no demuestra generalización. Si el contrato no reduce ambigüedad, exige reanotar masivamente o no permite explicar resultados con coste razonable, detener A y reevaluar C.

## Disposición de CKR-01

Se propone cerrar CKR-01 en alcance documental/estratégico tras revisión de esta decisión y validaciones de PR. Se satisfacen la definición, muestra, evaluación documental de doce casos, clasificación de limitaciones y comparación motivada. Los recorridos dinámicos específicos se mantienen NE y deberán ejecutarse cuando exista una capacidad piloto relevante; no se presentan como superados. CKR-02 requiere aprobación expresa; CKR-03–05 no quedan autorizadas. v1.8.0 continúa como release publicada.
