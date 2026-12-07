# Registro v187 → v188 (07/12/2026)

**Qué se hizo.** Fila de Context Rot y matiz de RIKER en la nota de §0.4.6. Copia de la v187 en `archivo/Comprender_la_IA_2026_v187.html`. La nota recoge ahora siete pruebas e informes.

**Verificado.**
- Context Rot (trychroma.com/research/context-rot, página leída mediante resumen automático): informe técnico de Chroma de 14/07/2025 (Hong, Troynikov, Huber), 18 modelos, tres tareas (NIAH ampliado, LongMemEval con 306 consultas, repetición de palabras). El rendimiento baja con la longitud en todos los experimentos; no hay cifra global, solo gráficos. Los Claude alucinan menos y se abstienen más; los GPT alucinan más. Límites que declaran los autores: no exhaustivo, longitud y dificultad no del todo separadas, mecanismos sin explicar.
- RIKER original (arXiv 2601.08847v2, PDF leído mediante resumen automático): tasas de fabricación de Qwen3 a 32K / 128K / 200K: 235B 34,1 / 20,0 / 24,5 %; Coder-480B 6,8 / 15,8 / 24,1 %; Next-80B 40,9 / 9,6 / 15,2 % (el 32K de este podría ser un artefacto por pocas preguntas); 30B 45,5 / 47,1 / 43,6 %; Coder-30B 68,2 / 61,7 / 61,8 %; 4B 54,5 / 32,5 / 33,0 %. La fabricación es la tasa de error en preguntas sobre entidades o campos que no existen en el corpus.

**Resultados negativos.**
- El «Qwen3 de 20 % a 36 %» del post no coincide con ninguna fila de esa tabla. Lo más cercano, Qwen3-235B, baja de 34,1 % a 20,0 % y sube a 24,5 %, que es lo contrario o algo distinto.
- Context Rot no da las cifras que citaba el post; las cifras de curvas solo están en gráficos.
- Corrección propia: la nota decía que la alucinación «crece con el contexto» sin matices; en RIKER no ocurre en todos los modelos. Corregido en v188.

**Conflicto de interés.** El hallazgo de que los Claude alucinan menos en Context Rot favorece a Anthropic: se cita tal cual lo dicen los autores y con la salvedad de que son modelos de 2025.

**Sin fuente (no entra).** Baromètre y carta de Flint (enlaces no encontrados), Microsoft Research (abril 2026), Bill Gates, Duminil-Copin. La cita de Laurent Alexandre se descartó por decisión del autor.
