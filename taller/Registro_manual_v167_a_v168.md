# Registro v167 → v168 (PII en la ruta de ingesta, §12.x)

## Qué cambió
- `index.html`: nota `cap12x-ingesta-2026-11` al final del bloque de PII de §12.x, antes del cierre del capítulo; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-11-29 (e)`) y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v167 en `archivo/`.
- Origen: infografía «How Sensitive Data Travels Through AI Systems» (Rathnakumar Udayakumar, @rathanuday), pegada el 29/11/2026. El post no se cita.

## Verificado
- OWASP GenAI, LLM08:2025 Vector and Embedding Weaknesses (WebFetch, resumen): lista de debilidades (acceso no autorizado y fuga de datos, fuga de contexto entre usuarios, inversión de embeddings, envenenamiento, alteración del comportamiento) y mitigaciones (control de acceso por permisos, validación de fuentes, clasificación de datos, registros de recuperación). La página no detalla la PII.
- Morris, Kuleshov, Shmatikov y Rush, «Text Embeddings Reveal (Almost) As Much As Text» (EMNLP 2023, arXiv 2310.06816; resumen y conclusión vistos en la búsqueda): 92 % de textos de 32 tokens recuperados exactamente, nombres completos en notas clínicas, conclusión de proteger los embeddings como el texto; límites: 32 tokens, parte de la información a 128, sin explorar más.

## Sin verificar
- El estudio de reproducibilidad (arXiv 2507.07700) no se leyó; la nota solo dice que existe. No se sabe si confirma o matiza el 92 %.
- El PDF o el texto íntegro de ambas fuentes no se leyó: solo el resumen de WebFetch y los fragmentos de la búsqueda.
- Que enmascarar antes de embeber cueste calidad de recuperación es razonamiento, no medida; la nota lo dice así.
- El manual no se leyó entero: se contrastó con §12.x y búsquedas de PII, vector, embedding y DLP (0 coincidencias de PII junto a vector o embedding antes de la nota).

## Decisiones
- Nota corta pedida por el autor («como nota corta»): un matiz, no una sección nueva.
- No se usa «DLP», que el manual no tiene y que el post usa solo como etiqueta.
- Sin push.
