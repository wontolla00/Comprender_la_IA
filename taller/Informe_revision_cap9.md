# Informe de revisión — Cap. 9 «Modelos de razonamiento nativo» (18/12/2026)
Alcance leído: 0210–0227 (núcleo), volatil/modelos (caja de caducidad, 9.1 ARC-AGI-3 ★, 9.5, 9.7b), 9.6/9.6b (en 0218), 9.8 (0221/0223/0225), 9.9 (con el widget del árbol de decisión), 9.10 ★ y 9.10.5.
No se ha editado nada. Los widgets JS no se ejecutaron. WebFetch devuelve resúmenes de modelo, no el texto íntegro.

## A. Errores o contradicciones comprobadas
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| A1 | 9.6 «paradoja del razonamiento» + checkpoint 1 | «82,1 % en GPT-4o-2024-11-20 (vector específico de modelos de razonamiento)». arXiv:2407.16205 = «Reasoning as a Weapon: Adaptive Dual-Path Jailbreak Attack» (ReDPJ): 82,1 % GPT-4o-2024-11-20, 85,1 % Llama-3-8B-Instruct, 88,2 % DeepSeek-V3. Ningún modelo de razonamiento. La página no menciona «ABJ». | Quitar «específico de modelos de razonamiento» y la conclusión «más capaces = más vulnerables (o3, R1)» o presentarla como hipótesis; citar la fuente real; quitar la etiqueta «★ nuevo» (voz de proceso). Cambiar la pregunta 1 del checkpoint. |
| A2 | 9.6 Deliberative Alignment (tabla y recuadro AI Act) | Dice «razonamiento visible y auditable» para o1/o3, pero 9.1 dice que en o1/o3 la cadena no es visible. Contradicción interna con consecuencia de gobernanza (Art. 9-13). | Cualificar: auditable solo si el proveedor expone el razonamiento; dato de proveedor y fecha. |
| A3 | 9.8, tabla de selección, última fila | «reduce coste un 60-80 % vs. modelo gigante» sin fuente, en la misma sección que dice «Desconfía de rangos limpios sin autor ni metodología». | Quitar la cifra o marcarla sin medir. |
| A4 | 9.6 DeepSeek-R1 (cuadro y tabla) | «GRPO… sin prerrequisito de SFT previo» y «cold start» en la vía 1: mezcla R1-Zero (RL puro) con R1 (con datos de arranque). Mi comprobación de la página de arXiv no lo resolvió; falta el PDF. | Verificar con el PDF antes de tocar. |
| A5 | 9.10.5 LDT (arXiv:2605.08605, v2 de 05/11/2026) | La v2 resume 99,999 % en 422.786 puzzles Sudoku-Extreme, 4 errores en 1,27 M evaluaciones, y 99,8 % en Maze-Hard (1,8 M). El manual dice 100/100, «ninguna ejecución devolvió una solución errónea (3 seeds)» y 99,9 %. Autores en el manual: «Axiom, Amherst y Barnard» (no comprobado). 15 min en una B200, TRM 87,4 % y LLM 0 %: no aparecen en la página de resumen. Misma situación que Chakrabarti (v1 frente a v2). | Pedir el PDF v2 a David; actualizar cifras y la frase de soundness. |
| A6 | 9.4 y 9.6 | «Claude con extended thinking muestra el proceso». La documentación actual de Anthropic muestra bloques de pensamiento resumidos en su ejemplo; no hay página que lo generalice a todos los modelos. | Decir «resumido o completo, según el modelo». |
| A7 | 9.3, tabla | «o1/o3 no exponen el parámetro de temperatura»: sin fecha; el documento de Azure (15/12/2026) dice que temperature y top_p sí se admiten en GPT-6. | Fechar y cualificar (misma línea que §8.5). |

