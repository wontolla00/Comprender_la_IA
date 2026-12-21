# Informe de revisión: material preliminar, Cap. 0 y Cap. 1 (21/12/2026)

Alcance: fragmentos 0003–0012 (portada, índice, guías de lectura, intro del Módulo 1), Cap. 0 (0012–0031, 0469–0475, 0476) y Cap. 1 (0032–0059, 0477). Solo lectura: **no se ha modificado el manual**. Texto leído desde `manual/src/frag/`; widgets no probados en navegador.

## A. Errores o imprecisiones comprobados (propuesta: corregir)

| Id | Fragmento | Problema | Propuesta |
|---|---|---|---|
| Z1 | 0011 | Dice «Cuatro capítulos» y la tarjeta dice «5 capítulos» (Caps. 0–4). | «Cinco capítulos que traducen…» |
| Z2 | 0004 | «443 entradas» pero el índice tiene 447 `toc-item`. La cifra caduca con cada cambio. | Sustituir por «más de 440 entradas» (o quitar la cifra). |
| Z3 | 0050 | Título «hoja de cálculo de 4.000 millones de celdas» y el texto habla de 7B parámetros. | «…de 7.000 millones de celdas». |
| Z4 | 0050 | «Un modelo de 7B tiene ~280 matrices de este tamaño». 7.000 M / 16,8 M ≈ 417. | «equivale a unas 400 matrices de este tamaño». |
| Z5 | 0050 | «Cabe en 8 GB de VRAM» (LoRA): un 7B en 16 bits ya ocupa ≈14 GB solo en pesos; 8 GB vale con cuantización a 4 bits (QLoRA). | «Con el modelo base cuantizado a 4 bits (QLoRA) cabe en unos 8 GB de VRAM (estimación del autor sin medición, dic. 2026).» |
| Z6 | 0047 | Late chunking: se citan Voyage 3 y Cohere Embed v4 como embedders válidos. No consta que devuelvan vectores por token (requisito del método). Jina lo ofrece en su API (blog Jina, 22/08/2024) y el paper probó jina-v2/v3 y nomic. Además «uno o dos órdenes de magnitud más barato» no tiene fuente. | «exige un embedder de contexto largo que devuelva vectores por token (Jina v3, que lo ofrece en su API, o nomic-embed-v1.5 con pesos abiertos); los que solo devuelven un vector por texto no sirven.» y «…a coste de embedding, no de LLM: bastante más barato (sin cifra publicada comparable; mídelo)». |
| Z7 | 0057, 0058 | «Zhang et al., UC Berkeley / Microsoft»: el PDF (arXiv 2403.10131) lista solo UC Berkeley. | «Zhang et al., UC Berkeley, 2024». |
| Z8 | 0058 | La caja dice que el 80/20 «no es un resultado del paper». El paper (§4.4, Fig. 5) sí cita P = 80 % como proporción que mejora RAG, y dice que el óptimo varía (40, 60, 100 %). Verificado en el PDF. | «En el paper original (§4.4, Fig. 5) una fracción P de las preguntas conserva el documento oráculo y el resto solo lleva distractores. La P óptima varió según el conjunto de datos (40 %, 60 % y 100 %) y el texto destaca P = 80 % como una proporción que mejora RAG; no hay una proporción universal, y el 80/20 de este manual es ilustrativo.» |
| Z9 | 0050 (panel «Anatomía», checklist), 0054 (glosario RAFT) | Presentan 80/20 como regla; el glosario dice que el 20 % sin oráculo fuerza «memorización». | Añadir «(proporción ilustrativa, ver §1.8)». Glosario: «el 20 %, no; así el modelo no depende de tener siempre el documento correcto en el contexto». |
| Z10 | 0023 | Texto: «temperatura alta (> 1.0)»; la tabla marca «alta creatividad» desde 0.8 y «errático» desde 1.2. | «Con temperatura alta (por encima de ≈0.8–1.0)…» |
| Z11 | 0476 | La «Lección del mundo real» da cifras concretas (12 %, Recall@5 > 0.85, umbral 0.72) sin fuente. Erratas: «alucinoar», y «…falsa.Contramedidas» sin espacio. | Rotularla «Caso ilustrativo (compuesto, no una medición publicada)»; «alucinar»; añadir el espacio. |
| Z12 | 0003 | El caso de apertura (RAG de una empresa de logística, 30 días) no tiene fuente. | Rotular «Caso ilustrativo». (Decisión de estilo del autor.) |
| Z13 | 0004, 0047 | Insignias de fecha «2025-11» desfasadas (índice revisado el 20/12/2026; §1.4 verificada hoy en lo del late chunking). | Cambiar a «2026-12». |
| Z14 | 0012 | Primer objetivo: «Explicar — Explicarás con tus palabras…» (verbo duplicado; los otros dos no lo repiten). | «Explicar con tus palabras por qué un LLM no es una base de datos…» |

