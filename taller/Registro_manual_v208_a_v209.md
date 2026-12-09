# Registro v208 → v209 (09/12/2026)

**Qué se hizo.** Verificación de §1.5 pedida por el autor. El texto del código (comentario de chunking) ya estaba aplicado en v199 y es coherente con las pruebas 3–5 del índice. Se corrigieron cuatro imprecisiones del texto de los avisos. v208 queda en `archivo/Comprender_la_IA_2026_v208.html`.

**Texto retirado (literal) → nuevo.**
- `(AUC entre 0,60 y 0,79).` → añade «en las medias por modelo y banco; cerca del azar, ≈ 0,5, con all-MiniLM-L6-v2 al cruzar idiomas» (AUC 0,49–0,54 en `resultados_recuperacion.txt`).
- `solo separa las preguntas ajenas en inglés (distancia media ≈ 1,7)` → `solo parece separar… (distancia media a su trozo más cercano ≈ 1,7)` + aviso de que ≈1,7 y ≈1,06 son 2 × la distancia coseno medida, no ejecutadas con Chroma.
- `mismos bancos sintéticos, una ejecución): sin solape, solo el 85–91 % de las preguntas tenía su hecho entero` → `banco sintético B, una ejecución): … el 85–91 % de los hechos quedaba entero` + nota de que la mejora de acierto (~10 puntos) es comparable al IC.
- `trunca aproximadamente la mitad de los trozos o más.` → `trunca el 74–78 % de los trozos (en inglés, ninguno); acortar el trozo no mejoró su acierto en español.`

**Verificado contra el registro.** Límites de 256/128/512 tokens (256 y 512 confirmados por `max_seq_length` en la parte 2 del chunking; 128 de paraphrase-multilingual figura en el registro de recuperación, parte 2), 85–91 % → 96–98 %, 10/15/20 % indistinguibles, 60–150 palabras sin ganador común, rangos de AUC.

**No verificado.** Las medias ≈1,7 y ≈1,06 siguen sin medirse con Chroma (se derivan del coseno). El 128 de paraphrase-multilingual se comprobó después (09/12/2026) en el `sentence_bert_config.json` de cada modelo en Hugging Face (copias en caché leídas con WebFetch, fechadas 10–17/10/2026 en el caso de los dos MiniLM, sin fecha en e5): `all-MiniLM-L6-v2` 256, `paraphrase-multilingual-MiniLM-L12-v2` 128, `multilingual-e5-small` 512. Es el valor declarado, no el `max_seq_length` de un modelo cargado; eso lo mide `datos_evaluacion/test_chroma_distancias.py` (preparado, sin ejecutar). El comentario de código «sin solape se pierden hechos cortados por la mitad» se sostiene con el 85–91 % de hechos intactos, no con una prueba del mecanismo.
