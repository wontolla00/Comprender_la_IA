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
