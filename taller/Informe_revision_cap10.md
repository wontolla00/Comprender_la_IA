# Informe de revisión del Cap. 10 (agentes) — 18/12/2026

Alcance: fragmentos 0228–0262 (≈26.000 palabras; §10.10 MCP/identidad ≈10.700 y §10.9 memoria ≈5.700 leídas a ritmo de lectura, no cifra por cifra). Sin ediciones en esta fase. Ya revisado en versiones anteriores (matices 2026-09 a 2026-12 con fuente y «Límites»): §10.2 (cinco workflows, multiagente), §10.4b (ocho salidas), §10.9.6, §10.9.8.
Secciones ★ (aprobación expresa): 10.2b (si procede), 10.3 «entropía acumulada» (Concepto del autor), 10.3 BFT (Concepto del autor), 10.5 patrón sándwich (Concepto del autor), 10.6 objeto de decisión (Concepto del autor), 10.9.7 (Propuesta del autor).

## A. Errores o contradicciones
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| A1 | 10.3b «Recursive Language Models» | Nota terminológica: «no es una denominación… ni un estándar del sector: es un término arquitectural… cualquier LLM puede usarse». Pero «Recursive Language Models» es un método con nombre y paper: Zhang, Kraska y Khattab (MIT CSAIL), arXiv:2512.24601 (v1 31/12/2025, v2 28/01/2026; póster NeurIPS 2026): andamiaje de inferencia que carga el prompt como variable en un entorno REPL y llama recursivamente al modelo sobre fragmentos, pensado para contextos más largos que la ventana. Es también el `dspy.RLM` citado en §8.5. La descripción del manual (descomposición jerárquica de tareas en subtareas) es otro patrón (orquestador-trabajadores, §10.2). | Corregir la nota terminológica, citar el paper, distinguir los dos usos y mantener el análisis de riesgos (terminación, contexto, coste, síntesis, correlación), que vale para la descomposición recursiva en general. Enlazar con §8.5. |
| A2 | 10.6 tabla de frameworks | AutoGen «activo… API menos estable»; no hay Microsoft Agent Framework. Fuentes Microsoft (3/4/2026): Agent Framework v1.0 GA para .NET y Python, sucesor directo de Semantic Kernel y AutoGen (RC 19/02/2026; versión preliminar oct. 2025; Go en vista previa pública). Absorbe apéndice #3/#17/#24. | Añadir columna/fila MAF y marcar AutoGen como predecesor; fechar la tabla («dic. 2026»); señalar que las celdas son valoración del autor. |

