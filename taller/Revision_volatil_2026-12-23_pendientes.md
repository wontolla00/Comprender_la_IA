# Revisión mensual de contenidos volátiles (23/12/2026): pendientes

Aplicado en v256: puntos 1 (voz) y 2 (modelos de OpenAI en código y texto). Quedan los puntos 3 a 12 y cinco dudas. Fuentes consultadas el 23/12/2026, varias en copia almacenada (Google, algunas de principios de noviembre). Volver a comprobarlas antes de aplicar.

## Verificado en fuente oficial, sin aplicar
3. §22.6, vídeo: Veo 3.1 preview se apagó el 22/10/2026; sustituto `gemini-omni-1.2-flash` (el texto dice «anunciada»). https://ai.google.dev/gemini-api/docs/models/veo-3.1-generate-preview
4. §22.10: Gemini Robotics-ER 1.6 apagado el 31/08/2026; lo sustituye ER 2 (30/07/2026). https://ai.google.dev/gemini-api/docs/robotics-overview
5. A.2: Opus 5.6 y Sonnet 5.6 ya tienen fuente oficial (4/20 y 2/10); quitar «según prensa». https://platform.claude.com/docs/en/build-with-claude/prompt-caching
6. A.2: Gemini 4 Carbon, 4/20 y caché 0,20 desde el 1/12; quitar «según prensa». https://cloud.google.com/model-garden/pricing
7. A.2: falta Gemini 4 Neon (3/15, caché 0,15). https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
8. A.2, nota de caché: el rango «2,5 %–10 %» no cubre DeepSeek Flash (2 %: 0,006 frente a 0,30). https://api-docs.deepseek.com/quick_start/pricing
9. §15.4b: 0,05× y mínimo de 512 tokens valen también para 5.6; la tabla pone Sonnet 5.5. La fila de Gemini 3.7 Flash (0,75) caduca el 1/1/2027 (pasa a 1,50). Mismas fuentes que 5 y 6.
10. A.1 y §9.5: citan Opus 5.5, Sonnet 5.5 y Gemini 4 Argon (retirado el 15/12; redirige a Carbon). https://ai.google.dev/gemini-api/docs/changelog
11. §9.1, ARC-AGI-3: Opus 5.6 marca 86,6 % en modo Standard (21/12), por encima del 83,0 % de la foto del 18/12. https://arcprize.org/results/anthropic-claude-opus-5-6
12. §16.3: añadir EN 18286:2026 (art. 17, presunción de conformidad; Decisión (UE) 2026/2274). https://digital-strategy.ec.europa.eu/en/library/first-harmonised-standard-supporting-ai-act-published-official-journal

## Dudoso o sin verificar del todo
- AI Act: las fechas del Digital Omnibus coinciden con fuentes secundarias; no se releyó el Reglamento. De las directrices de alto riesgo solo se encontró el borrador.
- §15.4b: la escritura de caché de Gemini (0,042) viene de OpenRouter; la página de Google Cloud no muestra cargo por escritura.
- §22.10: GR00T 2 tiene informe de diciembre (https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf); publicación del código sin confirmar. El manual dice N1.7.
- Fechas internas: los apéndices dicen «revisión enero 2027» y los temas 22/03/2027; quedan sellos de junio y julio de 2026.
- Fuera de lo volátil: la versión 2026-10-21 de la API de Anthropic rechaza `temperature`, `top_p` y `top_k` (https://platform.claude.com/docs/en/about-claude/model-deprecations); no se vio aviso en el capítulo de temperatura.

## No revisado
Herramientas (IBM, llm-d, RAGAS), hardware, MoE y cuantización, precios de embeddings, ElevenLabs y Deepgram, Kling, Seedance y Runway, licencias de modelos de imagen y los casos de ciberseguridad en su fuente original.

## Por decidir
Si las próximas revisiones solo proponen o dejan además preparados en una rama los cambios con fecha límite.
