# Cap. 8 — cambios aplicados a fragmentos pendientes de versión (política: 1 versión cada 3 capítulos, David 18/12/2026)
Estos cambios están en `manual/src/frag/` pero NO en `index.html` ni en `archivo/` hasta la próxima versión (prevista: v245 al terminar el Cap. 10).

## B11 (aprobado 18/12/2026)
- §8.4c (0201): «corpus labellisé» → «corpus etiquetado».
- §8.8 P-3 (0207): «POSITIVA, NEGATIVA o NEUTRAL» → «POSITIVO, NEGATIVO o NEUTRO» (coherente con §8.2).
- §8.3 (0198): «Máximo 5-7 instrucciones claras» → «Orientativamente, 5-7 instrucciones claras como máximo (heurística del autor, no medida)».
- Sin tocar: «20 instrucciones contradictorias diluyen las importantes» (sin fuente; candidato a B13).
Al versionar: añadir EDITADOS en tests/test_volatil.py si falla «texto de v189 perdido», regenerar baseline, CHANGELOG y README.

## B12 (aprobado 18/12/2026: «aplica la definición más rigurosa y documentada») — §8.7, 0205_html_cap87
- Fila «MLflow (plugin) / versionado básico como artefactos» → «MLflow (Prompt Registry)»: versiones inmutables con comparación y alias (p. ej. production).
- Nota bajo la tabla con la descripción oficial, fechada y con fuentes.
Fuentes (consultadas 17-18/12/2026, WebFetch = resumen de modelo, no texto íntegro):
- mlflow.org/docs/latest/genai/prompt-registry/: nombre «Prompt Registry»; versiones inmutables con diff; alias mutables (production); pestaña Prompts; parte del propio MLflow (no dice «plugin»). No indica desde qué versión existe.
- mlflow.org/faq: «largest open source AI engineering platform for agents, LLMs, and ML models»; LLMs y agentes: observabilidad, evaluaciones, Prompt Registry, AI Gateway «for managing costs and model access»; ML: tracking, evaluación de modelos, registro, despliegue.
- mlflow.org/docs/latest/ml/model-registry/: sigue mencionando etapas Staging/Production, pero se centra en alias (champion) y etiquetas; no menciona «Archived» ni Projects.
Deliberadamente NO incluido (no verificado en páginas abiertas): quién creó MLflow y cuándo, Linux Foundation, «etapas obsoletas», sintaxis @alias, monitorización/deriva nativa, versión que introdujo el Prompt Registry.
Origen del cambio: cuatro definiciones de otros asistentes pegadas por David se contrastaron; ninguna se usó como fuente (una describía el MLflow antiguo; otras mezclaban datos no verificados).

## B13 (aprobado 18/12/2026, puntos 1-4) — nombres de modelo fechados
- §8.2 (0197): «Modelos como o1, o3 (OpenAI) o Gemini 2.0 Flash Thinking» → «Los modelos de razonamiento (por ejemplo o1, o3, GPT-5/6 o Gemini Thinking; nombres de dic. 2026, que cambian rápido)».
- §8.4b (0200): «con o1, o3 o DeepSeek-R1» → «con modelos como o1, o3, GPT-5/6 o DeepSeek-R1 (nombres de dic. 2026)».
- §8.8 (0207): aviso de compresión sin nombres de modelo.
- §8.5, §8.6, §8.9 (0203, 0204, 0209): comentario «ejemplo fechado (dic. 2026): usa el modelo que tengas» tras `dspy.LM('openai/gpt-4o-mini' …)`.
- Sin tocar: `gpt-4o` en §8.2 (ya «ejemplo fechado») y «Llama 3» en la tabla de §8.4d (sección ★).
- Límite: no se ha verificado qué modelos de OpenAI están hoy retirados; «GPT-5/6» se toma de la lista ya aprobada en §8.5 y de fuentes vistas (documento de Azure del 15/12/2026).

## C1 (aprobado 18/12/2026) — §8.4c (0201)
Apertura de §8.4c sustituida por «Este apartado amplía el few-shot de §8.2 a dominios con lenguaje específico. Funciona como un interruptor de sesgo: …». Se elimina la definición duplicada y la afirmación sin fuente «mayor retorno por inversión para dominios con lenguaje específico». Hallazgo: el informe decía que §8.4b también repetía el few-shot; no es así (es zero-shot).
Aplazados a la revisión del Cap. 10: C2 (colocación de §8.4d, ★) y C3 (mover §8.8b, ★, al Cap. 10; referencias a revisar: índice general 0004, 0287 s124c, índice de conceptos del autor 0430, 53-indice-tematico.js, orden.txt).
Cap. 8 revisado: A1-A12, B1-B13 y C1 aplicados; versión pendiente (v245, tras Cap. 10).
