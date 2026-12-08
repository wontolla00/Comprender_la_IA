# F5 · Manifiesto de partición núcleo / volátil (propuesta, sin mover nada)

Generado por `manual/tools/manifiesto.py`. Unidades: 298 · núcleo: 254 (210.912 palabras) · volátil: 36 (29.414 palabras) · se parte por dentro: 8 (6.997 palabras)

## Unidades con aviso (para decidir)

| N.º | Unidad | Etiqueta propuesta | Aviso |
|---|---|---|---|
| 5.5c | 5.5c Capas de atención híbridas: por qué los contextos  (cap5) | núcleo | densidad de señales volátiles alta (19.9/1000): el autor la deja en núcleo; anotar para data-vida |
| 5.5d | 5.5d RoPE y YaRN: cómo se extiende el contexto sin reen (cap5) | núcleo | densidad de señales volátiles alta (17.1/1000): el autor la deja en núcleo; anotar para data-vida |
| — | Modelos de razonamiento nativo (cap9) | núcleo | densidad de señales volátiles alta (49.7/1000): el autor la deja en núcleo; anotar para data-vida |
| 13.1 | 13.1 Las cuatro dimensiones de calidad en IA (cap13) | núcleo | densidad de señales volátiles alta (15.2/1000): el autor la deja en núcleo; anotar para data-vida |
| — | Sistemas multimodales: visión, audio e imagen en produc (cap22) | núcleo | densidad de señales volátiles alta (20.3/1000): el autor la deja en núcleo; anotar para data-vida |
| 22.1 | 22.1 El giro multimodal: de texto a percepción (cap22) | núcleo | densidad de señales volátiles alta (24.6/1000): el autor la deja en núcleo; anotar para data-vida |
| 22.5 | 22.5 Multimodalidad en producción: arquitecturas y patr (cap22) | núcleo | densidad de señales volátiles alta (18.7/1000): el autor la deja en núcleo; anotar para data-vida |
| 22.8 | 22.8 Arquitectura de referencia: pipeline de análisis d (cap22) | núcleo | densidad de señales volátiles alta (16.7/1000): el autor la deja en núcleo; anotar para data-vida |
| — | Guía de costes y latencia de inferencia (apendice-costes) | núcleo | densidad de señales volátiles alta (16.2/1000): el autor la deja en núcleo; anotar para data-vida |
| A.1 | A.1 La fórmula básica del coste mensual (apendice-costes) | núcleo | densidad de señales volátiles alta (48.3/1000): el autor la deja en núcleo; anotar para data-vida |
| C.4 | C.4 Razonamiento y verificación (apendice-referencias) | núcleo | densidad de señales volátiles alta (16.2/1000): el autor la deja en núcleo; anotar para data-vida |

## Resultado de la lectura completa (tramos concretos)

- **21.4** (808 pal.): núcleo entera. **21.6** (449): núcleo entera (las demostraciones de Invariant Labs, 2025, son citas dentro de una taxonomía estable).
- **21.5** (1.352): se parte. Núcleo: tríada letal y tabla de canales. Volátil: «Caso 4 — EchoLeak» (CVE-2025-32711, jun. 2025), «Matiz (2026-10) La inyección que se copia» y «Matiz (2026-11) la guía de la AEPD». Decidido (autor, opción A): la «Lección de diseño» del Caso 4 se queda en núcleo como recuadro «Por qué el clasificador no basta»; la línea de fuente va al volátil y el núcleo enlaza.
- **22.3** (700): se parte. Volátil: 22.3.1 Whisper entera (modelos, tabla WER, Matiz, Faster-Whisper), arquitecturas y precios TTS, tabla de elección. Núcleo: «🔴 Lección del mundo real» (latencia percibida y streaming). No hay en el texto un apartado de pipeline STT/TTS genérico que mover al núcleo, solo esa lección.
- **22.10** (969): volátil con data-nivel=profundidad (decisión del autor); sin lectura adicional.
- **8.8** (1.470): se parte, mayoría núcleo. Volátil: solo «Caching como capa externa: proxies transparentes» y su nota. El caching de prefijo ya está en 15.4b/c (tabla Anthropic ~90 % / OpenAI ~50 %): se deja con enlace. La caché semántica (con el caso de HyperRAG y el matiz 2026-12) es diseño: núcleo. El bloque «Laboratorio de errores — Prompt engineering» (casos P-1 a P-4) cae dentro de esta unidad por posición.
- **5.7f** (647): núcleo (era del volátil en la lista del encargo; se retira). **16.x** (2.182): núcleo, pero la unidad arrastra el «Laboratorio de errores — Módulo 3» (casos 3-1 y 3-2, con código Ollama) tras el pie de navegación del Cap. 16: al partir hay que separarlo del volátil. **A.1** (476): núcleo; los precios de la calculadora y del ejemplo llevan `data-vida`.