## B. Afirmaciones sin fuente o demasiado fuertes
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| B1 | 9.6, «Moderación a nivel de token» | «soft penalties en logits, temperature rescaling dinámico, repetition penalty sobre patrones restringidos» como mecanismos activos de modelos comerciales, con consejo de diagnóstico. Sin fuente; no encuentro respaldo. Riesgo alto de ser falso. | Retirar o presentar como hipótesis del autor con aviso. Decisión tuya. |
| B2 | 9.6 | «La innovación central de o1 fue reemplazar el juicio humano por RLVR»: OpenAI no ha publicado el método de o1 en ese detalle. | «según las descripciones públicas…» o atribuir solo a lo publicado (Tülu 3 para el término RLVR; DeepSeek-R1). |
| B3 | 9.6 | R1: «primera demostración pública y reproducible», «razón por la que son superiores» (momento aha), «la cadena es visible porque forma parte integral». Causalidad y primacía sin fuente. | Suavizar. |
| B4 | 9.6 | Todo el bloque RLHF → «GPT-4o, Claude 3.5 Sonnet, Llama 3 producto directo de este proceso»; BSPO, Bayesian RM, Iterated RLHF «2025-2026» sin referencias. Gao et al. (arXiv:2210.10760) ya está en 9.7b. | Citar Gao et al. para la sobreoptimización y dar fuente a BSPO o quitarla. |
| B5 | 9.6 | «500-1.000 ejemplos» para SFT con trazas, «SFT sin trazas destruye el razonamiento», «4-6 ejemplos de oro, >85 %». | Marcar orientativo (el 4-6/85 % ya lo es en §8.4c). |
| B6 | 9.2, 9.8 | «3-10×» sin fuente (en 9.2 es «orientativo»; en 9.8 y en el caso Meridian, no). Latencias 1-3 s y 10-30 s. | Marcar orientativo en los tres sitios. |
| B7 | 9.8 | «Beneficios documentados» (RAG + razonamiento) sin fuente; «RAFT con anotador de razonamiento generaliza mejor»; «agentic RAG, la variante más importante en adopción real en 2025». | Quitar «documentados»; marcar hipótesis; quitar el superlativo o fecharlo. |
| B8 | 9.9, widget del árbol de decisión | Costes («~0,001-0,01 €» … «~0,20-1,00 €»), latencias y niveles de riesgo inventados, sin etiqueta. Importa Google Fonts por @import dentro del iframe (petición externa). | Marcarlos «ilustrativos, no medidos» o quitar; quitar la dependencia externa. |
| B9 | 9.9 | «x3–x5 más caros por token» y «~3–5× una llamada simple»; el crecimiento N² ignora el prompt caching (§8.8). | Orientativo + una frase sobre caching. |
| B10 | 9.1, caja y 9.5 (volátil) | Modelos y tabla de recomendación ya históricos (o1, o3-mini, Gemini 2.0 Flash Thinking, Claude 3.7, GPT-4o, Claude 3.5). La caja de caducidad lo avisa, pero la tabla 9.5 sigue siendo una «guía». | Como en B13 del Cap. 8: categorías y ejemplos fechados. |
| B11 | 9.1 ARC-AGI-3 ★ (#73 del apéndice) | OpenAI (29/07/2026): GPT-5.6 Sol de 13,3 % a 38,3 % con dos ajustes de arnés. La tabla es de marzo. Es sección ★. | Una frase tras la tabla (texto sugerido en el juicio del apéndice) o fechar la tabla como histórica. Tu decisión. |
| B12 | 9.10.5 | Nombres de modelo («Claude Opus 4.6, GPT-5.4, DeepSeek V4-Pro»; «~1,6 billones») sin verificar; DeepSeek-V4 sigue pendiente. | Verificar contra el PDF del LDT. |
| B13 | 9.7b, 9.10 | Bien sustentadas en general. No revisé cada cifra contra su paper en esta pasada. | Pasada de verificación aparte si lo quieres. |

## C. Estructura
- C1: 9.6 (≈ 5.000 palabras, la mayoría del capítulo) mezcla entrenamiento, gobernanza (CAI, Deliberative, ABJ), fine-tuning, KL y checkpoint en una sola sección «Avanzado · Opcional». Candidata a dividir (9.6, 9.6c…) en el bloque de reestructuraciones.
- C2: 9.10.3 ya enlaza el patrón sándwich del Cap. 12 como ★; coherente con el glosario.
- C3: la tabla de 9.3 y la de §8.5 repiten la regla «CoT contraproducente»; ver redacción de §8.5 (B6 del Cap. 8) para uniformar.

## No verificado en esta pasada
AlphaGeometry «componente neuronal solo: 0»; Sharma et al. (cita de sycophancy); Deliberative Alignment (año y alcance); BSPO; cifras de los ejercicios no ejecutados (checkpoint, ASR 14 %→71 % es un ejemplo inventado, ver A1).

## Verificación de A5/B12 con el PDF v2 de arXiv:2605.08605 (aportado por David, 18/12/2026; 37 págs., NeurIPS 2026)
Leído con pdftotext: tablas 1-3, apéndice J, limitaciones. Autores y afiliaciones: Davis (Amherst College), Haller y Alfarano (Axiom), Santolucito (Barnard College, Columbia). La afirmación del manual «Axiom, Amherst y Barnard» es correcta.
| Afirmación del manual (§9.10.5) | Lo que dice el PDF v2 |
|---|---|
| LDT 800K: «100 / 100», entrenamiento «15 min (1× B200)» | Tabla 1: 4K pasos de entrenamiento = 99,988 % de acierto, 0,0003 % erróneas, 13 min en B200 (12,7 min en el apéndice). Con 10.000 rondas de búsqueda, 99,999 %. El 100 % exacto es de un portfolio de 15 modelos (12M parámetros en total, 3,2 h, acuerdo de 3). |
| «Ninguna ejecución devolvió jamás una solución errónea a lo largo de 3 seeds» | El propio texto del artículo: 4 respuestas erróneas en 1,27 M evaluaciones sobre 3 seeds; el resto de no resueltos son abstenciones por timeout. Soundness empírica, no total. |
| TRM «5M, 87,4 / 87,4, 36 h (4× L40S)» | El artículo evalúa el checkpoint publicado de TRM: 79,5 % de acierto (20,5 % erróneas), 4,7 h de B200 estimadas. El 87,4 % no aparece en el PDF; viene probablemente del artículo de TRM. |
| «Los tres LLM frontera (Claude Opus 4.6, GPT-5.4, DeepSeek V4-Pro) puntúan 0 % en los tres benchmarks» | Cierto solo para abril de 2026 (200 puzzles por benchmark). La v2 añade octubre de 2026 (primeros 50 puzzles, razonamiento «high», ≤100.000 tokens de salida): Claude Opus 5.5 54 % / GPT-6 Astra 68 % / GPT-6.1 Sol 44 % en Sudoku-Extreme; Maze-Hard 26 % / 26 % / 12 %; Snowflake difícil 100 % / 100 % / 96 %. Coste medio por puzzle en Sudoku-Extreme: 1,02 / 1,42 / 0,19 USD. |
| «un modelo de 800K… resuelve al 100 % lo que los modelos frontera resuelven al 0 %» | Ya no se sostiene con los modelos de octubre de 2026. Sigue en pie la comparación de coste (13 min de B200 frente a miles de tokens de razonamiento por puzzle) y la ventaja de LDT en acierto. |
| «hasta ~1,6 billones» de parámetros | No aparece en el PDF. Sin fuente. |
| Maze-Hard «99,9 % con 1,8M» | Tabla 3: 99,8 % (K = 512) y 99,0 % (K = 1), 9,1 h de B200 de entrenamiento. |
| Snowflake «100/100 con 4 minutos» | Tabla 2: 100,00 / 0,00 en distribución (1K y 2K); el tiempo de 4 min no se comprobó en esta pasada. |
| ARC-AGI «~36 %» | Correcto (limitaciones: port ingenuo ≈ 36 %, el conflict head se vuelve poco fiable). |
Consecuencia: reescribir la tabla y las dos frases rotundas de 9.10.5, fechar la comparación («abril de 2026») y añadir los datos de octubre. Es una sección ★ (Propuesta del autor): requiere tu aprobación.

## A1 aplicado (wip, 18/12/2026) — ABJ
Hallazgo: arXiv:2407.16205 tiene dos identidades. Versión AAAI 2025 «Figure it Out: Analyzing-based Jailbreak Attack on LLMs» (ABJ; GPT-4-turbo-0409 94,8 %, Claude-3-haiku 62,3 %, Llama-3-8B 36,7 %; sin GPT-4o ni modelos de razonamiento). Versión actual v7 (24/08/2026) «Reasoning as a Weapon: ReDPJ» (82,1 % GPT-4o-2024-11-20, 85,1 % Llama-3-8B, 88,2 % DeepSeek-V3; no menciona ABJ). El manual mezclaba nombre de una y cifra de otra, y añadía «contenido en reasoning tokens» sin fuente. No se leyó el cuerpo de la v7 (solo resumen).
Cambio en 0218: título, párrafo, fila de tabla, recuadro (hipótesis) y pregunta 1 del checkpoint. Pendiente (pasada final): misma atribución en 0266, 0279, 0291, 0310, 0389, 0398, 0431 y volatil/ciberseguridad-casos/0390.

## A2 aplicado (wip, 18/12/2026) — Deliberative Alignment
Hallazgo: el manual decía que la especificación se recibe en el contexto de inferencia y que no está en los pesos. Guan et al. (arXiv:2412.16339, 20/12/2024) descartan expresamente poner las políticas en contexto por latencia; la especificación se enseña en entrenamiento (SFT + RL) y el modelo la recuerda y razona sobre ella en su CoT. CAI usa la constitución solo para etiquetas. «Actualizar sin reentrenar: sí» era consecuencia de la lectura errónea (inferencia propia, no afirmada en el paper). «Visible y auditable» contradecía §9.1 (CoT de o1/o3 no visible); la lectura de la CoT es un control del proveedor (OpenAI/Apollo, arXiv:2509.15541: o3 13 %→0,4 % de acciones encubiertas, no eliminadas).
Cambios: 0218 (párrafos, 4 filas de tabla, recuadro) y 0216 (4 líneas del widget). Sin ★. Fuentes consultadas 18/12/2026: arxiv.org/abs/2412.16339, openai.com/index/deliberative-alignment, openai.com/index/detecting-and-reducing-scheming-in-ai-models.

## A3 y A4 aplicados (wip, 18/12/2026)
A3: 0225, tabla 9.8: «reduce coste un 60-80 %» sustituido por «puede reducir el coste… (mídelo sobre tu golden dataset)». Única aparición.
A4: arXiv:2501.12948 (PDF leído por WebFetch, 100.000 de 234.286 caracteres, copia 27/11/2026): R1-Zero = «relies exclusively on RL without SFT»; R1 = cold start SFT + RL razonamiento (GRPO) + rejection sampling SFT + RL final. GRPO: DeepSeekMath, arXiv:2402.03300 (5/2/2024), Shao et al. Cambios en 0218: fila GRPO, recuadro «contribución de DeepSeek-R1», tooltip del glosario. Se retira «primera demostración pública y reproducible» (primacía no verificada). Pendiente: «500-1.000 ejemplos» (0218 l.146) sin etiquetar.

## A6, A7 y A8 aplicados (wip, 18/12/2026)
A6 (0214): visibilidad del razonamiento por proveedor. Fuentes: platform.claude.com/docs/en/build-with-claude/extended-thinking (ejemplo con «summarized thinking blocks», consulta 18/12/2026; la página no trata Claude 3.7 ni si es resumen o completo en cada modelo, remite a la página Thinking); developers.openai.com/api/docs/guides/reasoning (copia 17/12/2026: «the API does not return their reasoning text»). Se retira Gemini 2.0 Flash Thinking de la lista (no verificado).
A7 (0213): temperature fechada. NO verificado con doc oficial de OpenAI qué modelos la admiten (la guía no lo trata en el texto leído); apoyado en Azure 15/12/2026 (GPT-6 sí) y en el rechazo documentado de o1/o3 (foros y doc de Azure). Pendiente de confirmar en doc OpenAI si se quiere más precisión.
A8 (nuevo): budget_tokens en desuso; Claude 4.7+ lo rechaza (400); adaptive thinking + effort lo sustituye (misma página Anthropic). Cambios: 0219, 0211 (fila Claude), 0210 y volatil 0215 (se retira «3.7»). Pendiente (B): actualizar nombres de modelos de 9.1 y 9.5 (o1/o3, Gemini 2.0).

## A5 aplicado (wip, 18/12/2026) — §9.10.5 LDT (★, aprobado por David)
Fuente: PDF v2 de arXiv:2605.08605 aportado por David (tablas 1-3, apéndice J, §5). Cambios en 0227: tabla (LLM abril y octubre de 2026, TRM 79,5 % con checkpoint publicado, LDT 99,988 % / 0,0003 % / 13 min), párrafo (99,999 % con 10.000 rondas; Snowflake «menos de una hora»; Maze 99,8 % K=512 y 99,0 % K=1; LLM de octubre), tres avisos ⚠️. Retirados sin fuente: «hasta ~1,6 billones», «4 minutos» (Snowflake), «1–7 de 1.000… subóptimos». Tesis del autor conservada; cambia la magnitud de la ventaja (100 % vs 0 % → 99,99 % vs 44-68 %). Pendiente de verificar en el PDF: «cuatro capas» y el motivo de los fallos en Maze-Hard.

## B1 aplicado (wip, 18/12/2026) — «Moderación a nivel de token»
Sección de 0218 (tabla de 3 mecanismos + recuadro «Por qué importa» + diagnóstico) retirada: sin fuente pública para soft penalties en logits, temperature rescaling dinámico ni repetition penalty restringida como mecanismos de modelos comerciales, y contradecía la tesis del propio capítulo (RLHF/CAI fijan valores en pesos). Sustituida por texto breve: lo observable (respuestas más uniformes) con la explicación publicada (Kirk et al., arXiv:2310.06452, v3 19/02/2024: RLHF reduce la diversidad frente a SFT; copia de la página 05/12/2026) y recomendación de medir, no suponer. Sin referencias en los índices a ese título.

## B2 y B3 aplicados (wip, 18/12/2026)
B2: RLVR atribuido a Tülu 3 (arXiv:2411.15124, 22/11/2024; resumen: «a novel method we call RLVR»; copia 07/10/2026) y a DeepSeek-R1, no a o1; se indica que los detalles de entrenamiento de o1/o3 no son públicos a ese nivel; fila de tabla «RLVR (Tülu 3)». B3: «momento aha» situado en R1-Zero; el paper (resumen de la lectura de 100.000 de 234.286 caracteres, copia 27/11/2026) lo llama emergente y lo vincula a mejoras en tareas verificables sin decir que sea la causa de la superioridad. No incluido: advertencia del apéndice B.3.2 (sobre heurísticas de ingeniería), solo vista en resumen; verificar con el PDF completo si se quiere citar. El paper de R1 no menciona o1 en la parte leída.

## B4 aplicado (wip, 18/12/2026)
Fuentes: BSPO, Dai et al., ICLR 2025, arXiv:2503.18130 (copias de arXiv e ICLR; teorema de mejora monótona en el resumen); Bayesian Reward Models for LLM Alignment, arXiv:2402.13210 (Laplace sobre LoRA; evaluado en best-of-N; autores NO obtenidos en la búsqueda, citado solo por ID); Wolf, Kirk, Musolesi, arXiv:2505.18126 (v2 29/09/2025: «sigue siendo incierto si resuelve o pospone», mejoras se estabilizan tras ~3 iteraciones); Gao et al. arXiv:2210.10760 (ya en 9.7b). Cambios en 0218: título 2024-2025, tres filas, referencia a Gao, y atribución «GPT-4o/Claude 3.5/Llama 3 producto directo de RLHF» suavizada (no verificada por modelo).

## B5 aplicado (wip, 18/12/2026)
0218: «SFT sin trazas» (retirado el mecanismo «pierde los pesos que activan su lógica analítica profunda» y la frase absoluta; ahora riesgo a medir), «500-1.000 ejemplos» y «4-6 ejemplos / >85 %» marcados como heurística del autor (como §8.4c). Sin estudio encontrado que cuantifique la degradación por SFT sin trazas.

## B6 aplicado (wip, 18/12/2026)
«3-10×» y latencias «1-3 s / 10-30 s» marcados como orientativos, sin medir: 0212 (caso Meridian, se remite a la definición orientativa de 9.2), 0221 (costes y límites), 0225 (agentic RAG). Las cifras del widget de 9.9 quedan para B8.

## B7 aplicado (wip, 18/12/2026)
0221 (9.8): «Beneficios documentados» → «Beneficios esperables (hipótesis a medir)»; razonamiento visible → «visible o resumido, según el proveedor» (§9.4); alucinaciones «posible… mídela»; RAFT con anotador: «tiende a… la hipótesis es…»; «o3» → ejemplo DeepSeek-R1; agentic RAG «más importante en adopción» → «con más atención en 2025 (sin cifra de adopción medida)». Sin fuentes nuevas: se retiran afirmaciones, no se añaden.

## B8 y B9 aplicados (wip, 18/12/2026) — 9.9 ★ aprobado por David
0226: eliminado @import de Google Fonts (petición externa) con pila de fuentes del sistema; etiquetas de la tarjeta «(ilustrativo, sin medir)», «(ilustrativa)», «(juicio del autor)» y línea al pie «Cifras ilustrativas… Mide las tuyas»; valores sin cambios; Nivel 2 «3-5× una llamada» → una llamada por paso (3-5 pasos ≈ 3-5 llamadas). 0219 (9.7): relación entrada/salida dependiente del proveedor (ejemplo gpt-4o-mini 0,15/0,60 USD por millón, 4×, tarifas dic. 2026 de agregadores del 09/12/2026) y frase sobre prompt caching (§8.8) que atenúa el término N². Pendiente de probar visualmente el widget en el navegador antes de la versión.

## B10 aplicado (wip, 18/12/2026)
volatil/modelos/0215 (9.5): modelos nombrados sustituidos por categorías (estándar rápido, estándar pequeño, de razonamiento) con línea de ejemplos fechados dic. 2026 (Claude Haiku/Sonnet/Opus 5.5 de la información de producto; GPT-6 Astra y GPT-6.1 Sol del apéndice J del LDT; DeepSeek-R1). 0211 (9.1): frase tras la tabla que la marca como referencia histórica 2024-2025. No consultadas fichas oficiales de OpenAI.

## B11 aplicado (wip, 18/12/2026) — 9.1 ARC-AGI-3 ★ (propuesta A aprobada por David)
Fuente: arcprize.org/leaderboard, consultada 18/12/2026 vía WebFetch (resumen del modelo, sin fecha de actualización visible; set semi-privado; modo «Standard» = el modelo conserva notas entre movimientos; la columna «Provider adapter» no se cita porque su semántica no quedó clara). Cifras: GPT-6.3 Astra 83,0 % (11/12/2026), Claude Fable 5.2 81,2 % (09/11/2026), GPT-6.2 Astra 70,3 %, Gemini 4 Carbon 65,1 %; Opus 5 30,2 % (24/07/2026); GPT-5.6 Sol 7,8 % (09/07/2026); Tufa Labs 72,6 % excluido por arnés propio. Coste de evaluación 6-30 K USD por sistema. Cambios en volatil/modelos/0211: frase tras la tabla de marzo, frase final en la hipótesis, matiz en el recuadro ⚠️. Hipótesis y título del autor intactos. Apunte: la tabla dice «Humanos 100 %»; OpenAI (29/07/2026) estima 48 % para el humano medio en su métrica RHAE: no tocado. Posible suavizado del título («¿un límite…?»), a decidir. El dato de OpenAI (13,3 %→38,3 % con arnés propio, 29/07/2026) queda superado por la clasificación y no se cita.

## PENDIENTE — B13 (anotado 18/12/2026, a petición de David)
Pasada de verificación cifra por cifra de 9.7b (best-of-N, Gao, Snell…) y 9.10 (neurosimbólica; salvo 9.10.5, ya contrastado con el PDF del LDT) contra sus papers. Se difiere; no bloquea la versión v245.
Otros pendientes del Cap. 9 que atraviesan capítulos: atribución de ABJ (0266, 0279, 0291, 0310, 0389, 0398, 0431, volatil/ciberseguridad-casos/0390); glosario GRPO «introducido por DeepSeek (2025)» (0431 l.317); posible suavizado del título de 9.1 ARC-AGI-3; C1-C3 (estructura de 9.6, regla CoT con §8.5).
