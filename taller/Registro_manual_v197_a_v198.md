# Registro v197 → v198 (08/12/2026)

**Qué se hizo.** Petición del autor: «aplica los tres» (propuestas 1–3 de §1.5) y dejar el diseño del chunking para el día siguiente. Solo se toca `manual/src/frag/0479_html_s15-ejercicio-rag.html`.

**Cambios (texto nuevo, sujeto a aprobación del autor).**
1. Etiqueta del bloque: «No verificado en esta edición · requiere clave de API» → «Probado 08/12/2026 con Ollama local».
2. Comentario añadido en el docstring de `detectar_fuera_de_cobertura`: «OJO: 1.5 es solo un valor de partida; calíbralo con tus datos (ver aviso bajo el código).»
3. Párrafo final sustituido por: (a) qué se probó (Windows, Python 3.13, modelo local vía Ollama con `OpenAI(base_url=…, api_key="ollama")`; tres preguntas respondidas correctamente; no probado con `gpt-4o-mini`); (b) aviso del umbral (AUC 0,60–0,79 en preguntas cercanas al tema; media L2² de ajenas ≈1,7 en inglés y ≈1,06 en español con MiniLM; datos sintéticos, un solo troceo); (c) aviso del modelo (top1 63–85 % EN frente a 52–59 % ES con MiniLM; 67–84 % ES con multilingual-e5-small; prefijos `query: `/`passage: ` y `normalize_embeddings=True`; no ejecutado dentro del ejercicio).

**Texto retirado (literal).**
- Etiqueta: `No verificado en esta edición · requiere clave de API`
- Párrafo: «No verificado por el autor en esta edición: el modelo (gpt-4o-mini) y el umbral de distancia 1,5 son orientativos; ajústalos a tu entorno.»

**Origen de las cifras.** `taller/datos_evaluacion/resultados_recuperacion.txt` y `taller/Registro_evaluacion_recuperacion_chunking.md` (A = Meta, B = ChatGPT gratuito, según declara el autor; los nombres de fichero sugieren lo contrario). Rangos citados: top1 por chunk en misma lengua, ambos bancos; AUC de preguntas cercanas; distancias medias en L2² de Chroma (distancia coseno ×2 con vectores normalizados). Las medias ≈1,7 y ≈1,06 vienen de las distancias coseno medias de C1 (EN ≈0,84–0,87, ES ≈0,53) multiplicadas por 2 (L2² = 2 × distancia coseno con vectores normalizados): conversión mía, no medida directamente con Chroma.

**No verificado / límites.** (1) La conversión a L2² no se ejecutó con Chroma. (2) Datos sintéticos generados por LLM externos, con errores documentados en el registro de evaluación. (3) Un solo troceo (ventanas de 150 palabras). (4) El modelo local usado el 08/12 no está confirmado (el script ponía `llama3.2`); por eso el texto no nombra modelo. (5) El fragmento con `multilingual-e5-small` no se ejecuta en el ejercicio. (6) §6.x, §8.5 y §8.9 siguen usando `all-MiniLM-L6-v2` sin aviso: decisión del autor.

**Fallos.** Ninguno nuevo en esta versión; el bloque de código recompila tras la edición.

**Pendiente.** Diseño del test de chunking (aplazado). Revisión de las 14 preguntas C2 marcadas en A y 2 en B.

**Aplazado (09/12/2026, decisión del autor).** Extender el aviso del modelo de embeddings a §6.x, §8.5 y §8.9: se decide después del test de chunking. Propuesta: una línea de remisión a §1.5 en §6.x (ejemplo de recuperación con `all-MiniLM-L6-v2`); en §8.5 y §8.9 solo si el ejemplo se ejecuta con textos en español (no leídas todavía). El aviso del umbral no aplica: ninguna de las tres usa el umbral 1,5 (§8.9 solo tiene `umbral_degradacion=0.05`). Las cifras medidas son de recuperación de fragmentos; no generalizar a similitud o clasificación.