## Pendiente antes de mover (lectura del cuerpo, sellos y data-vida)

| N.º | Unidad | Etiqueta | Pendiente |
|---|---|---|---|
| 3.4 | 3.4 Métricas de evaluación: el nuevo vocabulario | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 3.5 | 3.5 El pipeline de evaluación continua | núcleo | marcar data-vida en frases volátiles |
| 4.5 | 4.5 El AI Act y lo que implica para ti | se parte por dentro | una sola fuente de verdad del AI Act en volatil/ai-act |
| 4.5 | 4.5 El AI Act y lo que implica para ti | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 5.5 | 5.5 La ventana de contexto: su límite real | núcleo | marcar data-vida en frases volátiles |
| 6.10 | 6.10 Viabilidad real de GraphRAG con modelos local | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 8.8 | 8.8 Reducción de coste y latencia | se parte por dentro | el caching de prefijo ya está en 15.4b/c: dejar el enlace, no mover |
| 8.8 | 8.8 Reducción de coste y latencia | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 9.1 | 9.1 Qué son los modelos de razonamiento nativo | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 13.1 | 13.1 Las cuatro dimensiones de calidad en IA | núcleo | cambiar el título repetido y acortar (edición: aprobación aparte) |
| 13.3 | 13.3 El pipeline de evaluación automatizada | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 13.11 | 13.11 RAGAS en profundidad: geometría de la evalua | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 13.14 | 13.14 Crítica multi-modelo: el protocolo de inters | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 15.3 | 15.3 Versionado de modelos: el riesgo silencioso | núcleo | marcar data-vida en frases volátiles |
| 15.4b | 15.4b Optimización de costes: prompt caching | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 15.4c | 15.4c Prefix caching: la reutilización que ocurre  | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 15.6 | 15.6 Herramientas del ecosistema MLOps para IA | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| — | AI Act en la práctica | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.2 | 16.2 ¿Qué eres tú según el AI Act? | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.3 | 16.3 Sistemas de alto riesgo: las obligaciones con | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.4 | 16.4 Modelos de propósito general (GPAI): lo que a | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.5 | 16.5 El plan de acción en tres horizontes | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.6b | 16.6b El Data Act y la portabilidad de datos: lo q | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 16.7 | 16.7 Métricas de riesgo: de la obligación regulato | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| — | 16.x Detección técnica de proxies discriminatorios | núcleo | leer el cuerpo antes de mover; si es sobre todo legal, volátil |
| — | 🏁 Checkpoint del Módulo 3 | núcleo | Escenario 3 y entregable «Clasificación AI Act» dependen del AI Act (volátil): enlazar y revisar con la normativa |
| 21.2 | 21.2 Casos reales documentados | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 21.5 | 21.5 Exfiltración: la "tríada letal" y los canales | se parte por dentro | decisión A (autor, 07/12/2026): la «Lección de diseño» del Caso 4 se queda en núcleo como recuadro «Por qué el clasificador no basta»; su línea de fuente (CVE-2025-32711, MSRC, Aim Labs) viaja al volátil con el caso y el núcleo deja un enlace |
| 21.5 | 21.5 Exfiltración: la "tríada letal" y los canales | se parte por dentro | marcar data-vida en 3 bloques (Caso 4 sin la lección, Matiz 2026-10, Matiz 2026-11); enlace desde la fila «La salida del agente…» que cita «el matiz tras el Caso 4» |
| 21.5 | 21.5 Exfiltración: la "tríada letal" y los canales | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 21.8 | 21.8 Mapa OWASP Top 10 para aplicaciones LLM (2026 | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 21.11 | 21.11 AI Act, RGPD y CNIL: qué obligación es de qu | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 21.12 | 21.12 Referencias | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 22.2 | 22.2 Modelos de visión-lenguaje (VLM): CLIP, GPT-4 | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 22.3 | 22.3 Audio: Whisper (STT) y TTS en producción | se parte por dentro | marcar data-vida; el texto no tiene un apartado de pipeline STT/TTS genérico: lo estable es solo la lección |
| 22.3 | 22.3 Audio: Whisper (STT) y TTS en producción | se parte por dentro | sello «caduca rápido · revisión pendiente» solo en el fragmento volátil |
| 22.4 | 22.4 Generación de imagen: Stable Diffusion y la f | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 22.7 | 22.7 LLaVA y los modelos multimodales open source  | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| 22.10 | 22.10 Physical AI: cuando el modelo multimodal act | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| A.1 | A.1 La fórmula básica del coste mensual | núcleo | leída: la calculadora y el ejemplo llevan precios y modelos con fecha (consultado 23/10/2026): marcar data-vida en esos tramos; no separar el widget de su CSS/JS |
| R.4 | R.4 — Módulo regulatorio: AI Act y gobernanza | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| D.1 | D.1 Facturación de razonamiento: el coste que no a | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |
| D.2 | D.2 Identidad de agente: de convención a infraestr | volátil | sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello) |

