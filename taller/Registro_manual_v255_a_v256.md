# Registro v255 → v256 (23/12/2026)

Origen: revisión mensual de contenidos volátiles. David aprobó los puntos 1 (voz) y 2 (ejemplos de código).

## Qué se hizo
- §22.3: texto y fila de la tabla de TTS. §22.5: transcripción y «Llamadas a API de voz».
- `gpt-4o` / `gpt-4o-mini` → `gpt-6-luna` en §6.10, §7.2, §8.2, §8.5, §8.6, §8.9, §9.7, §22 y ejercicio 15.
- Las menciones a artículos que usaron GPT-4o-mini y la medición de coste del 18/12 se dejan como históricas.

## Verificado
- Fechas y sustitutos: https://developers.openai.com/api/docs/deprecations (23/12/2026, copia almacenada).
- `gpt-6-luna`: esfuerzo de razonamiento `none` admitido y `temperature` solo sin razonamiento (documentación de OpenAI, vía búsqueda).
- DSPy 3.5.1 y cliente `openai` 3.76.1 contra un servidor simulado: los parámetros salen como se espera y DSPy no lanza error con `gpt-6-luna` (sí con `gpt-5-mini` y `o3-mini`).

## No verificado
- Ningún ejemplo se ha ejecutado contra la API de OpenAI (sin clave).
- `reasoning_effort` con Ollama.
- `gpt-realtime-2.1-mini` para leer texto: no se ha probado.
- La estimación de coste de indexación de §6.10 es un cálculo, no una medición.

## Pendiente
- Puntos 3 a 12 y las dudas de la revisión mensual, sin aplicar: `taller/Revision_volatil_2026-12-23_pendientes.md`.
