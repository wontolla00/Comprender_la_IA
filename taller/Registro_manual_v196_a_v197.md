# Registro v196 → v197 (08/12/2026)

**Qué se hizo.** Petición del autor: corregir los saltos de línea en el fragmento 0479 y en cualquier otro bloque de código con el mismo defecto.

**Origen.** Al preparar la ejecución local del ejercicio 1.5 (Ollama) se vio que `"\n".join(...)` y dos `print(f"\nPregunta…")` llevaban un salto de línea real dentro de la cadena. Defecto anterior a v195 (ya estaba en el `index.html` de v195).

**Barrido.** Script sobre todos los `<pre>` de `manual/src`: líneas con número impar de comillas (dobles y simples) fuera de triples comillas. Encontrados: 0479 (3), 0176 §6.x (2 `print`), 0193 §7.x (1 `print`). Descartado: 0206 §8.7b, cadena YAML entre comillas partida (válida en YAML).

**Verificado.** Los tres bloques compilan con `compile()` tras quitar la etiqueta de verificación. Pruebas: volátil, cifras, menciones, accesibilidad, cajas, fragmentos, resultados, remisiones y `test_completo` (1.083 ids únicos) en verde; línea base regenerada.

**Fallos y malos resultados.** (1) Mi primera comprobación de compilación dio falso negativo: incluía el texto de la etiqueta («·», «✓») dentro del código; se repitió quitándola. (2) El barrido solo detecta comillas impares: otros fallos de escape (p. ej. `\t` convertido en tabulador) no se buscaron. (3) Ningún bloque se ha ejecutado, solo compilado.

**Prueba del ejercicio 1.5 (autor, 08/12/2026 ~20:31, Windows, Python 3.13, Ollama local; modelo de generación sin confirmar, el script ponía `llama3.2`; embeddings `all-MiniLM-L6-v2`).** Se ejecutó el código del manual con los saltos de línea corregidos y el cliente cambiado a Ollama. Resultado: corre sin errores; las tres respuestas son correctas y se ciñen al contexto (22 días; teletrabajo hasta dos días, sin inventar; plazo de un mes del RGPD). Distancias mínimas: 0,947 (vacaciones), 0,935 (teletrabajo), 0,545 (RGPD). **Mal resultado:** en vacaciones y teletrabajo la distancia del fragmento correcto apenas se separa de la del siguiente (0,947 vs 0,957; 0,935 vs 1,023), efecto probable de usar un modelo de embeddings centrado en inglés con texto en español (hipótesis, no medida). **Sin resolver:** la llamada final `detectar_fuera_de_cobertura` no imprimió aviso, es decir, la distancia mínima de la pregunta del salario mínimo fue ≤ 1,5; con distancias de las preguntas cubiertas en torno a 0,5–0,95, el umbral 1,5 del manual no detecta nada. Se añadió al script local un `print` del valor para medirlo.

**Prueba de recuperación ES/EN (autor, 08/12/2026 ~20:37, `taller/test_recuperacion_es_en.py`; 10 documentos, 10 preguntas cubiertas y 6 no cubiertas, redactadas por Claude; una sola ejecución; distancia = L2 al cuadrado).**

| Modelo | Dirección | top1 | dist. mín. cubiertas | dist. mín. no cubiertas | AUC |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 | ES→ES | 7/10 | 0,76 [0,54–0,93] | 1,05 [0,85–1,24] | 0,93 |
| all-MiniLM-L6-v2 | EN→EN | 10/10 | 0,59 [0,31–1,14] | 1,77 [1,38–1,92] | 1,00 |
| all-MiniLM-L6-v2 | ES→EN | 2/10 | 1,78 | 1,78 | 0,47 |
| all-MiniLM-L6-v2 | EN→ES | 3/10 | 1,61 | 1,65 | 0,55 |
| paraphrase-multilingual-MiniLM-L12-v2 | ES→ES | 7/10 | 16,4 | 35,6 | 0,97 |
| paraphrase-multilingual-MiniLM-L12-v2 | EN→EN | 8/10 | 18,5 | 42,1 | 1,00 |
| paraphrase-multilingual-MiniLM-L12-v2 | ES→EN | 8/10 | 19,7 | 40,3 | 1,00 |
| paraphrase-multilingual-MiniLM-L12-v2 | EN→ES | 7/10 | 19,2 | 37,2 | 0,98 |

**Lectura.** (1) Con el modelo del manual, en inglés la recuperación y la detección de preguntas no cubiertas funcionan limpiamente; en español, top1 baja a 7/10 y los rangos se solapan (cubiertas hasta 0,93, no cubiertas desde 0,85): ningún umbral las separa del todo. (2) **El umbral 1,5 del manual no detecta ninguna pregunta no cubierta en español** (máximo observado 1,24). (3) Cruzar idiomas con el modelo del manual es azar (top1 2–3/10). (4) El modelo multilingüe mantiene AUC 0,97–1,00 en las cuatro direcciones, pero no mejora el top1 en ES→ES (7/10) y empeora en EN→EN (8/10 frente a 10/10).

**Límites y fallos.** Muestra pequeña y propia; no se inspeccionaron los fallos de top1 (algunas preguntas pueden ser ambiguas, p. ej. antelación de vacaciones frente a días de vacaciones); el modelo multilingüe es de paráfrasis, no de recuperación, y no normaliza los vectores: **sus distancias (9–51) no son comparables en escala con las de all-MiniLM (0–2)**, solo lo es el AUC; no se probó ningún modelo de recuperación multilingüe (p. ej. familia e5) y no se afirma nada sobre ellos. Conclusión solo orientativa.

**Pendiente.** Prueba real del ejercicio 1.5 por el autor con Ollama (`taller/ejercicio_1_5_original_ollama.py`); al tener la salida, anotar fecha, modelo y versión de Python y cambiar la etiqueta «No verificado».
