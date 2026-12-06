# Registro v184 → v185 (06/12/2026)

**Qué se hizo.** Nota «Matiz (2026-12)» en §0.4.6 con cinco pruebas de alucinación y lo que mide cada una. Copia de la v184 en `archivo/Comprender_la_IA_2026_v184.html`.

**Origen.** Carta de Benoît Raphaël (Flint, 29/11/2026) y su «baromètre des hallucinations», que se descarta como fuente y no se cita (no se localizó el baromètre). Triaje `2026-12-06 (o)`, CI-HB-1.

**Verificado.**
- Vectara (GitHub, copia del 10/11/2026, ranking actualizado el 22/10/2026): GPT-5.4 nano 3,1 %, mini 5,5 %, base 7,0 %, pro 8,3 %; GPT-5.2 8,4 % (razonamiento bajo) y 10,8 % (alto); Gemini 2.5 Pro 7,0 %; Gemini 4 Argon 12,1 %; Opus 5.5 9,9 %. Métrica = 100 menos consistencia factual (HHEM-2.3), por resumen. La página muestra 458 commits y no menciona 258 versiones.
- HalluHard (arXiv 2602.01031): Opus 4.5 más de 30 % con web y 60 % sin ella; la página de resultados define por afirmación (5 por respuesta) en derecho, investigación y medicina, y por respuesta en programación. La tabla de halluhard.com no cargó.
- RIKER (Roig, arXiv 2603.08274): 1,19 % la mejor a 32K, 5-7 % los de primer nivel, casi se triplica a 128K.
- AA-Omniscience: definición de la tasa de alucinación (incorrectas / incorrectas + parciales + no intentadas) en la página oficial; índice con Opus 5.5 = 46 en la copia consultada. El triplete del post (66 aciertos, 20 fallos, 14 abstenciones) es coherente con ese 46 (66 − 20) y con «6 de 10» (20 / 34 = 59 %), pero no se vio por modelo.
- FaithBench (NAACL 2025): detectores cerca del 50 % de acierto.

**Sin verificar (no entra en el manual).** FACTS Grounding (18-32 % de fallos en el post); «94 de cada 100» y «15 de cada 100» cuando el modelo no sabe (solo una fuente secundaria poco fiable); Qwen3 de 20 % a 36 %; cifras de Context Rot; 47-86 % de HalluHard sin web para cinco modelos; Opus 5.5 con web (8 de 100) y sobre documento (casi 1 de 3); la cita de Laurent Alexandre (55 % a 0 %, 1,4 % para Claude), la frase de Bill Gates, el caso Duminil-Copin y el estudio de Microsoft Research de abril de 2026; el propio baromètre.

**Conflicto de interés.** Se citan cifras de modelos de Anthropic, y el análisis lo hace un modelo de Anthropic. Las de Opus 5.5 salen de Vectara y de Artificial Analysis, no del post.

**Pendiente.** Abrir FACTS Grounding, Context Rot (informe de Chroma) y las tablas de HalluHard y AA-Omniscience por modelo si se quiere ampliar la nota.
