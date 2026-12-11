# Registro v213 → v214 (11/12/2026)

**Cambios.**
- §3.1b (fragmento 0072): la frase «Qué pasa con los LLM no se trata aquí.» se sustituye por la medición de qwen2.5:7b sobre Belebele (confianza media 0,99 por probabilidad de la letra frente a acierto 0,88–0,92; ECE 0,07–0,11; la confianza verbalizada toma casi solo dos valores, AUROC 0,54–0,60) con la advertencia de un solo modelo y una sola tarea. Nueva nota tras la lista de Platt e isotónica: ECE 0,07–0,11 → 0,03–0,05 con ≥ 120 ejemplos; con 30, Platt baja el ECE y mantiene el Brier, la isotónica baja menos y lo empeora (0,108 frente a 0,104, es); con 240–450 la isotónica gana por poco en es/fr y no en en; Brier de la isotónica sobre sus datos de ajuste 0,05 frente a 0,11 en datos nuevos (n=30).
- §3.7 (fragmento 0082): la nota de umbrales añade la medición con descomposición en afirmaciones por LLM (39 preguntas, qwen2.5:14b descompone y juzga): 0,70/0,75 bloquean el 46 %, 1,00 el 92 % castigando al 15 % de las buenas (5 % contando frases).

**Verificación.** Cada cifra se comparó con `resultados_calibracion_qwen2.5_7b.txt` (recalculado tras corregir el ajuste de Platt) y `resultados_faithfulness2_qwen2.5_14b_B.txt`. Las columnas de Platt de la primera salida del script (`..._platt_defectuoso.txt`) NO se usan: eran un defecto del ajuste (divergencia con confianzas casi constantes).

**Registro completo de las pruebas.** `taller/Registro_evaluacion_recuperacion_chunking.md` (secciones «Faithfulness con descomposición…» y «Calibración de la confianza de qwen2.5:7b…»), `taller/Indice_pruebas.md` (filas 13 y 14), scripts `test_faithfulness_2.py` y `test_calibracion.py`, salidas `.txt` y `.csv` y cachés de las respuestas del LLM (`cache_faithfulness2_qwen2.5_14b.json`, `cache_calibracion_qwen2.5_7b.json`) en `taller/datos_evaluacion/`.

**No verificado / límites.** Un solo modelo por prueba; la normalización de logprobs de Ollama no se contrastó con otra implementación; faltan el corpus A y otros jueces en faithfulness y otros modelos en calibración; no se audita caso a caso si las buenas castigadas lo son por el descomponedor o por el juez.
