# Registro v211 → v212 (10/12/2026)

**Cambio.** §2.4b (volátil/modelos): tabla de 7 configuraciones (MiniLM-L6, nomic, BM25, e5-small, bge-m3, e5-large, e5-base + bge-reranker-v2-m3) con MRR@10 en en/es/fr e IC95 % por bloques en es y fr, lectura breve y límites. §1.5: nota breve con las cifras de MiniLM frente a e5-base y enlace a §2.4b.

**Verificación.** Cada cifra y cada intervalo se copió de `resultados_belebele/resumen_belebele.txt` (ejecución completa del 10/12/2026) y se comprobó contra la salida pegada por el autor. Las 21 celdas de la tabla de §2.4b se recompararon por programa con `retrieval_por_config.csv` (0 diferencias); los IC de MiniLM citados en §1.5 (0,88–0,92 en inglés, 0,49–0,56 en español) también. Referencia verificada el 10/12/2026: Bandarkar et al., «The Belebele Benchmark: a Parallel Reading Comprehension Dataset in 122 Language Variants», ACL 2024 (Long Papers), pp. 749–775, aclanthology.org/2024.acl-long.44 (arXiv 2308.16884); la ficha de Hugging Face confirma 900 preguntas, 488 pasajes distintos con 1–2 preguntas cada uno y licencia CC-BY-SA 4.0. Cada pasaje de la prueba es el mismo en los tres idiomas (comprobado en el script).

**Decidido no incluir.** Parte B (preguntas sin respuesta), contrastes pareados y Holm completos, híbrido por modelo: quedan en el registro de pruebas para no cargar el manual.

**Pendiente.** Gte, jina y embeddinggemma sin evaluar; contaminación del benchmark sin comprobar; MIRACL/MKQA y textos oficiales (RGPD, AI Act) para chunking de documentos largos.
