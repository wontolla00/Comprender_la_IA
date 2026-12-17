# Registro v223 → v224

Cambios de texto (Cap. 6 y una caja del Cap. 5), a partir de `taller/Informe_revision_cap6.md` puntos 1–5.

Fuentes consultadas el 16/12/2026: MeMo (arXiv 2605.15156, tablas de NarrativeQA, ruido, fusión y coste); LightRAG (arXiv 2410.05779, tabla de tasas de victoria); GraphRAG (arXiv 2404.16130, 72–83 %/72–80 % de comprehensiveness); documentación de Ollama (contexto por VRAM); configuración de Qwen2.5-7B para la caché KV (cálculo propio).

Salvedades. Las cifras de MeMo, LightRAG y GraphRAG se leyeron mediante la herramienta de lectura de páginas (copias en caché), no con el PDF abierto a mano. Las tres etapas del protocolo de MeMo se redactaron primero solo a partir de los nombres de etapa y dos descripciones eran inexactas («localiza las entidades de la pregunta»; «ancla la pregunta»). El 17/12/2026 se contrastaron con §4.4 del paper (Grounding: sub-preguntas respondidas por separado por el MEMORY; Entity identification: rondas de consultas que acotan la entidad; Answer seeking and synthesis: hechos de apoyo y síntesis; presupuestos de interacción 1/7/8) y se corrigieron. «+30 % sobre GraphRAG» no se localizó en lo leído y se retira (no se afirma que no exista). Las 6 barras del gráfico son del paper; los números 6,22 y 5,16 (HippoRAG2 a N) y +0,55/−1,77 (MeMo a N) proceden de la misma lectura.

Tests: ver CHANGELOG v224.
