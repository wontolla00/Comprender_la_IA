# Registro v236 → v237 · Cap. 8, B6 · 2026-12-17

## Verificado (lectura directa)
- Azure OpenAI reasoning models (Microsoft Learn, act. 15/12/2026, PDF aportado por David): tokens de razonamiento ocupan contexto y se facturan como salida; `max_completion_tokens` cubre razonamiento + salida; respuesta «incompleta» posible sin texto visible; reservar ≥ 25.000 tokens al explorar; parámetros no admitidos (`temperature`, `top_p`, `max_tokens`, …) en los modelos distintos de GPT-6 Astra; la tabla marca `temperature`/`top_p` como compatibles en GPT-6.
- NeMo Guardrails `openai_reasoning` (v0.25.0): o-series y gpt-5+ requieren `max_completion_tokens`; rechazan `temperature`/`stop` en la mayoría de la familia.
- VentureBeat 12/09/2024 (cita la documentación de OpenAI para o1): prompts directos; instrucciones y few-shot «pueden no mejorar el rendimiento y a veces lo perjudican»; evitar CoT explícito; limitar contexto adicional en RAG. Analytics Vidhya 17/02/2025: empezar sin ejemplos, añadirlos si hace falta (fuente secundaria).
- dspy.ai `ChainOfThought` (copia 15/12/2026): por defecto razonamiento nativo con `reasoning_effort="low"` configurable; en LMs sin razonamiento nativo pide un plan corto; `result.reasoning` «no es una explicación garantizada».
- dspy.ai `dspy.LM` (copia 17/12/2026): `LMConfigurationError` si `_is_openai_reasoning_model` y `(temperature and temperature != 1.0) or (max_tokens and max_tokens < 16000)`; `temperature=0` NO dispara el error (es falsy); `max_tokens` por defecto = 1000 sí lo dispara. No se vio el patrón de nombres de modelos (¿incluye gpt-5?).

## Descartado por no verificado o mal usado
- AutoDSPy (EMNLP Industry 2025): existe, pero mide modelos pequeños (GPT-2 como política, LLaMA-3.1-8B), no modelos de razonamiento; no respalda «cuesta más con modelos de razonamiento».
- MIPROv2 «10-50 pruebas», GEPA «100-600 evaluaciones»; «instrucciones poco portables»; fallo de clasificación de `gpt-5-chat` en Azure: sin comprobar.
- Fuentes de baja calidad no abiertas: skillsmp.com, hilo de Hacker News.

## Hipótesis sin medir (solo taller, no van al manual)
Tareas simples donde un modelo no razonador barato gana en coste y latencia; latencia estricta; trazas de razonamiento de `BootstrapFewShot` como ruido en modelos que ya razonan; auditoría basada en `result.reasoning`. Regla práctica propuesta por una de las respuestas: contraproducente cuando coinciden tarea sin razonamiento profundo, presupuesto ajustado y optimización pesada.

## Nota
Dos respuestas externas (pegadas por David) contribuyeron la distinción «optimizar el razonamiento» frente a «optimizar lo que lo rodea»; en el manual figura como criterio de diseño, no como resultado.