## B. Decisiones del autor (no toco sin tu indicación)

- D1. **Rutas (0003, 0007, 0008):** los Caps. 21–22 no aparecen en las rutas Ingeniero, Arquitecto ni Gobernanza, aunque el Cap. 21 es «recomendado si tu sistema recupera contenido externo o usa herramientas». Propuesta: añadir el Cap. 21 a esas tres rutas.
- D2. **Orden del Cap. 0:** el índice y el texto ponen §0.2 antes de §0.1.3b–0.1.5; §0.2.6 lo asume con una remisión adelantada. Es deliberado; solo dejo constancia.
- D3. **Cifras de lectura no medidas:** «~5 horas» (0011), «33 secciones plegadas… unas 32.000 palabras» (0006). Propuesta: medirlas con un script o rotularlas «orientativo».
- D4. **«Billones»** (0.2.7): en español = 10¹²; en inglés «billion» = 10⁹. Conviene comprobar la versión EN/FR.

## C. Verificado en esta revisión

- Aritmética de LoRA (0050, calculadora, checklist): 4096² = 16.777.216; r=8 → 65.536 pesos (0,39 %); multiplicadores ×2, ×0,25 y ×0,5; α=128 para r=64. Correcto.
- Late chunking: arXiv 2409.04701 (Günther, Mohr, Williams, Wang, Xiao; Jina AI). Correcto.
- RAFT: arXiv 2403.10131; §4.4 (P %); GPT-4-1106 como generador de CoT (§4.2). Correcto.
- Marcado de texto: Claude usa un método basado en SynthID-Text (Anthropic, 14/08/2026; EU AI Act, art. 50, desde 02/08/2026). Coherente con 0058.
- Contextual Retrieval (35 % / 49 % / 67 %) coherente entre 0039 y 0047; la aritmética «5 % → ≈2 puntos» es consistente. **No** contrastado con el blog en esta ventana.

## D. No verificado (queda marcado)

- 0475: cifras de Vectara, HalluHard, RIKER, AA-Omniscience, FACTS Grounding, Context Rot, FaithBench (FACTS necesita captura o PDF).
- 0058: Sander et al. (5 % / p<10⁻⁵) y afiliaciones; 0.4.4: BitNet (arXiv 2410.16144, «el mayor entrenado es de 2,4 mil millones»; no hallé uno mayor, pero no lo he podido cerrar).
- Widgets de Cap. 0–1 (simulador de tokens, atención, softmax, temperatura, pipeline, chunking, calculadora LoRA): sin prueba en navegador.

## E. Prueba de widgets de los Caps. 0–1 (21/12/2026, jsdom headless)

Chrome no abre `file://` y el servidor local de la máquina de trabajo no es alcanzable desde el navegador, así que la prueba se hizo con jsdom (Node 22): carga de `index.html` y 89 elementos interactivos entre `#cap0` y `#cap2` (clics, entradas de texto, selects, rangos), buscando excepciones. Limitaciones: jsdom no dibuja (canvas) ni mide layout; no sustituye la prueba visual.

- **Error real (preexistente desde v189): Checkpoint del Cap. 1, pregunta 1 (0046).** Los tres botones tienen el `onclick` roto: el texto de la explicación contiene `\"` dentro de un atributo con comillas dobles. El HTML se parte y cada clic lanza «SyntaxError: Invalid or unexpected token», sin retroalimentación. Preguntas 2 y 3 funcionan. Es el único `onclick` con sintaxis inválida de todo el manual (comprobado con `new Function` sobre todos).
- Widgets que usan canvas (modo atención causal/bidireccional): fallan solo porque jsdom no implementa `getContext`; no es un fallo del manual.
- El resto de widgets (tokenizador, softmax, temperatura/top-k/top-p, pipeline, selector de chunking, calculadora LoRA, selector de arquitectura, niveles de alucinación): sin excepciones al interactuar.

## F. D4 cerrado: «billones» (21/12/2026)

