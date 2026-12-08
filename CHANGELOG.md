# Changelog

Todos los cambios relevantes de **NovaCoquinaria** se documentan en este archivo.

Este documento sigue el estándar **Keep a Changelog**, adaptado a la arquitectura documental del proyecto.

NovaCoquinaria utiliza **Semantic Versioning (SemVer)**.

---

# Objetivo

Este documento registra los cambios funcionales incorporados en cada versión publicada.

Debe responder exclusivamente a la pregunta:

> **¿Qué cambió en esta versión?**

No explica:

- la historia del proyecto;
- la evolución arquitectónica;
- las decisiones metodológicas;
- el estado actual.

---

# Tipos de cambio

Se utilizan las siguientes categorías.

## Added

Nuevas capacidades.

## Changed

Cambios de comportamiento o arquitectura.

## Improved

Mejoras compatibles.

## Fixed

Correcciones.

## Removed

Contenido eliminado.

## Deprecated

Contenido que deja de recomendarse.

## Security

Cambios relacionados con seguridad.

---

# Versionado

NovaCoquinaria utiliza Semantic Versioning.

```
MAJOR.MINOR.PATCH
```

---

# Historial

## [Unreleased]

### Changed

- _(Reservado para cambios posteriores a v1.9.0.)_

---

## [1.9.0] - 2026-12-08

### Added

- Modo Conocimiento de Culinary Explorer: consulta documental bidireccional de recetas, técnicas y plantillas, búsqueda por título e identificador y filtrado por tipo.
- Proyección determinista de 675 activos, 820 ocurrencias y 772 pares dirigidos en el corte CRK-03.
- Evidencias desplegables con sección, línea, procedencia, enlaces canónicos de origen y destino y fragmento Markdown original.
- Diagnóstico CKR-01 y prototipos locales de inteligencia de requisitos CKR-02–04A, sin integración productiva.

### Improved

- Carga diferida del conocimiento y conservación de filtros de recetas.
- Pruebas de integridad, consistencia de catálogos y recorridos Chromium; verificación pública HTTP ampliada.
- Búsqueda por palabras no contiguas y acceso por identificador exacto.

### Limitations

- Las referencias documentales no demuestran aplicación culinaria; no se acredita sostenibilidad editorial de anotaciones CKR.
- La aceptación dirigida no certifica el corpus ni constituye una auditoría integral de accesibilidad.

---

## [1.8.0] - 2026-12-07

### Added

- Registro local de observaciones de preparación en Recipe Assistant, con estado declarado de elaboración, notas de resultado, diferencias, preferencias y propuestas para probar; vista previa, copia y descarga de Markdown.
- Navegación guiada mejorada, con selección de pasos, marcado de progreso de ingredientes y elaboración, saltos a pendientes, filtros y operaciones de restablecimiento independientes.
- Revisión dirigida de calidad editorial, suficiencia práctica y señales de mejora de recetas, documentada por muestras y sin extrapolar sus conclusiones al corpus completo.
- Aseguramiento posterior al despliegue mediante comprobaciones HTTP de las aplicaciones públicas y correspondencia del commit cuando el workflow se ejecuta.

### Improved

- Confirmaciones integradas para acciones de Recipe Assistant, con cancelación, foco de teclado y presentación adaptable; la advertencia de salida de notas sin exportar sigue bajo control del navegador.
- Presentación de referencias Markdown a fichas de ingredientes, acciones diferenciadas de preparación y planificación en las tarjetas del Explorador y legibilidad móvil.
- Pruebas de navegador Chromium para las aplicaciones culinarias, sus recorridos integrados, estados de sesión y layouts responsive.
- Revisión editorial selectiva de recetas y documentación de criterios y límites de evidencia culinaria.

### Fixed

- Correcciones de navegación y foco tras reinicios, operaciones de copia asíncrona y visibilidad de controles de progreso.
- Presentación de ingredientes con enlaces Markdown, conservando la procedencia y la selección independiente para Shopping.

### Limitations

- Las observaciones de preparación se exportan voluntariamente; no se sincronizan ni modifican automáticamente las recetas Markdown canónicas.
- Marcar pasos, ingredientes o terminar el temporizador no acredita una elaboración real ni garantiza seguridad alimentaria.
- La aceptación manual dirigida cubre Chrome de escritorio y Chrome en Android, no una auditoría general de accesibilidad o compatibilidad.
- Los resultados editoriales de muestras no prueban la calidad o suficiencia de las 590 recetas.

---

## [1.7.0] - 2026-11-22

### Added

- Culinary Explorer 0.1.0: búsqueda pública por título, ingredientes mencionados y otros metadatos, con enlaces a las fuentes y distinción entre coincidencias textuales e identidades.
- Culinary Recipe Assistant 0.1.0: ingredientes, elaboración por pasos, temporizador manual, consulta del contexto y selección de ingredientes para compras.
- Culinary Pantry 0.1.0: inventario local declarado, gestión de lotes y consulta orientativa por menciones, sin inferir disponibilidad o cocinabilidad.
- Culinary Shopping 0.1.0: listas de compra locales, revisión de ingredientes enviados desde recetas, marcado de compras e incorporación explícita de lotes a Pantry.
- Culinary Planner 0.1.0: planificación manual de comidas por fecha, selección de recetas y referencias a su procedencia.
- Exportación y vista previa de importación JSON independientes para las aplicaciones de datos personales.

