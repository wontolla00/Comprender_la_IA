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