## Destino sugerido en volatil/ (un archivo por tema; la fecha va dentro, no en el nombre)

- `volatil/modelos.html`: 2.4b, 5.7b, 5.7c, 5.7d, 5.7e, 5.7g, 9.5, 9.7b
- `volatil/ai-act.html`: 4.5, AI Act en la práctica, 16.1, 16.2, 16.3, 16.4, 16.5, 16.6, 16.6b, 16.7, 21.11, R.4
- `volatil/herramientas.html`: 8.8, 13.11, 13.14, 15.6, D.2
- `volatil/precios-costes.html`: 15.4b, 15.4c, A.2, A.3, D.1
- `volatil/ciberseguridad-casos.html`: 21.2, 21.5, 21.8, 21.12
- `volatil/modelos-multimodales.html`: 22.2, 22.3, 22.4, 22.6, 22.7, 22.10

## Volátil propuesto

| N.º | Unidad | Cap. | Sello | Palabras | Razón |
|---|---|---|---|---|---|
| 2.4b | 2.4b Elegir un modelo de embedding: la decisión que más | cap2 | 2026-08 · caduca rápido | 237 | lista del encargo |
| 5.7b | 5.7b MoE — Mixture of Experts: cuando el tamaño nominal | cap5 | 2026-08 · caduca rápido | 816 | lista del encargo; data-nivel=profundidad |
| 5.7c | 5.7c Cuantización y destilación: cómo caben los modelos | cap5 | 2026-08 · caduca rápido | 1564 | lista del encargo; data-nivel=profundidad |
| 5.7d | 5.7d Optimización de inferencia: FlashAttention e infer | cap5 | 2026-08 · caduca rápido | 4028 | lista del encargo; data-nivel=profundidad |
| 5.7e | 5.7e Arquitecturas de hardware: por qué el chip importa | cap5 | 2026-08 · caduca rápido | 512 | lista del encargo; data-nivel=profundidad |
| 5.7g | 5.7g Cómo se sirve un modelo MoE: routing, expert paral | cap5 | 2026-09 · caduca rápido | 2075 | lista del encargo; data-nivel=profundidad |
| 9.5 | 9.5 Guía de selección: ¿qué modelo para qué tarea? | cap9 | 2026-08 · caduca rápido | 257 | lista del encargo |
| 9.7b | 9.7b Cómputo en inferencia: generar y elegir | cap9 | 2026-10 · caduca rápido | 1060 | sello «caduca rápido» (no estaba en la lista del encargo); data-nivel=profundidad |
| 13.11 | 13.11 RAGAS en profundidad: geometría de la evaluación  | cap13 |  | 1102 | lista del encargo; data-nivel=profundidad |
| 13.14 | 13.14 Crítica multi-modelo: el protocolo de intersecció | cap13 |  | 2940 | lista del encargo; data-nivel=profundidad |
| 15.4b | 15.4b Optimización de costes: prompt caching | cap15 |  | 825 | lista del encargo; data-nivel=profundidad |
| 15.4c | 15.4c Prefix caching: la reutilización que ocurre antes | cap15 |  | 1992 | lista del encargo; data-nivel=profundidad |
| 15.6 | 15.6 Herramientas del ecosistema MLOps para IA | cap15 |  | 339 | lista del encargo |
| — | AI Act en la práctica | cap16 |  | 667 | cabecera del Cap. 16 (AI Act en la práctica) |
| 16.1 | 16.1 La arquitectura del AI Act en cinco minutos | cap16 | 2026-08 · caduca rápido | 126 | Cap. 16 (regulación) |
| 16.2 | 16.2 ¿Qué eres tú según el AI Act? | cap16 |  | 470 | Cap. 16 (regulación) |
| 16.3 | 16.3 Sistemas de alto riesgo: las obligaciones concreta | cap16 |  | 508 | Cap. 16 (regulación) |
| 16.4 | 16.4 Modelos de propósito general (GPAI): lo que aplica | cap16 |  | 212 | Cap. 16 (regulación) |
| 16.5 | 16.5 El plan de acción en tres horizontes | cap16 |  | 340 | Cap. 16 (regulación) |
| 16.6 | 16.6 El ecosistema regulatorio global: más allá del AI  | cap16 | 2026-08 · caduca rápido | 517 | Cap. 16 (regulación) |
| 16.6b | 16.6b El Data Act y la portabilidad de datos: lo que el | cap16 |  | 496 | Cap. 16 (regulación); data-nivel=profundidad |
| 16.7 | 16.7 Métricas de riesgo: de la obligación regulatoria a | cap16 |  | 597 | Cap. 16 (regulación) |
| 21.2 | 21.2 Casos reales documentados | cap21 |  | 556 | lista del encargo |
| 21.8 | 21.8 Mapa OWASP Top 10 para aplicaciones LLM (2026) → d | cap21 |  | 1016 | lista del encargo |
| 21.11 | 21.11 AI Act, RGPD y CNIL: qué obligación es de quién | cap21 |  | 720 | reparto Cap. 21: fusionar con el AI Act del Cap. 16 (fuente única) |
| 21.12 | 21.12 Referencias | cap21 |  | 609 | lista del encargo; data-nivel=profundidad |
| 22.2 | 22.2 Modelos de visión-lenguaje (VLM): CLIP, GPT-4V y G | cap22 |  | 600 | lista del encargo |
| 22.4 | 22.4 Generación de imagen: Stable Diffusion y la famili | cap22 |  | 750 | lista del encargo |
| 22.6 | 22.6 Modelos de vídeo y el horizonte 2025–2026 | cap22 | 2026-08 · caduca rápido | 306 | lista del encargo |
| 22.7 | 22.7 LLaVA y los modelos multimodales open source local | cap22 |  | 302 | lista del encargo |
| 22.10 | 22.10 Physical AI: cuando el modelo multimodal actúa en | cap22 |  | 969 | autor: Physical AI, tema de frontera; va al volátil y conserva data-nivel=profundidad; data-nivel=profundidad |
| A.2 | A.2 Tabla de precios de lista (2026) | apendice-costes | consultado 2026-10-23 · caduca rápido | 489 | lista del encargo |
| A.3 | A.3 Latencia: la otra dimensión de la viabilidad | apendice-costes | 2026-08 · caduca rápido | 589 | lista del encargo |
| R.4 | R.4 — Módulo regulatorio: AI Act y gobernanza | apendice-r |  | 260 | lista del encargo |
| D.1 | D.1 Facturación de razonamiento: el coste que no aparec | apendice-notas-campo |  | 289 | lista del encargo |
| D.2 | D.2 Identidad de agente: de convención a infraestructur | apendice-notas-campo |  | 279 | lista del encargo |

