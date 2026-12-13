---
id: DOC-CWI-03B-CONTRASTE-2026
titulo: CWI-03B — Contraste local de interacción
tipo: gestion
version: 0.1.0
estado: propuesta
ultima_revision: 2026-12-13
---

# CWI-03B — Contraste local de interacción

## Objetivo

Materializar el [contraste CWI-03](./EVALUACION_CWI_03_UTILIDAD_SOSTENIBILIDAD.md) en una pantalla experimental sin escritura personal. Base: e728482821a487025cc96cd1adbe128684af625e (merge #441). Los tres workflows de #441 finalizaron correctamente. No es una sexta aplicación productiva.

## Ejercicio y alcance

T01 utiliza REC-0157 y REC-0178; T02 dos entradas de REC-0157. El [piloto](./PILOTO_CWI_02_PROPUESTA_COMPRA.md) aporta seis ocurrencias revisadas, con tres visibles por entrada. Se solicita seleccionar únicamente el ajo, confirmar identidad y un lote ficticio de un diente, y revisar una propuesta con ambas procedencias. Los otros ingredientes son distractores explícitos, no una evaluación de todas las necesidades. Las dos modalidades ofrecen los mismos datos, selección y confirmaciones; la manual requiere consignar cantidades y claves de procedencia, la asistida las presenta mediante el resultado del núcleo CWI-02.

El generador verifica las fuentes contra Git y calcula el oráculo del motor para cada caso cerrado. El HTML autocontenido utiliza esos resultados precalculados exclusivamente cuando coinciden las selecciones y confirmaciones; no ejecuta un motor general en el navegador. Si una selección no coincide con el ejercicio, se rechaza sin presentar un saldo. No se conectan inventarios, no hay almacenamiento ni peticiones de red.

## Uso y registro

Generar desde un clon con historial: `python tools/experiment_cwi03b.py --output /tmp/cwi03b.html`. Abrir el HTML en el navegador. También se ofrece como artefacto de CI **cwi03b-local-contrast**, junto con el registro del contraste automatizado, sin incorporarlo al portal. Elegir uno de los dos órdenes alternados antes de iniciar la sesión; completar ambos modos por caso. El registro queda en memoria y puede copiarse como texto JSON; salir o reiniciar descarta la sesión. No requiere datos personales ni cocinar.

Se cuentan cambios de controles confirmados y pulsaciones de revisar, incluidas correcciones y revisiones fallidas. No se cuentan teclas individuales, controles de navegación de sesión ni lectura. Tiempo transcurrido desde presentación de tarea, no tiempo humano activo. Una cancelación conserva registro pero no acredita éxito ni permite calcular ahorro para ese par. Cada modo debe alcanzar un resultado equivalente; los errores no se ocultan. Los resultados del navegador automatizado se identifican como tales, no como observación humana.

## Verificación y límites

El contraste automatizado comprueba cuatro recorridos correctos (T01/T02, manual y asistido), dos procedencias, conteo esperado de 12 frente a 8 acciones en la ruta directa, orden opuesto, intento inválido y cancelación, y ausencia de escrituras de almacenamiento. Expectativa de diseño, no aceptación humana. Generación local sobre copias de fuente y sintaxis Python/JS comprobadas; el navegador local no estaba operativo, por lo que la ejecución Chromium con Git real queda a cargo del workflow Culinary Explorer site. El artefacto se publica únicamente si supera el contraste.

El umbral de utilidad no se considera acreditado por una interfaz diseñada para reproducir el modelo de acciones. Se requiere observación humana comparable y evaluación de carga de revisión. Tampoco se mide aún coste humano de mantenimiento del fixture: registrar por separado revisión de una modificación controlada de fuente antes de resolver la puerta de sostenibilidad. Si aumenta el esfuerzo o no se conserva procedencia, no avanzar a integración. No hay cambios en aplicaciones, recetas, esquemas, release o arquitectura productiva.