El repositorio contiene solo la versión en español (no hay versiones EN/FR del manual en él). «Billón» aparece en 0022, 0102, 0123, 0128, 0216, el índice temático y dos fragmentos volátiles de modelos (BitNet, Phi-3). Todos los usos son coherentes con la acepción española (10¹²): 1,4 billones de tokens (Chinchilla), más de 15 billones (Llama 3), 4 billones (BitNet), 3,3 billones (Phi-3). Los miles de millones se escriben «mil millones» o «70.000 millones». Sin errores. Riesgo residual: un lector acostumbrado al inglés puede leer «billion» (10⁹). Mejora opcional, no aplicada: una nota breve en la primera aparición (0022) del tipo «billones = 10¹², trillions en inglés». Si existe una versión EN/FR del manual fuera de este repositorio, conviene traducir «billones» por «trillions»/«mille milliards» según el caso.

## G. Cierre de verificaciones pendientes (21/12/2026)

**G1. FACTS Grounding (0475), con capturas de David de la página de Kaggle (21/12/2026).**
- La página dice «Updated 13 décembre 2026» (el manual decía 14/11/2026) y lista 32 modelos (el manual decía 24).
- Puntuación: del 20,1 % (gpt-oss-120b) al 84,2 % (GPT-6.1 Terra, ±1,7). El manual daba el 48,6 % (Gemini 3 Flash Preview) como mínimo: ese modelo está en el puesto 31 (la cifra queda parcialmente tapada por un globo en la captura; privada 48,5 y pública 48,7), pero hay un modelo por debajo.
- Claude: Sonnet 5.5 62,5 % (puesto 21), Opus 5.5 62,4 % (22), Haiku 5.5 57,0 % (26): coinciden con el manual.
- Método (texto de la página): ejemplos con instrucción de sistema, petición del usuario y documento de contexto (máximo 32k tokens); respuesta larga; evaluada por un conjunto de modelos juez automáticos; 1.719 ejemplos (860 públicos y 859 privados); el resultado de la tabla cubre ambos conjuntos; la puntuación va con intervalo (±1,7 a ±2,4). Existe la v2, que mejora los jueces de la v1.
- Propuesta de texto de la fila: «Clasificación actualizada el 13/12/2026, con 32 modelos (capturas del 21/12/2026). La puntuación de Grounding va del 20,1 % (gpt-oss-120b) al 84,2 % (GPT-6.1 Terra). Claude Opus 5.5 marca 62,4 %, Sonnet 5.5 62,5 % y Haiku 5.5 57,0 %. Con el mismo modelo, las otras tres dimensiones dan resultados muy distintos.» Y en «Qué mide»: «…puntuadas por un conjunto de modelos evaluadores (1.719 ejemplos, la mitad públicos y la mitad privados; documentos de hasta 32k tokens)». En «Límites»: quitar «no se leyó en la página cómo se calcula la puntuación»; sustituir por «se leyó en capturas de la página el 21/12/2026».

**G2. Contextual Retrieval (Anthropic, 19/09/2024).** Confirmado en el blog: top-20; fallo de recuperación 5,7 % → 3,7 % (−35 %) con embeddings contextuales; → 2,9 % (−49 %) con BM25 contextual; → 1,9 % (−67 %) con reranking (partiendo de los 150 mejores). Coinciden 0039 y 0047; la cuenta «≈2 puntos» es exacta (5,7 → 3,7).

**G3. Sander et al. (arXiv 2402.14904v2, NeurIPS 2024), con el PDF de David.**
- Confirmado: «open-weight… p-value < 10⁻⁵ … when as little as 5 % of training text is watermarked». Afiliaciones: Meta FAIR, École polytechnique, Inria Rennes.
- Corrección en 0058: el manual dice que para el caso API «no hay cifra publicada». El paper sí lo mide (modelo cerrado): con supervisión directa (el detector conoce los prompts de entrenamiento), p < 10⁻¹⁰ con solo el 1 % de datos marcados; sin supervisión «es menos potente y exige una proporción mayor de datos marcados» para llegar a p < 10⁻⁵ (cifra solo en la Fig. 5). 
- Corrección: el paper usa dos familias de marca (Kirchenbauer et al., lista verde; Aaronson y Kirchner, muestreo), no solo «tipo green-list».

**G4. BitNet (0125 y §0.4.4).** El manual dice que «el entrenado más grande [con esa técnica] es de 2,4 mil millones». Falcon-Edge (TII, 15/05/2025) publica Falcon-E-1B y Falcon-E-3B, preentrenados con la arquitectura BitNet (ternarios de forma nativa): 3.000 millones > 2.400 millones. Bonsai 8B no cuenta (compresión posterior de un modelo ya entrenado). No he encontrado ninguno mayor, pero no puedo descartarlo. Propuesta: «el mayor entrenado de forma nativa con esta técnica que he podido comprobar es de 3.000 millones de parámetros (Falcon-E-3B, de TII); el de Microsoft, BitNet b1.58 2B4T, tiene 2,4 mil millones».