## Se parten por dentro

| N.º | Unidad | Cap. | Sello | Palabras |
|---|---|---|---|---|
| 3.4 | 3.4 Métricas de evaluación: el nuevo vocabulario | cap3 |  | 1128 |
| 4.5 | 4.5 El AI Act y lo que implica para ti | cap4 | 2026-08 · caduca rápido | 789 |
| 6.10 | 6.10 Viabilidad real de GraphRAG con modelos locales | cap6 |  | 801 |
| 8.8 | 8.8 Reducción de coste y latencia | cap8 |  | 1470 |
| 9.1 | 9.1 Qué son los modelos de razonamiento nativo | cap9 | 2026-08 | 518 |
| 13.3 | 13.3 El pipeline de evaluación automatizada | cap13 |  | 239 |
| 21.5 | 21.5 Exfiltración: la "tríada letal" y los canales de s | cap21 |  | 1352 |
| 22.3 | 22.3 Audio: Whisper (STT) y TTS en producción | cap22 |  | 700 |

## Pares duplicados del encargo (a decidir por el autor)

- **3.2↔13.1**: 3.2 «3.2 Las cuatro dimensiones de calidad en IA» (255 pal.); 13.1 «13.1 Las cuatro dimensiones de calidad en IA» (198 pal.)
- **3.3↔13.2**: 3.3 «3.3 El golden dataset: tu tabla de referencia» (154 pal.); 13.2 «13.2 El golden dataset como base de todo» (1486 pal.)
- **10.5↔12.2/12.3**: 10.5 «10.5 El patrón sándwich: la arquitectura de produc» (1220 pal.); 12.2 «12.2 El modelo sándwich: la solución» (1180 pal.); 12.3 «12.3 Implementación del patrón sándwich» (844 pal.)
- **2.4↔2.4b**: 2.4 «2.4 Cómo se generan los embeddings» (294 pal.); 2.4b «2.4b Elegir un modelo de embedding: la decisión qu» (237 pal.)
- **20.1–20.3**: 20.1 «20.1 El conservadurismo estadístico del conocimien» (1801 pal.); 20.2 «20.2 El aplanamiento de la estructura argumentativ» (157 pal.); 20.3 «20.3 La delegación cognitiva y sus efectos documen» (2624 pal.)
- **AI Act (4.5, Cap.16, 21.11, R.4)**: 4.5 «4.5 El AI Act y lo que implica para ti» (789 pal.); 16.1 «16.1 La arquitectura del AI Act en cinco minutos» (126 pal.); 21.11 «21.11 AI Act, RGPD y CNIL: qué obligación es de qu» (720 pal.); R.4 «R.4 — Módulo regulatorio: AI Act y gobernanza» (260 pal.)

