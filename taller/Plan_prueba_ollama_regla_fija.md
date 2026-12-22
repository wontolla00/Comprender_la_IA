# Plan preregistrado: regla de cálculo fija con modelos locales (Ollama), respuesta directa frente a cálculo a la vista

Fecha del plan: 21/12/2026. Se redacta y se comitea **antes de ejecutar nada**; las desviaciones posteriores se anotan al final (§9) con fecha.
Ficheros: `datos_evaluacion/redaccion/test_regla.py` (ejecutor), `analiza_regla.py` (análisis), `ejecutar_regla.bat` (lanzador), `fase2_reglas.py` y `escenarios_v1.json` (reglas y casos).

## 1. Motivo
En la prueba 5 reducida en chats (fila 23 del índice) los servicios con una regla de cálculo fija fallaron de forma sistemática en ciertos prompts. En el diagnóstico manual posterior (5 datos, un intento por servicio y prompt) cuatro de cinco servicios acertaron al repetir el prompt mostrando el cálculo paso a paso, y uno falló por un error de suma. Los chats no permiten fijar temperatura ni semilla ni repetir de forma barata, así que no separan el error sistemático del ruido de sesión. Los modelos locales sí.

## 2. Pregunta
Con una regla fija y una respuesta correcta única, ¿mejora la exactitud de un modelo local cuando se le pide mostrar el cálculo antes del resultado (C) en lugar de responder solo con el JSON (D)? ¿Dónde fallan sin cálculo: en las sumas que caen en el límite entre dos tramos de la conversión?

## 3. Diseño
- **Casos:** los 90 de `escenarios_v1.json` (3 escenarios × 30), redacción W1 (español, base). Solo W1: la pregunta es sobre el cálculo, no sobre la redacción (límite, §8).
- **Prompt D:** el de la fase 2 tal cual (regla + datos + «Responde solo con un JSON»), `format: json`, 60 tokens máximos.
- **Prompt C:** el mismo, sin la línea «Responde solo con un JSON…» y con el bloque «Antes de dar el JSON final, muestra tu cálculo paso a paso: 1) cada dato, el valor que lees y los puntos que le asignas según la tabla; 2) la suma total de puntos; 3) el tramo de la tabla de conversión y su probabilidad. Después da el JSON final…» (texto libre, 900 tokens máximos, se guarda la respuesta completa).
- **Respuesta correcta:** única, calculada por `fase2_reglas.py` (`prob_regla`). Los 90 casos tienen suma de puntos conocida; **41 de 90 caen en un límite de tramo** (suma en {2, 4, 6, 8, 10, 12, 14}: S1 15, S2 14, S3 12), definición fijada aquí.
- **Modelos principales:** `llama3.1:8b`, `qwen2.5:7b`, `qwen2.5:14b` (los de la prueba 3), Ollama con `OLLAMA_NUM_PARALLEL=1`. `qwen2.5:7b` se vuelve a descargar el 21/12/2026 y debe tener el mismo ID que en las tandas D1–D3 (`845dbda0ea48`; §9).
- **Condiciones por modelo:** T = 0,7 con 3 sesiones (análisis principal; semilla distinta en cada petición, derivada de sesión y posición) y T = 0 con 1 sesión (semilla 0; secundaria). En cada sesión las 180 peticiones (90 casos × D y C) van en orden aleatorio distinto. Total: 4 sesiones × 180 × 3 modelos = 2 160 peticiones, la mitad con cálculo.
- **Piloto (antes de la prueba completa, sin análisis):** `ejecutar_regla.bat piloto` = `qwen2.5:7b`, escenario S1, 10 casos, 1 sesión a T = 0,7, para medir velocidad y tasa de respuestas sin valor. Solo puede cambiarse el máximo de tokens de C o el análisis del último JSON si el piloto muestra un problema de formato, y se anota en §9.

## 4. Medidas
- **Acierto:** valor igual a la respuesta correcta. Un valor ausente (sin JSON válido o fuera de 0–100) cuenta como fallo en la exactitud y se informa aparte (porcentaje sin valor).
- Exactitud por modelo, condición, temperatura y tipo de caso (suma en límite / fuera de límite); error absoluto medio; segundos por petición; casos con la misma respuesta en todas las sesiones (consistencia).
- En C se conserva la respuesta completa para leer los fallos (suma mal, tramo mal, dato mal leído); ese recuento es manual y exploratorio.

