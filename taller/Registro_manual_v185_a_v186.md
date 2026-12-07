# Registro v185 → v186 (07/12/2026)

**Qué se hizo.** Corrección de la nota «Matiz (2026-12)» de §0.4.6 (v185) tras leer dos fuentes más. Copia de la v185 en `archivo/Comprender_la_IA_2026_v185.html`.

**Errores de v185 que se corrigen.**
- AA-Omniscience: la nota decía 6.000 preguntas y un índice de 46 para Opus 5.5 en una copia sin fecha. La página vigente (consultada el 07/12/2026) es la v1.1, con 3.000 preguntas (6.000 en la v1 del artículo). Opus 5.5 (máximo esfuerzo) marca 48 de índice y 50 % de alucinación. El 46 y el triplete 66/20/14 del post cuadran entre sí, pero corresponden a otra versión del conjunto.
- HalluHard: la nota llamaba a Opus 4.5 «el mejor de los evaluados» sin distinguir. Con web lo es (30,2 %); sin web el mejor es GPT-5.2-thinking (53,8 %).

**Verificado hoy.**
- HalluHard, PDF subido (arXiv 2602.01031v1), tabla 3: sin web, media de 53,8 % (GPT-5.2-thinking) a 85,1 % (GPT-5-nano); Opus 4.5 60,0 %; con web, Opus 4.5 30,2 % y GPT-5.2-thinking 38,2 %. Se muestrean 5 afirmaciones por respuesta; en programación se cuenta por respuesta.
- AA-Omniscience v1.1 (artificialanalysis.ai, leído en Chrome el 07/12/2026): índice máximo 67 (Fable 5.2, máximo); precisión máxima 79 %; tasa de alucinación en el gráfico de 30 modelos entre 8 % (Gemini 4 Hydrogen) y 89 % (Tencent Hy4); más baja de los 183, 4 % (Gemini 4 Carbon Medium y Argon High); Opus 5.5 50 %, Sonnet 5.5 43 %, Haiku 5.5 34 %, Fable 5.2 59 %, GPT-6 Luna 79 %. Valores leídos en la gráfica, no en tabla: la tabla de datos pide cuenta de pago y no se usó.

**Resultados negativos.**
- El «94 % frente a 15 %» del post no aparece en el gráfico de 30 modelos (máximo 89 %); no se puede descartar para los otros 153.
- El «47-86 % sin web» de HalluHard no sale de la tabla 3 (rango de medias 53,8-85,1 %).
- Kaggle (FACTS): las capturas aportadas muestran la media de 4 dimensiones y la fecha (actualizada el 14/11/2026; Opus 5.5 66,5 %), pero no la columna Grounding. El «18-32 %» sigue sin comprobar.

**Conflicto de interés.** Se citan cifras de modelos de Anthropic y el análisis lo hace un modelo de Anthropic.

**Pendiente.** Columna Grounding de Kaggle; Context Rot (informe de Chroma); RIKER original para el «Qwen3 20 a 36 %».