## Menciones del AI Act (unidades con ≥3)

- — Índice General (None): 8
- 4.5 4.5 El AI Act y lo que implica para ti (cap4): 5
- 4.7b 4.7b Procedencia declarada: el caso donde la semántica sí se (cap4): 4
- — 7.x Ejercicio práctico: diagnóstico RAG con RAGAS (cap7): 4
- 9.6 9.6 Cómo se entrenan: del RLHF al razonamiento por refuerzo  (cap9): 3
- 11.2 11.2 Los cuatro niveles de criticidad (cap11): 6
- 11.3 11.3 Requisitos mínimos por nivel (cap11): 3
- 12.6 12.6 Observabilidad en sistemas agentic: más allá de la tele (cap12): 5
- 13.12 13.12 El problema del ground truth: epistemología de la refe (cap13): 3
- 14.2b 14.2b Derechos de decisión: la capa que la supervisión no re (cap14): 3
- — AI Act en la práctica (cap16): 9
- 16.1 16.1 La arquitectura del AI Act en cinco minutos (cap16): 3
- 16.2 16.2 ¿Qué eres tú según el AI Act? (cap16): 3
- 16.6 16.6 El ecosistema regulatorio global: más allá del AI Act (cap16): 9
- 16.7 16.7 Métricas de riesgo: de la obligación regulatoria al das (cap16): 5
- — 16.x Detección técnica de proxies discriminatorios en produc (cap16): 5
- 17.2 17.2 Los cuatro roles emergentes (cap17): 3
- 17.5 17.5 Roles emergentes de riesgo de IA: el horizonte profesio (cap17): 4
- — Ciberseguridad de LLM: atacar, medir y defender (cap21): 3
- 21.11 21.11 AI Act, RGPD y CNIL: qué obligación es de quién (cap21): 10
- — Glosario extendido (glosario): 6
- R.4 R.4 — Módulo regulatorio: AI Act y gobernanza (apendice-r): 4

## Títulos repetidos detectados automáticamente

- ['3.2 3.2 Las cuatro dimensiones de calidad en IA', '13.1 13.1 Las cuatro dimensiones de calidad en IA']

## Bloques de texto ≥ 400 palabras (no se editan sin aprobación)

- `0059_html_1-x-ejercicio-practico-pipeline-rag-mini.html` <pre> id=None clase=None: 449 palabras
- `0123_html_s57.html` <pre> id=None clase=None: 583 palabras
- `0193_html_7-x-ejercicio-practico-diagnostico-rag-c.html` <pre> id=None clase=None: 421 palabras
- `0209_html_s89.html` <pre> id=None clase=None: 454 palabras
- `0310_html_s1313.html` <div> id=None clase=None: 515 palabras
- `0310_html_s1313.html` <div> id=None clase=None: 530 palabras
- `0427_html_modulo-2-fundamentos-propios-de-la-ia.html` <div> id=None clase=callout: 416 palabras
- `0428_html_modulo-3-produccion-y-gobernanza.html` <div> id=None clase=callout: 443 palabras
- `0429_html_modulos-4-y-5-datos-avanzados-riesgos-si.html` <div> id=None clase=callout: 427 palabras