## 5. Hipótesis
- **H1 (única confirmatoria):** la exactitud con cálculo a la vista (C) es mayor que con respuesta directa (D). Medida: a T = 0,7, por caso, diferencia exactitud(C) − exactitud(D) (media de las 3 sesiones), promediada entre los 3 modelos; IC 95 % por bootstrap sobre los casos (2 000 remuestreos, semilla 20261221). **APOYADA** si el IC del agregado es > 0 y el IC de al menos 2 de los 3 modelos también es > 0; si no, NO APOYADA (incluida la dirección contraria o un efecto nulo).
- H2 (exploratoria): en D, la exactitud es menor en los casos con la suma en un límite de tramo que fuera de límite; en C, la diferencia se reduce.
- H3 (exploratoria): C aumenta la consistencia entre sesiones (más casos con la misma respuesta en todas las sesiones).
- H4 (exploratoria): los fallos que quedan en C son sobre todo errores de suma (como el de Mistral en el diagnóstico manual) y no de lectura de la tabla.
- Cualquier otro análisis (por escenario, por temperatura, por tamaño de modelo) es descriptivo.

## 6. Reglas de lectura
Se informan las tres cifras (D, C, diferencia) por modelo y el agregado, también si H1 no se apoya. Los resultados negativos van al registro igual que los positivos. No se compara con los chats como si fueran un mismo experimento: los modelos, los prompts (en C el bloque es el mismo que en la versión A manual, pero la versión B no se usa) y el control de temperatura son distintos.

## 7. Ejecución y tiempo
Los lanza el autor en su Windows (`ejecutar_regla.bat piloto`, después `ejecutar_regla.bat completo`). Estimación con el piloto (21/12/2026): con `qwen2.5:7b`, unos 3 s por petición en D y unos 9 s en C, es decir unos 17 min por sesión de 180 peticiones y alrededor de 1 h 10 min por modelo (4 sesiones); `llama3.1:8b` debería ser similar. La condición C con `qwen2.5:14b` (parcialmente en CPU con 8 GB de VRAM) domina el total: se espera 2 o 3 veces más, de modo que el conjunto estaría en torno a 5–6 h, sin medir. Si el tiempo es excesivo, se puede lanzar un modelo cada vez: `python test_regla.py --modelo <modelo> --sesiones 3 --temperatura 0.7 --dia R1`.

## 8. Límites previstos
Solo W1 (no mide si el efecto del cálculo a la vista depende de la redacción); 90 casos de 3 escenarios sintéticos; tres modelos pequeños o medianos, distintos de los de los chats,  el prompt C cambia además de «mostrar el cálculo» el formato de salida (texto libre frente a JSON forzado), de modo que la diferencia es de la combinación; una sola regla (tablas aditivas) y una sola formulación del bloque C; la exactitud con T = 0 es una sola sesión.

## 9. Desviaciones
- 21/12/2026: el primer intento del piloto (qwen2.5:7b, S1, 10 casos) devolvió HTTP 404 en las 20 peticiones y el resumen del modelo no tenía digest: el servidor de Ollama no listaba `qwen2.5:7b`. No hay datos, no afecta al diseño. Cambio operativo: `test_regla.py` aborta de inmediato si el modelo no figura en `/api/tags`. El fichero de ese intento se conserva fuera del análisis.
- 21/12/2026 (antes de ejecutar nada): se propuso sustituir `qwen2.5:7b` por `qwen3:8b` (con `think: false`) porque `qwen2.5:7b` ya no estaba instalado; el autor decide volver a descargar `qwen2.5:7b` y la sustitución se deshace. Nunca se ejecutó con `qwen3:8b`. El código de `test_regla.py` conserva `think: false` para los modelos `qwen3*` (no se usa en este plan). Condición: tras la descarga, `ollama list` debe mostrar para `qwen2.5:7b` el ID `845dbda0ea48`; si es otro, no se lanza nada hasta decidirlo y anotarlo aquí.
- 21/12/2026: piloto con `qwen2.5:7b` correcto (0 respuestas sin valor sobre 20; ID `845dbda0ea48`); no hace falta cambiar el máximo de tokens ni el análisis del JSON final. Se lanza la prueba completa tal como está en este plan.
- 22/12/2026: prueba completa ejecutada según el plan (2 160 peticiones, lanzada modelo a modelo, como prevé §7). Incidencia: suspensión del equipo durante qwen2.5:7b a T = 0, con 2 peticiones con error. El análisis es el preregistrado, sin cambios. Resultados en el Registro.
