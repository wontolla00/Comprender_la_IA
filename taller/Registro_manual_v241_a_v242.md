# Registro v241 → v242 (18/12/2026) — Cap. 8, B9 (parcial)

## Aplicado (puntos 1-4 aprobados por David)
Ver CHANGELOG v242. Ninguna cifra cambia de valor; solo se etiqueta como orientativa del autor (sin fuente ni medición).

## Pendiente: punto 5 (coste del ejercicio, §8.9)
«<$1 con gpt-4o-mini» no está medido. Solo el ejercicio 1 llama a un LLM; los 2-4 usan respuestas simuladas.
Script: `taller/medir_coste_ejercicio_8_9.py` (Ollama + DSPy; cuenta llamadas, tokens y tiempo; recuento aproximado o200k).
- NO se ha ejecutado: el entorno de la nube no tiene dspy. Solo se comprobó que compila (py_compile).
- El dataset es sintético (20 hechos); no es el golden dataset del lector, así que mide el orden de magnitud del mecanismo, no su caso.
- Riesgos: la forma de `lm.history` (campos `usage`, `messages`, `outputs`) puede variar entre versiones de DSPy; un modelo de razonamiento agotaría max_tokens=200.
- Cuando David lo ejecute, anotar resultado (también si falla) en este registro y decidir el texto de §8.9.

## Intento 1 de la medición (18/12/2026 11:12, resultado negativo)
`python ...medir_coste_ejercicio_8_9.py --modelo qwen2.5:14b` con DSPy instalado por David (Python 3.13, motor lm15 vendorizado en `dspy/_vendor/lm15`):
falló con `LMNotConfiguredError: empty credential under 'ollama'`. Causa: el script pasaba `api_key=""`; esta versión de DSPy rechaza la credencial vacía y no usa variable de entorno de respaldo. Error mío al escribir el script sin poder probarlo.
Corrección: `api_key="ollama"` (valor ficticio; Ollama no autentica). Pendiente de reintento.
Observación: esta versión de DSPy tiene un motor de LM distinto al que asumí; `lm.history` y `usage` podrían diferir.

## Intento 2 (18/12/2026 11:13, resultado negativo)
Con `api_key="ollama"` el error pasó a `404 page not found (ollama, HTTP 404)` en `lm15/providers/openai_chat.py`. Hipótesis (no verificada): el motor pide la ruta de chat sobre la base `http://localhost:11434` sin `/v1`; Ollama expone su API compatible con OpenAI en `/v1/chat/completions`. Cambio: base por defecto `http://localhost:11434/v1`. Pendiente de reintento.

## Intento 3 (18/12/2026 11:15) — medición lograda
Con base `http://localhost:11434/v1`: ejecución completa en 99,8 s. Datos: `taller/datos_evaluacion/medicion_coste_ejercicio_8_9.json`.
- Modelo local qwen2.5:14b, DSPy 3.5.0; dataset sintético de 20 hechos (15/5), contextos de una frase.
- 14 llamadas (5 baseline + 4 compile + 5 eval optimizado); tokens modelo local 14.377 entrada / 463 salida; recuento aproximado o200k 12.292 / 415.
- Exactitud (coincidencia exacta): baseline 0 %, optimizado 60 % (5 ejemplos de test; no es una conclusión sobre DSPy, la métrica exacta es muy dura y n=5).
- Coste estimado con gpt-4o-mini a 0,15 / 0,60 USD por millón (entrada/salida; tarifa vista en agregadores con fecha 09/12/2026; la página oficial no mostró el precio en el extracto): ≈ 0,0021 USD.
Límites: contextos cortos y respuestas cortas; con un golden dataset real (contextos RAG de cientos de tokens) la entrada sería mayor; solo el ejercicio 1 llama a un LLM; recuento de tokens aproximado.
Incidencias: intento 1 `api_key` vacío; intento 2 404 por falta de `/v1` (ver arriba).