## B. Afirmaciones sin fuente o demasiado fuertes
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| B1 | 10.3 | «error del 3 % en el agente 1… puede producir un error del 15-20 % en el output final»: cifra sin fuente ni cálculo (3 % compuesto 3 veces da ≈9 %). | Quitar la cifra o marcarla «ejemplo ilustrativo» con el cálculo. (★ Concepto del autor: aprobación expresa.) |
| B2 | 10.3 «Datos empíricos… METR y OSWorld» | (a) METR mide horizontes temporales al 50 % y al 80 % de éxito; «tasas de éxito fiables en el rango 50 %–80 %» deforma la métrica. (b) OSWorld 12 %→66,3 % (AI Index 2026) no verificado en esta pasada. (c) «rango realista por nodo a 2026: 70-85 %» es inferencia del autor, sin etiquetar. | Reformular (a), verificar (b), etiquetar (c). |
| B3 | 10.4 | «Una distinción que el 80 % de los proyectos no hace»; «con 3-5 herramientas el LLM elige bien, con 10+ se degrada». Sin fuente. | Quitar el 80 %; umbrales de herramientas «orientativos, sin medir». |
| B4 | 10.4b | «tope de turnos, presupuesto e interrupción humana cubren el 90 % de los casos reales» sin fuente. Pendiente de verificar: Bai et al. (arXiv:2604.22750, hasta 30× de varianza de tokens), BAGEN (arXiv:2606.00198, ~90 %), artículo de Prakash (10/11/2026). | Marcar el 90 % como heurística del autor; verificar los tres en una pasada. |
| B5 | 10.6 | «desde el primer día es diez veces más fácil»: sin fuente. Tabla de frameworks: valoraciones («Alta», «Media», «Difícil») sin fuente ni fecha. | Cifra → «mucho más fácil»; fechar y atribuir las valoraciones. |
| B6 | 10.8 | «Tres patrones de fallo documentados en proyectos de consultora»: ¿documentados dónde? | «Observados» o «ilustrativos» (como el laboratorio de errores, que ya declara su procedencia compuesta). |
| B7 | 10.3b costes | «tokens 10× más caros» sin etiqueta; la tabla sí es «orientativa». «100-500 veces más… 200 € frente a 100.000 €» es cálculo del manual a partir de esa tabla. | Etiquetar el 10×; indicar que 100-500× sale de la tabla orientativa. |
| B8 | 10.9.8 | Cita en francés de Hegel con traducción de Bernard Bourgeois (Vrin, 1990): la traducción tiene derechos; fecha «14 de septiembre de 1810» no verificada. | Acortar o citar traducción propia; verificar fecha. |
| B9 | 10.10 | Sin verificar en esta pasada (el texto declara triple verificación de las cifras del incidente de agosto-septiembre de 2026): código de identificación de Estonia (17/06/2026); requisitos 9.5.6 y 10.6.1 de OWASP AISVS; revisión MCP 2026-07-28 «verificada 14/10/2026» (caduca rápido); cifras de 10.10.4 (1.200 agentes, 70.000 mensajes, ~700); respuesta institucional (Amodei, 12/09/2026). | Pasada de verificación aparte (como B13 del Cap. 9). |
| B10 | 0260 (intro Módulo 3) | «el 70 % de este módulo es lectura opcional» (Nivel 1) sin fuente. | Etiquetar como estimación del autor o quitar la cifra. |

## C. Estructura (diferidos del Cap. 8 y otros)
- C2: colocación de §8.4d «Confidencialidad de los artefactos de producción» (★ Concepto del autor, ≈640 palabras) en Cap. 8. Tema más afín a seguridad (Cap. 12/21). Decisión tuya.
- C3: mover §8.8b «Orquestación de agentes en grafo» (★ Propuesta del autor, ≈860 palabras) al Cap. 10, tras §10.4c como §10.4d. Referencias a actualizar: índice general 0004 (l.235), índice del autor 0430, `53-indice-tematico.js` (l.127), `orden.txt` (l.220) y las remisiones internas (§8.0b, §10.3). Cuidado con el ancla `s88b`: renombrar a `s104d` y dejar la remisión con el nuevo número.
- C4: #112 (Energy per Successful Goal, arXiv:2605.22883): una frase en «El coste cuasi-cuadrático de los agentes» (§9.7, Cap. 9; no hecho en la revisión de Cap. 9). Fuente por abrir: arxiv.org/abs/2605.22883.
- C5: mover ≈650 palabras de recuadros de contexto de 5.2 (pendiente del apéndice).

## No verificado en esta pasada
Todo lo de B9; Kim et al. (arXiv:2512.08296: 1,0/4,4/7,8/17,2; 80,8 %; 45 %), Tran y Kiela, Jwalapuram et al. (57,0→96,5 %) de §10.2, aunque el propio texto los declara leídos en diciembre de 2026; AEPD (feb. 2026, 76 págs.); Uber (nov. 2026); cifras 21/24 de «Procedural Graphs» (arXiv:2609.09153) y arXiv:2609.35738; cálculo de KV-Cache del caso 2-4 (comprobado aritméticamente: 128 KB/token, 0,5 GB a 4K, 16 GB a 128K).

## APLICADO (18/12/2026, wip, sin versión)
- **A1** (`0241`): nota terminológica, tooltip y párrafo de §10.3b reescritos con el paper de Zhang, Kraska y Khattab (arXiv:2512.24601; PDF v3 de 11/05/2026 aportado por David, leído en texto, págs. 1–3 y 7). Añadida frase de coste (mediana menor, media mayor por colas; Qwen3-Coder miles de sub-llamadas frente a ~10 de GPT-5; Obs. 4 y apdx. E.3). No se cita ninguna cifra de resultados. v1 decía «dos órdenes de magnitud» y v3 «más de un orden»: no se usa.
