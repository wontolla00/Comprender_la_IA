# Registro v206 → v207 (09/12/2026)

**Qué se hizo.** Decisiones A3 y A2 del informe del Cap. 3, aprobadas por el autor. v206 queda en `archivo/Comprender_la_IA_2026_v206.html`.

**Texto retirado (literal).**
- §3.4, celda de faithfulness: `Umbral orientativo: >0.75 para producción, pero varía por dominio, tipo de pregunta y modelo evaluador. No lo trates como universal.`
- §3.7, fila: `Faithfulness score < 0.7` / `Alto riesgo de alucinación`.
- §3.7, lección: título `Evaluación de LLM: la trampa del benchmark contaminado y la métrica equivocada`; cuerpo sobre un «equipo de product ML» (40 %, tres de veinte, 15 %), sin fuente en ningún documento leído.
- Simulador: umbral de faithfulness 0,75; aviso rojo con f < 0,60.

**Nuevo.** Valor de partida 1,0 en respuestas cortas, nota de umbrales del autor con el ejemplo medido, aviso ámbar en el simulador, lección con Lin 2004, SummEval y Palavalli et al. 2024.

**Verificado.** SummEval Tabla 2 (ROUGE-L, τ por sistema, 16 modelos): coherencia 0,0735, consistencia 0,1471, fluidez 0,2583, relevancia 0,2353 (pdftotext). Simulador en Chromium: f=45 rojo, f=80 ámbar, f=100 saludable.

**No verificado / límites.** Resultados de faithfulness: dos jueces de 7-8 B, n=40, un corpus, respuestas fabricadas, frases como afirmaciones (no la descomposición de RAGAS), y se registraron con la versión del script que fusionaba frases sin punto final (11/155 respuestas), corregida después y no repetida. Pendiente: repetir con un juez más pesado (lo ejecuta el autor). Los tests de Playwright no corren en este entorno.

**Fallos.** `test_volatil` pidió declarar los dos textos retirados en `EDITADOS`; hash del baseline actualizado.
