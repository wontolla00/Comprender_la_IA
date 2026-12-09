# Registro v199 → v200 (09/12/2026)

**Qué se hizo.** Cierre de los pendientes de v199: leer §8.5 y §8.9 (que usan `all-MiniLM-L6-v2`) y decidir si necesitan aviso; revisar las preguntas C2 marcadas.

**Lectura.** §8.5 (`0203`) usa MiniLM para `metric_semantica` (similitud entre respuestas, umbral 0,85; la métrica no la usa el optimizador del ejemplo). §8.9 (`0209`) lo usa en el ejercicio 2 (robustez: similitud media entre respuestas a paráfrasis, umbral 0,85; las respuestas están simuladas e idénticas). Ninguno usa el umbral de distancia 1,5 ni hace recuperación de fragmentos: lo medido en los tests no se traslada directamente.

**Texto nuevo (sujeto a aprobación del autor).**
- §8.5, párrafo tras el bloque de código: el umbral 0,85 es orientativo y no calibrado; MiniLM está pensado sobre todo para inglés y no se ha medido la similitud entre respuestas en español; en las pruebas del autor (recuperación) la mejor coincidencia de una pregunta ajena al corpus tenía similitud media ≈ 0,47 en español frente a ≈ 0,15 en inglés; calibrar con pares correctos/incorrectos del dominio.
- §8.9, párrafo tras el bloque de código: con las respuestas simuladas la robustez es 1,000 por construcción; umbral no calibrado; modelo pensado para inglés; calibrar con paráfrasis y respuestas distintas.

**Texto retirado.** Ninguno.

**Cifras y origen.** ≈ 0,47 (ES) y ≈ 0,15 (EN): distancia coseno media de la mejor coincidencia para preguntas generales sin respuesta (C1) en los tests del 08/12 (≈ 0,53 y ≈ 0,84–0,87 de distancia; similitud = 1 − distancia). Es similitud pregunta→fragmento, no respuesta→respuesta: el texto lo dice. No se recalculó desde el fichero de resultados en esta sesión; los valores proceden del análisis hecho el 08/12.

**No verificado / límites.** No se ha medido la similitud MiniLM entre respuestas en español para esta tarea; el umbral 0,85 no se ha probado. El valor 1,000 de §8.9 se deduce de que las cadenas son idénticas, no se ejecutó el bloque. El rango de ≈ 0,15 (EN) combina las dos fuentes.

**Fallos.** Ninguno nuevo. Pendiente de la sesión anterior resuelto: revisión de C2 (ver Registro de evaluación).

**Pendiente.** Si el autor quiere un aviso equivalente en otras secciones con modelos de embeddings en español (no buscadas). Reincluir las 16 preguntas C2 revisadas y recalcular solo si interesa.
