# Registro v223 → v224

Cambios de texto (Cap. 6 y una caja del Cap. 5), a partir de `taller/Informe_revision_cap6.md` puntos 1–5.

Fuentes consultadas el 16/12/2026: MeMo (arXiv 2605.15156, tablas de NarrativeQA, ruido, fusión y coste); LightRAG (arXiv 2410.05779, tabla de tasas de victoria); GraphRAG (arXiv 2404.16130, 72–83 %/72–80 % de comprehensiveness); documentación de Ollama (contexto por VRAM); configuración de Qwen2.5-7B para la caché KV (cálculo propio).

Salvedades. Las cifras de MeMo, LightRAG y GraphRAG se leyeron mediante la herramienta de lectura de páginas (copias en caché), no con el PDF abierto a mano. Las tres etapas del protocolo de MeMo se redactaron primero solo a partir de los nombres de etapa y dos descripciones eran inexactas («localiza las entidades de la pregunta»; «ancla la pregunta»). El 17/12/2026 se contrastaron con §4.4 del paper (Grounding: sub-preguntas respondidas por separado por el MEMORY; Entity identification: rondas de consultas que acotan la entidad; Answer seeking and synthesis: hechos de apoyo y síntesis; presupuestos de interacción 1/7/8) y se corrigieron. «+30 % sobre GraphRAG» no se localizó en lo leído y se retira (no se afirma que no exista). Las 6 barras del gráfico son del paper; los números 6,22 y 5,16 (HippoRAG2 a N) y +0,55/−1,77 (MeMo a N) proceden de la misma lectura.

Tests: ver CHANGELOG v224.

## Contraste con los PDF (17/12/2026)

David aportó los PDF de MeMo, LightRAG, GraphRAG (Edge et al.) y Graph-R1; se leyeron con pdftotext.

- **MeMo.** Confirmado: Tabla 2 (53,58 / 26,62 / 23,21 con Gemini-3-F; 26,85 / 20,59 / 21,39 con Qwen2.5-32B-I); tres etapas del §4.4 y presupuestos 1/7/8; ruido (Tabla 3: 1×N; Tabla 17: 0N→2N, HippoRAG2 62,33→50,78 = 11,55); fusión (Tabla 6: −11,04 y −19,11); GPU-h de generación 240/200/150 y de entrenamiento 180/150/90 (H200); generador Qwen2.5-32B-Instruct, MEMORY Qwen2.5-14B; NarrativeQA sin documentos negativos; no hay fila de GraphRAG (solo se cita en referencias). Observación: el paper dice que el modelo fusionado supera a todos los baselines de recuperación, pero con Executive Qwen (15,81) queda por debajo de NV-Embed-V2 (20,59) y HippoRAG2 (21,39); solo con Gemini (34,47) los supera.
- **LightRAG.** Tabla 1 confirmada: 61,2–83,6 % de comprehensiveness frente a NaiveRAG; 49,6–54,4 % frente a GraphRAG; diversity frente a GraphRAG 59,2–77,2 %. El juez es GPT-4o-mini. El paper no usa comunidades; los modos son low-level, high-level y hybrid (ablación) más NaiveRAG como baseline. Sin test de significación; el paper habla de «supera consistentemente» a GraphRAG, y el manual lo matiza como «cerca del empate» (lectura propia, corregida de «empate técnico»).
- **GraphRAG (Edge et al.).** 72–83 % (podcasts) y 72–80 % (noticias) de comprehensiveness frente a RAG vectorial, p<.001. Confirmado.
- **Graph-R1.** Confirmado: F1 7B 57,82 (Tabla) / 57,28 (texto), StandardRAG 32,05, Search-R1 46,19; 5.120 de entrenamiento y 128 de prueba por conjunto; 4 A100 de 80 GB; GPT-4o-mini para el conocimiento; recompensa de formato 0,5 por paso con tope 1. La cabecera del PDF dice 43rd ICML (2026).
