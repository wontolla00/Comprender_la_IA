# Informe de revisión — Apéndice C, referencias técnicas (0444–0449)
Fecha: 20/12/2026. Solo lectura; propuestas Q1–Q7 a la espera de aprobación. Verificación a nivel de resumen (WebSearch).

## Verificado
- ColBERTv2: arXiv 2112.01488 (2/12/2021), publicado en NAACL 2022 (ACL Anthology 2022.naacl-main.272, julio 2022). El manual dice «2021/2023»: el 2023 no tiene respaldo.
- vLLM/PagedAttention (Kwon et al., SOSP 2023, arXiv 2309.06180): «2–4× de throughput con la misma latencia respecto a sistemas de referencia como FasterTransformer y Orca». El manual dice «respecto a serving naïve».
- KuzuDB: repositorio archivado el 10/10/2025 (versión final 0.11.3) tras la adquisición de Kùzu Inc. por Apple (acuerdo 9/10/2025; The Register 14/10/2025; MacRumors 11/02/2026). Fork comunitario: LadybugDB (MIT; un mantenedor lo afirma en el foro de Julia). El manual lo recomienda para prototipos sin avisar.
- Jina Reranker v3: 0,6 B parámetros, listwise, arXiv 2509.25085, publicado 1–3/10/2025; licencia CC-BY-NC-4.0 (uso comercial requiere contacto con Jina); existe v3.5 (Hugging Face). «93 idiomas»: no hallado en las fuentes consultadas (solo «18 idiomas» en MIRACL).
- LlamaIndex: la clase de chunking semántico se llama SemanticSplitterNodeParser (documentación oficial); SemanticChunker es la clase de LangChain (langchain_experimental).
## No verificado
- BGE-Reranker-v2-m3 «~500 ms para 20 docs en CPU»; Late Chunking (autores, arXiv 2409.04701); PropertyGraphIndex; ContextualCompressionRetriever; «Buena documentación en español»; Hugging Face traduce papers; Midudev y Dotcsv; comunidad LangChain en español; The Batch «tiene versión en español» (la búsqueda no halló ninguna edición en español); «OpenAI Function Calling Best Practices, actualizada 2024-2025».

## Aplicado Q1–Q7 (20/12/2026, tras «si»)
- 0445: ColBERTv2 «2021 — NAACL 2022»; BGE «cifra no verificada»; Jina v3: 18 idiomas (MIRACL), v3.5, licencia CC-BY-NC-4.0.
- 0446: KuzuDB archivado (oct. 2025, v0.11.3, forks como LadybugDB), solo POC con versión fijada; «no verificada» en la documentación en español de PropertyGraphIndex.
- 0447: SemanticChunker → SemanticSplitterNodeParser (LlamaIndex).
- 0448: vLLM «2-4× frente a FasterTransformer y Orca, según el artículo (2023)».
- 0449: documentación de OpenAI sin año; traducciones de Hugging Face y comunidad LangChain «no verificada»; The Batch «(en inglés)» (no se halló edición en español).
- Pruebas locales: fragmentos 0 problemas; remisiones 33/0; cifras OK. Entra en v251.
