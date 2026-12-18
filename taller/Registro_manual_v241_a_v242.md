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