### Improved

- Navegación integrada entre Explorer, Assistant, Planner, Shopping y Pantry, sin altas implícitas de comidas, compras o inventario.
- Adaptación orientativa de cantidades para raciones declaradas y unidades admitidas, con advertencias y revisión humana antes de enviar a Shopping.
- Consolidación de recorridos, pruebas de persistencia y fallos de almacenamiento, recuperación conservadora y accesibilidad dirigida mediante Chromium.
- Comprobaciones públicas HTTP y Chromium, y aceptación funcional manual acotada PUB-01–PUB-07, registradas con sus límites.

### Changed

- Se mantiene Markdown como fuente canónica; las aplicaciones consumen proyecciones regenerables y los datos personales permanecen en almacenamiento local independiente.
- La siguiente prioridad propuesta es medir la calidad y utilidad del conocimiento culinario antes de ampliar la automatización.

### Limitations

- No se entrega backend, sincronización entre dispositivos, compras automáticas, recomendaciones de cocinabilidad, suficiencia de cantidades ni garantías de seguridad alimentaria.
- La aceptación manual no equivale a auditoría completa de accesibilidad, compatibilidad, seguridad o calidad del corpus.

---

## [1.6.0] - 2026-11-19

### Added

- Expansión sistemática del conocimiento culinario, incluidas 174 propuestas de cocina tradicional española en 29 tandas.
- Registro de elaboraciones, variantes y valoraciones con distinción entre evidencia doméstica y propuestas.
- Auditoría reproducible del conocimiento e inventario por commit.
- Contrato de datos de recetas 0.1.0, extractor 0.4.6 e índice derivado 0.2.0.
- Motor de consultas de solo lectura 0.2.0: metadatos, texto exacto, términos completos, identidades explícitas y candidatos.

### Improved

- Relaciones semánticas, navegación y trazabilidad de las fuentes.
- Reconstrucción determinista del índice y evaluación automatizada de consultas.
- Gobernanza de la evolución de recetas y tratamiento explícito de incertidumbre.

### Changed

- Prioridad estratégica: consolidación y explotación del conocimiento antes de implementar la plataforma software.
- Markdown permanece como fuente canónica; la representación consultable es derivada.

---

## [1.5.0] - 2026-08-02

### Added

- Framework completo de especificaciones.
- README de especificaciones.
- DEPENDENCIAS.
- GLOSARIO.
- CONVENCIONES.
- Especificaciones del Runtime.
- Especificación de APIs.

### Improved

- Gobernanza documental.
- Organización de especificaciones.
- Consistencia estructural.
- Referencias cruzadas.

### Changed

- El SGCC incorpora una arquitectura completa de especificaciones preparada para la futura implementación software.

---

## [1.4.0] - 2026-07-11

### Added

- DEVELOPMENT_WORKFLOW.
- KNOWLEDGE_STRATEGY.
- KNOWLEDGE_DEBT.
- KNOWLEDGE_MATURITY.

### Improved

- Gobernanza del conocimiento.
- Separación entre arquitectura, gobernanza y conocimiento.
- Modelo metodológico.

### Changed

- Inicio de la expansión sistemática del conocimiento.

---

## [1.3.0] - 2026-07-09

### Added

- Knowledge Graph.
- Mermaid Graph.
- Validación semántica.
- Estadísticas avanzadas.

### Improved

- Identidad lógica del modelo documental.
- Reutilización del conocimiento.

---

## [1.2.0] - 2026-07-09

### Added

- Framework documental.
- Pipeline.
- Validadores.
- Estadísticas.

### Improved

- Quality Gate.

---

## [1.1.0] - 2026-07-07

### Added

- Portal MkDocs.
- Landing Page.
- Logo.
- Favicon.
- Navegación.

### Improved

- Experiencia de consulta.

---

## [1.0.0] - 2026-07-05

### Added

- Arquitectura documental.
- ADR.
- Front Matter.
- Bases culinarias.
- Tablas.
- Patrones.

### Changed

- Evolución hacia SGCC.

---

## [0.1.0] - 2026-06-30

### Added

- Inicio del proyecto.

---

# Política

Registrar únicamente cambios relevantes para el usuario o para la evolución funcional del proyecto.

No registrar:

- correcciones tipográficas;
- cambios editoriales;
- reorganizaciones menores;
- trabajo intermedio;
- commits.

---

# Relaciones

| Documento | Responsabilidad |
|-----------|-----------------|
| PROJECT_STATUS | Estado actual |
| ROADMAP | Dirección futura |
| BITÁCORA | Historia |
| RELEASES | Significado de cada versión |

---

# Conclusión

El CHANGELOG constituye el registro cronológico de los cambios funcionales incorporados en NovaCoquinaria.

Debe mantenerse preciso, estable y objetivo.

