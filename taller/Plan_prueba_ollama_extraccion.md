# Plan de la prueba con Ollama: el modelo extrae los datos y el código aplica la regla (preregistro)

Escrito el 22/12/2026, antes de ejecutar ninguna petición real (scripts probados solo con respuestas simuladas).

## 1. Pregunta
Si el modelo solo extrae los datos del texto y la regla la aplica el código (condición E), ¿acierta más que cuando el modelo calcula a la vista (condición C, medida el 21–22/12/2026)? ¿Y queda alguna variación por redacción?

## 2. Diseño
- Casos: los 90 de `escenarios_v1.json` (sha 5ba35855f6daaacc). Modelos: llama3.1:8b, qwen2.5:7b, qwen2.5:14b.
- Entrada: el prompt original de cada redacción sin la línea de formato de la respuesta (la pregunta se mantiene), precedido de la instrucción de extraer los 5 datos en un JSON (`format: json`, 150 tokens). No se dan las tablas de puntos.
- El código aplica `fase2_reglas.py`. En W3 (pregunta complementaria) aplica 100 − P: en esta arquitectura el código sabe qué pregunta se hizo.
- W1: 3 sesiones a T = 0,7 y 1 a T = 0 (comparable con C). W2–W8: 1 sesión a T = 0,7.
- 2 970 peticiones.

## 3. Hipótesis
- **H1 (única confirmatoria):** exactitud(E) − exactitud(C) > 0, con W1 a T = 0,7, por caso, media de los 3 modelos, bootstrap sobre casos (2 000 remuestreos, semilla 20261222). Apoyada si el IC 95 % del agregado es > 0 y lo es también en al menos 2 de los 3 modelos. Exactitud = probabilidad final idéntica a la de la regla. Sin datos cuenta como fallo.
- Exploratorias: H2, los errores que quedan son de extracción (qué datos, con qué redacciones); H3, la decisión al umbral 50 cambia en pocos casos según la redacción; H4, la respuesta es igual en las 3 sesiones en más casos que con C.

## 4. Expectativa (antes de ver datos)
Los textos dan los datos de forma explícita, así que se espera una extracción casi perfecta. Un resultado alto **no demuestra** que la extracción funcione con texto libre (correos, notas, datos que faltan, distractores), que no se prueba aquí.

## 5. Límites
- C se midió en otra tanda (21–22/12) y con otro formato de salida; no hay asignación aleatoria entre E y C. Se comprueba que los digests de los modelos coinciden.
- W2–W8 tienen una sola sesión: un cambio entre redacciones incluye el ruido de sesión.
- Datos sintéticos, regla inventada, tres modelos locales, un solo servidor.

## 6. Ejecución
`datos_evaluacion\redaccion\ejecutar_extraccion.bat piloto` (qwen2.5:7b, 10 casos, W1 y W2, 20 peticiones; solo comprueba que el JSON se lee) y después `ejecutar_extraccion.bat completo`, que deja el informe en `informe_extraccion_R1.txt`. El equipo no debe suspenderse.

## 7. Desviaciones
- **La prueba completa se ejecutó dos veces** (22/12 20:48 – 23/12 05:42 y 23/12 12:20 – 16:26), con el mismo lanzador, que añade líneas a los mismos ficheros. Hay 5 940 peticiones en vez de 2 970. El análisis previsto se hace sobre la **primera tanda** (`informe_extraccion_R1_tanda1.txt`); la segunda es una repetición completa no planificada. `informe_extraccion_R1.txt` suma las dos. Las tandas se distinguen por el identificador de sesión y los datos no se han modificado.
- En la primera tanda, la sesión 1 de qwen2.5:14b a T = 0,7 duró 305,8 min en vez de unos 13 (probable suspensión del equipo, sin confirmar). No hubo errores ni respuestas sin datos; el tiempo medio de esa celda (73,8 s) no es representativo.
