# Registro v168 → v169 (benchmarks de agentes y harness, §13.16)

## Qué cambió
- `index.html`: nota `s1316-harness-2026-11` en §13.16, tras la nota `s1316-evals-2026-11` y antes del cierre del capítulo; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-11-30 (a)`) y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v168 en `archivo/`.
- Origen: infografía «AI Agent Harness» y artículo «The Agent Harness Playbook» (Saleamlak Asrat Shiferie, LinkedIn, 6/09/2026), pegados el 30/11/2026. Ni el post ni el autor se citan.

## Verificado
- LangChain, «Improving Deep Agents with harness engineering» (17/02/2026, fragmento de búsqueda): 52,8 → 66,5 en Terminal Bench 2.0 cambiando solo el harness, modelo fijo (gpt-5.2-codex); de fuera del top 30 al top 5.
- Zhang, Wang, Ge, Xu, Hamm y Reddy, «Stop Comparing LLM Agents Without Disclosing the Harness» (arXiv 2605.23950v1, 7/05/2026), artículo de posición, leído vía WebFetch (resumen, primeros 100.000 de 224.672 caracteres): 69,7 → 77,0 en Terminal-Bench 2 con el modelo fijo (cita [17]); hasta 15 puntos de variación solo por andamiaje en SWE-bench Verified (monitor independiente [4]); Claude Opus 4.5 en SWE-bench Pro: 45,9 % con el andamiaje SEAL y 55,4 % con Claude Code; experimento factorial propio (100 tareas de SWE-bench Verified, GLM-5.1, GPT-5.4, Kimi K2.6): varianza de harness 7,80 veces la del modelo, inversiones de ranking en seis de nueve comparaciones; recomendaciones («ficha de harness» de siete capas, protocolo de harness fijo o factorial); límites (tareas largas, modelos comparables, evidencia observacional, dos ejecuciones por celda, no se da por universal).
- Origen de la fórmula «Agent = Model + Harness»: Trivedy (LangChain, 10/03/2026); «harness engineering» circula desde febrero de 2026 (arXiv 2609.00006).

## Sin verificar
- No se leyó el resto del artículo de posición (a partir del carácter 100.000) ni las referencias [17] y [4]; las cifras de 69,7 → 77,0 y de 15 puntos se toman del propio artículo.
- No se leyó la entrada de LangChain entera, solo el fragmento.
- La afirmación del artículo del post (modelos de gama media con buen harness superan «de forma rutinaria» a la inteligencia bruta) no tiene fuente en el post y la evidencia hallada no la demuestra: solo mide el mismo modelo con harness distintos. No se incluye.
- El manual no se leyó entero: se contrastó con §8.0b, §13.15, §13.16 y búsquedas de harness, scaffold, andamiaje y benchmark.

## Decisiones
- Nota corta pedida por el autor, en §13.16 (fiabilidad y evaluación de agentes) y no en §13.15, que trata de otra cosa (procedencia perdida en el arnés de evaluación); se enlazan.
- Cifras como orden de magnitud, con quién las publica y sus límites.
- Sin push.
