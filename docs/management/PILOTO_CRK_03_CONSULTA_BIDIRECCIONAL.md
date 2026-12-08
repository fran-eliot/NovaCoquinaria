---
id: DOC-CRK-03-PILOTO-2026
titulo: CRK-03 — Piloto local de consulta bidireccional
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-08
---

# CRK-03 — Piloto local de consulta bidireccional

## Corte

El [contrato CRK-02](./CONTRATO_CRK_02_CONSULTA_BIDIRECCIONAL.md) quedó integrado mediante [#429](https://github.com/fran-eliot/NovaCoquinaria/pull/429) en 220e18562cba1dee508c9d4fcc7556e06d2631a7. Los tres workflows concluyeron en success: [integridad](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48124381515), [auditoría](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48124381512) y [Explorer](https://github.com/fran-eliot/NovaCoquinaria/actions/runs/48124381508).

tools/experiment_crk03.py construye un catálogo y referencias desde snapshot Git, reutilizando proyección, secciones y analizador de enlaces. Verifica identidad y ruta, huellas y coincidencia de las referencias de receta extraídas; cada ocurrencia conserva ordinal, etiqueta, destino literal, localizador, encabezado y línea original. La consulta agrupa por ID sin fusionar sentidos. No interpreta uso ni modifica fuentes. No incorpora datos al portal; el CLI reconstruye antes de consultar, sin aceptar una vista externa no verificada. La función de consulta consume una vista recién construida y permite contrastar una huella de confianza cuando se reutiliza en memoria.

Ejemplos locales:

```bash
python tools/experiment_crk03.py --output /tmp/crk03.json
python tools/experiment_crk03.py --id PLA-0213 --class documento
python tools/experiment_crk03.py --id REC-0034 --class receta
```

## Inventario y contraste

Corte actual 220e185 y corte CRK-01 ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69. El primero se reconstruyó dos veces con igualdad de bytes; el segundo se contrasta en pruebas reservadas. En el primero:

| Métrica | Valor |
|---|---:|
| Recetas | 590 |
| Técnicas | 52 |
| Plantillas | 33 |
| Receta → documento reutilizable | 707 |
| Documento reutilizable → receta | 113 |
| Total ocurrencias / pares dirigidos únicos | 820 / 772 |
| Documentos reutilizables sin entrada / sin salida | 14 / 19 |

1.340.133 bytes en la vista local; 6,25 s de reloj de pared en una reconstrucción observada (entorno local, no garantía de rendimiento). 1.231 referencias resueltas hacia IDs fuera del catálogo y 416 rutas resueltas sin ID, incluidas rutas README excluidas por el extractor: se registran como diagnósticos, no hechos ni defectos editoriales. Enlaces externos, anclas y pares del mismo tipo quedan fuera de alcance. Las cifras no miden aplicación culinaria.

## Validación dirigida

tools/test_crk03.py verifica determinismo y reconciliación de índices, positivos reservados en REC-0034/REC-0065/REC-371, direcciones no recíprocas de PLA-0213, agrupación de enlaces duplicados y de títulos próximos, estados vacío/desconocido/tipo incorrecto, incompatibilidad de snapshot/huella, y referencias simuladas sin identidad, rotas, externas, de ancla o incluidas en código; rechaza conflicto ruta/ID e ID duplicado. Seis métodos superados localmente. El workflow Knowledge audit reconstruye dos veces el snapshot de ejecución en directorio temporal; la vista no se añade a los artefactos publicados.

La capacidad es consulta documental, no inferencia de uso. No se ha hecho aceptación de interfaz ni medido ahorro humano. La siguiente decisión debe valorar una vista local orientada a tareas reales de consulta antes de integrar en Explorer o Assistant. No se autoriza integración pública, incorporación de recetas ni nueva release.
