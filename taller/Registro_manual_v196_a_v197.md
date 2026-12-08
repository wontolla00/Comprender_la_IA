# Registro v196 → v197 (08/12/2026)

**Qué se hizo.** Petición del autor: corregir los saltos de línea en el fragmento 0479 y en cualquier otro bloque de código con el mismo defecto.

**Origen.** Al preparar la ejecución local del ejercicio 1.5 (Ollama) se vio que `"\n".join(...)` y dos `print(f"\nPregunta…")` llevaban un salto de línea real dentro de la cadena. Defecto anterior a v195 (ya estaba en el `index.html` de v195).

**Barrido.** Script sobre todos los `<pre>` de `manual/src`: líneas con número impar de comillas (dobles y simples) fuera de triples comillas. Encontrados: 0479 (3), 0176 §6.x (2 `print`), 0193 §7.x (1 `print`). Descartado: 0206 §8.7b, cadena YAML entre comillas partida (válida en YAML).

**Verificado.** Los tres bloques compilan con `compile()` tras quitar la etiqueta de verificación. Pruebas: volátil, cifras, menciones, accesibilidad, cajas, fragmentos, resultados, remisiones y `test_completo` (1.083 ids únicos) en verde; línea base regenerada.

**Fallos y malos resultados.** (1) Mi primera comprobación de compilación dio falso negativo: incluía el texto de la etiqueta («·», «✓») dentro del código; se repitió quitándola. (2) El barrido solo detecta comillas impares: otros fallos de escape (p. ej. `\t` convertido en tabulador) no se buscaron. (3) Ningún bloque se ha ejecutado, solo compilado.

**Pendiente.** Prueba real del ejercicio 1.5 por el autor con Ollama (`taller/ejercicio_1_5_original_ollama.py`); al tener la salida, anotar fecha, modelo y versión de Python y cambiar la etiqueta «No verificado».
