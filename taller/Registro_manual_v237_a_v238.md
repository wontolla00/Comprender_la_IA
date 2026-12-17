# Registro v237 → v238 · corrección propia · 2026-12-17

**Error mío (v237):** afirmé que el valor por defecto de `max_tokens` (1.000) dispara el `LMConfigurationError`. Lo tomé de un fragmento de búsqueda con la firma `max_tokens: int = 1000`, que correspondía a una versión antigua. David pegó una respuesta externa que lo corrigió; lo comprobé en https://dspy.ai/current/api/models/LM/ (copia 17/12/2026): `temperature=None`, `max_tokens=None`; la condición `(temperature and temperature != 1.0) or (max_tokens and max_tokens < 16000)` es falsa con `None`.

**Lección de método:** una firma sacada de un fragmento de búsqueda puede ser de otra versión; contrastarla con la página `/current/` antes de escribirla en el manual.

**Matices de esa misma respuesta externa (taller, sin cambio en el manual):**
- El issue #9032 de DSPy sobre `gpt-5-chat` en Azure: no comprobado por mí; si se usa, presentarlo como caso histórico (no se sabe si está corregido).
- Que `openai/gpt-5` entre en la comprobación: el propio mensaje de error lo usa como ejemplo; el cuerpo de `_is_openai_reasoning_model` sigue sin verse.
- «Instrucciones optimizadas poco portables»: hallazgo real pero no específico de modelos de razonamiento.
