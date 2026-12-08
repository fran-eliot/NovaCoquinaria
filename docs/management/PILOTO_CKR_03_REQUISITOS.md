---
id: DOC-CKR-03-PILOTO-2026
titulo: CKR-03 — Piloto aislado de explicación de requisitos
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CKR-03 — Piloto aislado de explicación de requisitos

## Alcance

Tras #421 (merge f2c22bd083bb0775153185d4c54f4eafd7504ae1, tres workflows satisfactorios), se ejecuta el contraste reservado del [contrato CKR-02](./CONTRATO_OPERACIONAL_CKR_02_REQUISITOS.md). No se altera el corpus ni se implanta una interfaz. Se reutiliza la proyección y la función represent de CRM, con la huella de proyección fec9dd0286d58ab67557652d86e3899b4e5221a080a4fdc10d23c744923fd3c2.

El piloto emplea 12 raíces anotadas manualmente en seis recetas. Las expectativas positivas/negativas proceden del contrato, fijadas antes del contraste; no es un ensayo ciego ni reconocimiento automático. Las anotaciones se preparan tras leer las fuentes, no se generan mediante reglas sobre el corpus. Las expectativas estructuradas verifican propiedades seleccionadas, no todas las interpretaciones posibles.

## Implementación

- tools/experiment_ckr03_requirements.py: reutiliza represent, conserva las cantidades y resoluciones originales, explica requisitos, condiciones no evaluadas, referencias sin expansión y asignaciones parciales verificadas. Las condiciones se comprueban como fragmentos literales; las referencias se resuelven y se valida su ID/tipo; las partes explícitas se contrastan en unidad, texto y suma.
- tools/fixtures/ckr03_reviewed.json: anotaciones ligadas a fuente, posiciones, evidencia y árbol CRM.
- tools/fixtures/ckr03_expectations.json: 28 contrastes estructurales derivados de los seis casos fijados.
- tools/test_ckr03_requirements.py: contraste y procedencia de todas las afirmaciones, determinismo, partición, inmutabilidad, y nueve pruebas de rechazo de entradas alteradas.
- Knowledge audit genera el informe aislado bajo site/knowledge-audit; no se publica en Recipe Assistant ni se transforma en contrato productivo.

## Resultados locales del contraste

| Familia | Receta | Afirmaciones | Ocurrencias revisadas / total | Controles |
|---|---|---:|---:|---:|
| R1 | REC-362 salmón teriyaki | 4 | 6/9 | 5/5 |
| R2 | REC-0158 arroz meloso | 3 | 2/9 | 4/4 |
| R3 | REC-0174 espaguetis con gambas | 4 | 3/8 | 5/5 |
| R4 | REC-0035 hummus | 2 | 1/9 | 4/4 |
| R5 | REC-0220 gazpacho | 5 | 3/9 | 5/5 |
| R6 | REC-321 limonada de jengibre | 3 | 1/6 | 5/5 |
| Total | 6 recetas | 21 | 16/50 | 28/28 |

Las 34 ocurrencias restantes se mantienen opacas: raw y motivo, sin clasificación adicional. Se cumplen los contrastes positivos y negativos de las seis familias en la muestra. La revisión documental de las 21 salidas no detectó afirmaciones críticas infundadas; las 21 conservan evidencia literal contrastable mediante código. No equivale a validación independiente de la verdad semántica, precisión automática, cobertura del corpus ni prueba doméstica. La identidad sigue sin resolverse cuando la fuente no ofrece resolución explícita.

Ejemplo REC-321: total de 750 ml, partes incluidas de 250 y 500 ml, ajuste posterior de cantidad desconocida. REC-362: alternativa azúcar o miel con 10 g compartidos; referencia a PLA-0012 sin expansión y distribución de salsa sin cuantificar pinceladas. REC-0220: intervalo de agua conservado, partes desconocidas. Son explicaciones derivadas de anotaciones revisadas.

## Comparación y límites

La lectura base exige reconciliar ingredientes y elaboración; el piloto hace explícitas las relaciones revisadas y abstenciones sin modificar el origen. No sustituye la consulta completa de receta ni demuestra ahorro de tiempo: no se registraron de forma separada minutos efectivos por ficha durante la preparación inicial de anotaciones, ni se realizó contraste temporal independiente contra lectura manual. Esta parte del criterio de coste queda pendiente, no se estima retrospectivamente. El esfuerzo observado es de 12 raíces/16 ocurrencias revisadas, 21 afirmaciones y seis contrastes; no extrapolar a las 590 recetas.

La sostenibilidad editorial y la evaluación de comprensión de la salida requieren una comprobación dirigida antes de una integración pública. El resultado técnico justifica considerar un siguiente incremento acotado de medición y revisión, no autoriza CKR-04. No se cambia la release v1.8.0.
