# Comprender la Inteligencia Artificial — Edición 2026

**Arquitectura, Límites y Gobernanza de los Sistemas Generativos**
Manual de formación técnica y conceptual · versión actual: **v261** (diciembre 2026)

---

## ¿Qué es este manual?

Un manual autocontenido en un único archivo HTML (~2,9 MB) que cubre el ciclo completo de los sistemas de IA generativa en producción: desde el funcionamiento interno de un LLM hasta la gobernanza organizacional, pasando por RAG, agentes, evaluación, MLOps, regulación europea y ciberseguridad.

No es una colección de tutoriales. Es un manual de **criterio**: cada capítulo está construido para que el lector sepa no solo cómo funciona una técnica, sino cuándo falla, qué no mide, y qué decisión de diseño implica.

**Rasgo distintivo:** una treintena de secciones marcadas **★ Propuesta del autor** contienen conceptos y protocolos originales que no encontrarás en la documentación estándar — entre ellos el Patrón Sándwich como evidencia auditable, el DecisionRecord, la erosión de contexto, el *silence rate*, la crítica multi-modelo con intersección verificada, la matriz de derechos de decisión con la regla del rechazo cero, y (desde v57) la taxonomía de fallos de la investigación asistida por IA: cita fabricada, cita invertida y conteo sin método.

---

## ¿Para quién es?

| Perfil | Qué obtiene |
|---|---|
| **Ingenieros y arquitectos de sistemas IA** | Fundamentos técnicos completos (Cap. 5–10), arquitectura de producción segura (Cap. 12), diagnóstico RAG (Cap. 7) |
| **Directores de gobernanza y compliance** | Criticidad, supervisión humana, AI Act aplicado, infraestructura de gobernanza (Cap. 11, 14, 16) |
| **Dirigentes y sponsors ejecutivos** | Ruta específica sin prerrequisito técnico: quién decide realmente y cómo demostrarlo (Cap. 11.1 → 14.1–14.2b → 16.2 → 14.5) |
| **Profesionales de QA y validación** | Golden datasets, RAGAS y sus límites, taxonomía de errores, crítica multi-modelo (Caps. 13A–13B), red teaming (Cap. 21) |
| **Perfiles en transición (BI/datos → IA)** | Los capítulos 1–4 son puentes explícitos desde el mundo ETL/BI; el Cap. 18 ofrece un plan de transición de 6 meses |

---

## Estructura

### Módulos de contenido (23 capítulos, 0–22)

**Módulo 0 — Mapa de viaje**
Perfiles de lectura, rutas MVP, leyenda de marcas, hilo conductor del caso Meridian Energy Group.

**Módulo 1 — Fundamentos y puente desde datos**
- Cap. 0 · Cómo funciona un LLM (fundamentos)
- Cap. 1 · Tu pipeline ETL, pero semántico (incl. LoRA/RAFT)
- Cap. 2 · De esquemas a espacios vectoriales
- Cap. 3 · De la calidad del dato a la evaluación probabilística
- Cap. 4 · De la trazabilidad de datos a la trazabilidad en IA

**Módulo 2 — Arquitectura técnica en profundidad**
- Cap. 5 · Cómo funciona un LLM por dentro (fine-tuning, MoE, GQA, RoPE/YaRN, cuantización, erosión de contexto ★)
- Cap. 6A · Búsqueda vectorial avanzada
- Cap. 6B · Grafos e indexación estructural (GraphRAG, LightRAG, PageIndex)
- Cap. 6C · Memoria y documentos (memoria compilada ★, DocLang ★)
- Cap. 7 · Diagnóstico y optimización RAG
- Cap. 8 · Prompt engineering (DSPy, evaluación, CI/CD, orquestación en grafo)
- Cap. 9 · Modelos de razonamiento nativo (incl. IA neurosimbólica ★)
- Cap. 10 · Agentes IA: poder, complejidad y límites reales (entropía acumulada ★, MCP/A2A, memoria persistente)

**Módulo 3 — Producción, calidad y gobernanza**
- Cap. 11 · Sistemas críticos: clasificar antes de diseñar
- Cap. 12 · Arquitectura híbrida en producción ★ (Patrón Sándwich, DecisionRecord, observabilidad agentic ★)
- Cap. 13A · Validación y QA en producción
- Cap. 13B · Métricas, ground truth y fiabilidad (RAGAS en profundidad ★, ground truth ★, crítica multi-modelo ★)
- Cap. 14 · Supervisión humana y gobernanza operativa (supervisión decorativa, sesgo de automatización, derechos de decisión ★)
- Cap. 15 · MLOps para sistemas RAG
- Cap. 16 · AI Act en la práctica (incl. Data Act)

**Módulo 4 — Rol y carrera**
- Cap. 17 · Los roles que emergen en los equipos de IA
- Cap. 18 · La transición: plan de 6 meses
- Cap. 19 · Cómo demostrar competencia real

**Módulo 5 — Referencia y profundidad**
- Cap. 20 · Las consecuencias epistemológicas de la IA (incl. §20.6, protocolo de lectura crítica y los tres patrones de cifra no fiable ★)

**Módulo 6 — Ciberseguridad de LLM y extensión multimodal**
- Cap. 21 · Atacar, medir y defender (ASR/FRR, ataques multimodales, protocolo de 5 pasos, CNIL)
- Cap. 22 · Sistemas multimodales: visión, audio e imagen en producción (incl. Physical AI)

### Material complementario

- **Apéndice R** · Referencia rápida para equipos senior (árboles de decisión, anti-patrones)
- **Apéndice A** · Guía de costes y latencia de inferencia
- **Apéndice B** · Autoevaluación por módulo
- **Apéndice C** · Referencias técnicas comentadas
- **Apéndice D** · Notas de campo — facturación de razonamiento, identidad de agente, fallback silencioso
- **Glosario extendido** · 111 términos en orden alfabético, con buscador
- **Índice de conceptos del autor** · todas las secciones ★ en un solo lugar, con su equivalencia estándar
- **Tabla de equivalencias** · conceptos del autor ↔ terminología del sector
- **Laboratorios** · 5 módulos de casos prácticos con fallos reales (chunking, prompt injection, sándwich roto, benchmarks engañosos…)
- **Entregables** · 3 ejercicios evaluables de arquitectura, diagnóstico y gobernanza
- **Widgets interactivos** · 7 simuladores embebidos: auto-atención, tokenización, paradigmas de atención, enciclopedia de mecanismos, árbol de diagnóstico RAG, calculadora de TCO

---

## Cómo usarlo

1. **No lo leas linealmente.** El Módulo 0 (inicio del documento) contiene los perfiles de lectura y las rutas MVP. Elige tu ruta y usa el índice filtrable como punto de retorno.

2. **Cada capítulo abre con "por qué te importa" y cierra con un resultado verificable.** Si no puedes formular el resultado, relee la sección clave antes de avanzar.

3. **Sistema de señalización** (revisado en v58–v61):
   - ✅ Obligatorio · 📘 Recomendado · 💡 Avanzado/Referencia
   - **★ Propuesta del autor** — concepto o protocolo original, con aviso desplegado bajo el título: *marco propio del manual, no terminología del sector*. Tradúcelo con la tabla de equivalencias antes de citarlo en una licitación, auditoría o entrevista.
   - **⚡ Frontera de investigación** — tendencia emergente, no consolidada; no bases arquitectura solo en ella.
   - **Sello de fecha** (`2026-08`) — última revisión de la sección. El sello naranja (`2026-08 · caduca rápido`) marca contenido perecedero: precios, *leaderboards*, calendario regulatorio, nombres de modelo. **La ausencia de sello significa que la sección no depende de datos con fecha**, no que esté sin revisar.

4. **Modo oscuro** disponible (🌙 en la barra de navegación). Los elementos interactivos (calculadoras, tabs, laboratorios, simuladores) requieren JavaScript habilitado.

### Rutas MVP (si solo tienes tiempo para lo esencial)

- **Ingeniero/Datos:** Cap. 1–3 → 5–7 → 12 → 13 → 15 → Apéndice A
- **Gobernanza/Compliance:** Cap. 4 → 11 → 14 → 16 → Apéndice B
- **Dirigente/Sponsor ejecutivo:** Cap. 11.1 → 14.1–14.2b → 16.2 → 14.5
- **Arquitecto/Producción:** Cap. 5–10 → 12–13 → 15 → Apéndice A → 16 si alto riesgo

---

## Novedades recientes

| Versión | Contenido principal |
|---|---|
| **v140** | §12.4c: el precio de lista no es el coste de enrutar (caché, reintentos y espera; coste por tarea completada). |
| **v142** | §12.x y §14.y: enmascarar no es anonimizar (términos RGPD, correcciones de garantías absolutas). |
| **v161** | §3.4: METEOR 1.5 (Meteor Universal, WMT 2014) y el apéndice A de BERTScore sobre errores de hecho, con los textos completos leídos. |
| **v162** | §10.2: fila previa «¿se resuelve sin LLM?» en la tabla del agente mínimo viable y nota sobre cartografiar el flujo antes de automatizar. |
| **v163** | §13.15.2: nota sobre la validación en la migración de código heredado con IA (Google, IBM, MITRE, COBOL-Coder), con los cinco PDF leídos. |
| **v182** | §20.3: estado del preprint de Kosmyna (v2, participantes), dato de citas de la sesión 1 y aviso sobre una cifra circulante no hallada en el texto |
| **v183** | §21.8: identificadores OWASP LLM04–LLM10 contrastados con el README oficial; tabla en el orden oficial; fecha de publicación corregida (4/8/2026) |
| **v184** | §10.9.8: nota sobre cómo mide Uber la utilidad de un skill (comparación con y sin skill, fallos registrados por los agentes, coste de definiciones MCP) |
| **v185** | §0.4.6: nota sobre cómo se mide la alucinación (Vectara, HalluHard, RIKER, AA-Omniscience, FaithBench) |
| **v186** | §0.4.6: corrección de la nota (AA-Omniscience v1.1, HalluHard sin y con web) |
| **v187** | §0.4.6: FACTS Grounding añadido a la nota de medidas de alucinación |
| **v188** | §0.4.6: Context Rot añadido y matiz de RIKER (Qwen3) en la nota de medidas de alucinación |
| **v189** | §8.8: ámbito de la caché semántica (usuario, memoria, borrado y controles de salida) |
| **v190** | Refactor del sistema: manual en fragmentos, material volátil en 6 páginas, archivo único `manual-completo.html` (sin cambios de contenido, salvo los textos nuevos listados en el CHANGELOG) |
| **v191** | Tiempos de lectura corregidos: cada capítulo = máx(minutos declarados, palabras/150); cifras de módulo y de cabecera calculadas por el build |
| **v192** | Rutas de lectura del Módulo 0: horas y semanas calculadas por el build (capítulos y apéndices de cada ruta, 150 palabras/min) |
| **v193** | Ritmo de lectura a 100 palabras/min (texto denso): tiempos de capítulo, módulos, rutas y meses recalculados por el build |
| **v194** | Cap. 0 reordenado: §0.2 (tokens, probabilidad, generación) antes de neurona/retropropagación/RNN, que pasan a «Avanzado · Opcional» |
| **v195** | Cap. 0: remisiones con «§0.», cifras de tokenización retiradas, §0.4.6.6 y nota de siete pruebas «Avanzado · Opcional», figura de 11 pasos al final de §0.3 |
| **v196** | Cap. 1: ejercicio práctico como §1.5, §1.8 opcional, RAFT 80/20 según el paper, «+35 % recall» corregido, remisión a §2.4b |
| **v197** | Código de ejemplo: saltos de línea dentro de cadenas corregidos en §1.5, §6.x y §7.x (los bloques ahora compilan) |
| **v198** | §1.5: «Probado con Ollama local»; avisos sobre el umbral de distancia y sobre el modelo de embeddings en español |
| **v199** | §1.5: comentario de chunking corregido y párrafo con pruebas de troceo; §6.x: remisión al aviso de modelo en español |
| **v200** | §8.5 y §8.9: nota sobre el umbral 0,85 sin calibrar y el modelo de similitud en español |
| **v206** | Cap. 3: objetivo «Evaluar»; pentágono rotulado como concepto del autor |
| **v207** | Cap. 3: umbral de faithfulness medido (1,0 en respuestas cortas) y lección con fuentes |
| **v208** | Cap. 3: nota de umbrales ampliada con la segunda medición (corpus B) |
| **v209** | §1.5: cifras del recuadro de troceo verificadas contra el registro |
| **v210** | §1.5: distancias medidas con Chroma real |
| **v261** | Notas en §5.7g (expertos en disco; reparto por etapas y por contexto), §10.9.8 (grupo de control de un skill), §14.7 (agentes fuera del navegador) y §20.3 (ilusión de profundidad explicativa). |
| **v260** | Aviso sobre `temperature` (§0.3.3), compra de Helicone por Experiential Labs (§15.6) y fecha de revisión del Cap. 15. |
| **v259** | Condición del art. 63 para pymes (§4.5), norma EN 18286:2026 (§16.3) y llm-d v1.0 (§15.4c). |
| **v258** | Precios y modelos: tabla A.2 (Gemini 4, Claude 5.6, caché), ejemplos de A.1 y §9.5 y clasificación ARC-AGI-3 de §9.1. |
| **v257** | Contenidos volátiles: caché de Gemini (§15.4b), modelo del ejercicio RT-4, vídeo de Google (§22.6), herramientas retiradas o en mantenimiento (§15.6) y Gemini Robotics-ER 2 (§22.10). |
| **v256** | Modelos de OpenAI con retirada anunciada: la voz (§22.3) y la transcripción (§22.5) se actualizan, y los ejemplos de código pasan a `gpt-6-luna`. |
| **v255** | El Cap. 5 se divide en 5A (cómo funciona el modelo, §5.0–5.6) y 5B (entrenar, comprimir y servir, §5.7–5.7g) sin renumerar secciones. El Cap. 6 se divide en 6A (recuperación), 6B (grafos e indexación) y 6C (memoria y documentos). El Cap. 13 se divide en 13A y 13B, y el red teaming pasa al Cap. 21 (§21.9b). |
| **v254** | Rutas de lectura del Módulo 0: el Cap. 21 se añade como complemento condicional a las rutas Ingeniero, Arquitecto y Gobernanza; cifras de lectura medidas (Módulo 1 ≈ 6 h; 38 secciones plegadas ≈ 40.000 palabras). |
| **v253** | Revisión del material preliminar y de los Caps. 0–1: LoRA (cifras y memoria de GPU), late chunking (embedders válidos), atribución y proporción 80/20 de RAFT, umbrales de temperatura, casos ilustrativos rotulados y erratas. |
| **v252** | Verificación de fuentes y cifras fechadas: precios y modelos de los apéndices (GPT-6.3 Astra, Hugging Face sin créditos gratuitos), Shen y Tamkin con las cifras de la v3, tabla ARC-AGI-3 con la clasificación actual, role confusion y Adversa AI en el Cap. 13, ganchos con versiones mínimas y NumLeak en §13.2b. |
| **v251** | Revisión de apéndices y referencias: guía de costes (precios de lista releídos el 20/12/2026, calculadora y remisión a §5.7c), autoevaluaciones de módulo, índice de conceptos del autor (43 secciones) y glosario, tabla de equivalencias, referencias rápidas, referencias técnicas (KuzuDB archivado, licencia de Jina, ColBERTv2, vLLM) y Apéndice D (facturación de razonamiento, Estonia, MTP); cifras sin fuente marcadas «orientativo, criterio del autor» o «no verificada» |
| **v250** | Caps. 20–22: revisión de fuentes y cifras (casos de adopción de IA, ciberseguridad de LLM con ABJ/ReDPJ, JailbreakBench y regla de 2 de la AEPD, y sistemas multimodales con tokens de imagen, Whisper, licencias y precios de vídeo); citas sin verificar marcadas «no verificada» |
| **v249** | Caps. 17–19: revisión de roles (CAIRO como rol propuesto, estimaciones marcadas del autor), plan de 6 meses (referencias del navegador de semanas, horas, modelos retirados) y portfolio; casos marcados como ilustrativos |
| **v248** | Caps. 14–16: revisión de contenido y de fuentes (Cap. 14 gobernanza humana, Cap. 15 MLOps para RAG con precios y caching actualizados, Cap. 16 AI Act contrastado con el Reglamento 2026/1744); marcas de «no verificada» y de posición del autor |
| **v247** | Caps. 10–13: segunda pasada de fuentes (Cap. 10) y revisión de contenido de Caps. 11–13 (fuentes verificadas, ReDPJ, LLM Salting, laboratorio de red teaming, §13.9 ★); citas no verificadas marcadas |
| **v246** | Caps. 8–10: revisión de contenido (agentes, memoria, fuentes verificadas); traslados §8.8b→§10.4d, §8.4d→§21.7b y recuadros de §5.2→§6.12 |
| **v245** | Caps. 8 y 9: revisión de contenido (errores, fuentes, cifras orientativas, modelos fechados) |
| **v244** | Cap. 8, §8.4d (★): matizado «logs de entrenamiento del proveedor» (depende del servicio, plan y configuración) |
| **v243** | Cap. 8, B9: coste del ejercicio de §8.9 sustituido por una medición del autor (≈0,002 USD) |
| **v242** | Cap. 8, B9: cifras de 8.4, 8.5, 8.6 y 8.9 marcadas como orientativas (el coste del ejercicio queda pendiente de medir) |
| **v241** | Cap. 8, §8.5: dspy.ProgramOfThought eliminado en DSPy 3.5; se cita dspy.RLM como alternativa |
| **v240** | Cap. 8, §8.8: caching con descuentos fechados y coste de escritura; advertencia de compresión sin afirmación no respaldada |
| **v239** | Cap. 8, §8.5: Self-ask, Reflexion y Generated Knowledge con su fuente y descripción ajustada a los artículos |
| **v238** | Cap. 8, §8.5: corregido el valor por defecto de max_tokens en dspy.LM (None, no 1.000) |
| **v237** | Cap. 8, §8.5: DSPy con modelos de razonamiento, de «contraproducente» a «con matices», con fuentes y el error de configuración de dspy.LM |
| **v236** | Cap. 8, §8.5: DSPy con su fuente (Khattab et al., 2023), lista de optimizadores actualizada y cifras sin fuente retiradas |
| **v235** | Cap. 8, §8.8: HyperRAG descrito como motor de laboratorio (sin «producción»); script para reproducir las similitudes; voz de proceso retirada en §15.4b |
| **v234** | Cap. 8: voces de proceso retiradas (§8.2, §8.4c, §8.8); umbrales de fine-tuning integrados en el texto |
| **v233** | Cap. 8: afirmación sin fuente sobre «segunda causa de fallos en RAG» sustituida por formulación cualitativa |
| **v232** | Cap. 8: Chain-of-Thought con su fuente (Wei et al., 2022) y rango de ejemplos few-shot unificado como orientativo |
| **v231** | Cap. 8, §8.7b: cifras de Chakrabarti según la v2 del artículo (17,7 %, 67,2 %, pendiente −0,043) y matices del alcance |
| **v230** | Cap. 8: GBNF, JSON mode frente a Structured Outputs, API actual de DSPy y evaluación en test, Humanloop retirada, LLMLingua con su fuente, remisiones de 8.8b, notebook inexistente |
| **v229** | Cap. 7: recuadro de Adaptive-RAG/CRAG recortado (≈ 860 → ≈ 520 palabras); el argumento «el índice y el recuperador también centran» pasa de §7.3 a §20.5 |
| **v228** | Cap. 7: umbrales orientativos marcados, identificadores de Self-RAG, HyDE y late chunking, MMR sin sobrevender, ejercicio 7.5 con aviso de versión de RAGAS, Hit Rate@5 unificado |
| **v227** | Cap. 7: umbrales de faithfulness coherentes (bloqueo ≤ promedio ≤ alerta); Context Precision y reranking bien definidos; prefixing con contexto sintético con la evidencia de Anthropic; remisiones de «cinco pasos» corregidas |
| **v226** | Cap. 6: §6.13 contrastada con Daly (D1–D8); paralelo ERP/EHR/MCAS desarrollado solo en §6.13.6; ejercicio pasado a §6.14 al final del capítulo; §6.5a recortada |
| **v225** | Cap. 6: citas y cifras contrastadas con sus fuentes (AI Act art. 6(3), Jina v3, MMR, RRF, PageIndex, Lattice, niveles de GraphRAG); notas de proceso fuera del texto; duplicación en notas clínicas con Penn y Wrenn |
| **v224** | Cap. 6: MeMo, LightRAG y GraphRAG con las cifras de sus papers; §6.10 con el contexto por defecto actual de Ollama; caja de poda+destilación+MTP movida a §5.7d |
| **v223** | §4.4: referencias (model cards, OpenLineage); §5.7d/§5.7g: tres menciones a HyperRAG reunidas en una |
| **v222** | Cap. 5: coherencia interna (objetivo, mapa, «lost in the middle») y notas de proceso fuera del texto; §4.7b: SQL de solo lectura y fecha del Art. 50.2 |
| **v221** | Cap. 5: fuentes cerradas (Llama 3, GPT-2, Mistral, destilación, TRL, Groq/Nvidia) y cifras sin fuente rotuladas como orientativas o ilustrativas |
| **v220** | Cap. 5: correcciones verificadas contra fuente primaria (Mixtral, YaRN, outliers, LongBench v2, MLA, LoRA/QLoRA, temperatura 0) |
| **v219** | §4.3: medición propia de la estabilidad de una decisión con umbral (sesión frente a redacción) |
| **v218** | Laboratorios de errores: procedencia declarada (casos compuestos, cifras ilustrativas) |
| **v217** | Laboratorios de errores: casos 3-4, 3-3, 2-4 y 3-2 corregidos |
| **v216** | Cap. 4: puntos de pérdida de linaje numerados, Arts. 12 y 15, nota legal del widget, fuentes de Liang, RAND y Norly |
| **v215** | Cap. 4: caso con fecha del marcado de Claude, C2PA, ejemplo de deriva y causa del no-determinismo corregidos |
| **v214** | §3.1b y §3.7: calibración de un LLM local y faithfulness con descomposición, medidas |
| **v213** | §2.6: por qué probar el modelo en tu idioma (cifras de Belebele) |
| **v212** | §1.5 y §2.4b: recuperación multilingüe medida con Belebele |
| **v211** | §1.5: distancias con el mismo corpus en los tres idiomas |
| **v205** | Cap. 3: simulador rotulado, definiciones de RAGAS, calibración con fuente (parte sin decisión) |
| **v204** | Cap. 2: §2.4b con fuentes (OpenAI, nomic) y cita de Neo4j precisada |
| **v203** | Cap. 2: Neo4j (versiones), Palantir (acciones) y §2.4b («Top MTEB») corregidos tras la verificación |
| **v202** | Cap. 2: tabla de similitudes medida (3 modelos), simulador rotulado, cifras sin fuente retiradas |
| **v201** | Cap. 0: subtítulo sin «en 60 minutos» (la duración la calcula el build) |
| **v181** | Tablas con desplazamiento horizontal propio en pantallas de hasta 768 px (regla de estilo); sin cambios de contenido |
| **v180** | Corrección visual de la figura de 11 pasos del Cap. 0 (etiquetas que se solapaban); sin cambios de contenido |
| **v179** | §12.4b: párrafo con un estudio independiente sobre modelos de decisión tipada (modelos abiertos; no evalúa Jev), con sus límites. |
| **v178** | §10.9.6: corrección de la nota de las cuatro maniobras tras leer ambos artículos enteros (riesgos atribuidos a fuente o a manual; orientación de Anthropic sobre cuándo usar cada técnica). |
| **v177** | §10.9.6: nota con las cuatro maniobras de ingeniería de contexto (escribir, seleccionar, comprimir, aislar) y su mapa en el manual. |
| **v176** | §13.2b: fuga de datos en la evaluación (golden dataset, fine-tuning, componentes entrenados), con tabla de mecanismos y nota que separa lo establecido de la adaptación propia. |
| **v175** | Figura-síntesis del Cap. 0: añade los pasos de posición y softmax (11 pasos) y aclara RoPE y temperatura. |
| **v174** | §0.1.4: tabla de familias de redes previas al Transformer (MLP, CNN, recurrentes, autoencoder, GAN) con nota de límites. |
| **v173** | §0.1.3b: redes recurrentes (RNN, LSTM y GRU): por qué una RNN simple olvida y qué añaden las puertas, con dos ejemplos interactivos propios y una nota de límites. |
| **v172** | §10.2: nota «¿uno o varios agentes?» (seis fuentes: criterios y límites); §10.3: amplificación de errores medida (Kim et al.); errata en la tabla de anti-patrones (tokens, no latencia). |
| **v171** | §14.2b: nota sobre la «zona de deformación moral» (Elish; Kroll et al.): quien responde sin poder decidir, qué necesita el titular de «Responder» y límites. |
| **v170** | §20.3: nota sobre la diferencia entre descargar una tarea y rendir el juicio (Shaw y Nave; Shen y Tamkin: 50 % frente a 67 %, es decir 17 puntos, y sus límites). |
| **v169** | §13.16: nota sobre benchmarks de agentes: la puntuación es modelo más harness (cifras con el modelo fijo, qué declarar y límites). |
| **v168** | §12.x: nota sobre la ruta de ingesta de la PII (troceado, embeddings, almacén vectorial) y por qué un embedding no es un dato anonimizado (Vec2Text, OWASP LLM08:2025). |
| **v167** | §10.4b: nota sobre ejecución duradera (qué pasa si el proceso se cae a mitad del loop): cuándo hace falta, trampas (idempotencia, no determinismo) y límites. |
| **v166** | §10.2: nota con los cinco workflows de Anthropic (encadenamiento, enrutado, paralelización, orquestador-trabajadores, evaluador-optimizador) y el agente, con el PDF leído. |
| **v165** | §6.5: nota con un ejemplo resuelto de Precision@5, Recall@5, RR, DCG y nDCG@5 sobre una misma consulta. |
| **v164** | §6.6: nota sobre GraphRAG agéntico entrenado con refuerzo (Graph-R1, ICML 2026), con el PDF leído y sus límites. |
| **v160** | §3.4: BERTScore, METEOR y perplejidad (qué hace cada una, qué no ve y cuándo tiene sentido), con fuentes primarias. |
| **v159** | §7.2 y §7.3: cifra corregida del coste de reformular la consulta; HyDE con fuente primaria; nota sobre Adaptive-RAG, CRAG y Self-RAG como tres momentos de control, con mapa de las veinte técnicas de las listas. |
| **v158** | §10.9, §21.5, §20.3 y §14.5: guía de la AEPD sobre IA agéntica (memoria y aprobación humana); estudio de Strömberg, Lei y Wu sobre deberes y exámenes; tres capas de control de un agente (SASE, inspección de herramientas, decisión de negocio). |
| **v157** | §10.9.2 y §10.5c: nota sobre bucles, los cuatro fallos de contexto (Breunig) y el vocabulario agente / agéntico (Anthropic); nota sobre dimensionado del índice vectorial con cuantización y camino de escritura. |
| **v156** | §14.2b: el término «derechos de decisión» sí tiene literatura (Weill y Ross, 2004; MIT CISR, 2026); aviso y nota de convergencia corregidos y nota nueva sobre la matriz ambigüedad × riesgo del CISR, con las discrepancias de su propia figura. |
| **v155** | §13.16: nota sobre evaluar agentes (estado final frente a transcripción, juez estrecho con salida «no sé», comparar ejemplo por ejemplo, pass@k frente a pass^k), a partir de las guías de Anthropic y LangChain; ejemplo de las dos posturas de HyperRAG. |
| **v154** | §2.5.5.4: caso con fecha que compara las «ontologías» de Databricks, Microsoft Fabric IQ, Palantir Foundry y Neo4j (formalismo compartido frente a capa de producto), con cautelas y enlace con la puerta de promoción de §6.13.4. |
| **v153** | §6.3: nota sobre por qué hay dos etapas y qué cuesta la segunda (coste lineal con los candidatos, sigmoide no es calibración) y aviso de que las cifras de «ganancia típica» son orientativas y sin fuente única. |
| **v152** | §6.4b nuevo: calculadora interactiva del tamaño de un índice vectorial (dimensión × precisión × sobrecarga × réplicas, con comprobación de RAM) y dos casos precargados. |
| **v151** | §6.13.7 nuevo: lo promovido caduca (recibo de versión, comprobación determinista, cuatro estados) con figura interactiva propia; puentes en §6.11.2 y §6.13.4; matiz «fundamentado no es vigente» en §3.2. |
| **v150** | §5.7b.3: la «especialización emergente» de los expertos deja de presentarse como ventaja; pasa a limitaciones con el primario (Mixtral, §5) y una cautela. |
| **v149** | §21.8: tabla OWASP agéntico cotejada con el documento completo en ASI05 y ASI07; ambas marcadas como cobertura mínima del manual. |
| **v148** | §21.8: mapa del OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10) → secciones del manual; §14.5: tres campos del registro de riesgos de agentes (autoridad, evidencia, disparador) y regla de reversibilidad. |
| **v147** | §9.8, «RAG agéntico»: la figura lineal se sustituye por un widget interactivo con el bucle (evaluar, reformular, abstenerse) y comparación con RAG lineal. |
| **v146** | Contraste en tema claro: los widgets de tarjeta oscura (§1.2, §3.4, §6.13.2, tablas de herramientas y otros) dejan de heredar texto oscuro. |
| **v145** | §13.15.4: un control en un gancho debe decidir de antemano si falla cerrado o abierto (Microsoft Learn, Claude Code, Agent SDK). |
| **v144** | §5.7c y §0.4: BitNet (entrenar en ternario no es cuantizar después) y ejemplo «demo sintética vs. modelo entrenado». |
| **v143** | §10.10.4: la cifra de 70.000 del incidente OpenAI/Hugging Face cuenta mensajes y archivos (cotejo con METR/Redwood). |
| **v141** | §5.7d: CUDA Graphs, TPOT, goodput, chunked prefill y caché KV cuantizada. |
| **v139** | Cap. 22: licencias y precios de voz contrastados con fuentes oficiales; Sora 2 discontinuado. |
| **v138** | §21.11: AIPD frente a evaluación de derechos fundamentales (art. 27 AI Act); Shida y art. 50 verificados. |
| **v137** | Apéndice B: criterios de superación por módulo y caso de transferencia; Módulo 1 unificado en ~5 h. |
| **v136** | Segunda pasada tanda 3 (cifras sin fuente en Cap. 7–9, 13, 14) y F-18: etiqueta de estatus en cada concepto del autor. |
| **v135** | ALiBi y RoPE de la enciclopedia contrastados con los artículos completos de BLOOM y Falcon. |
| **v134** | Enciclopedia de §5.2b.3: años y atribuciones contrastados con los artículos originales (arXiv); CLIP, Falcon, Performer-ADN y otros usos erróneos retirados. |
| **v133** | La enciclopedia de §5.2b.3 pasa de «47 mecanismos» a catálogo de 47 entradas; años y descripciones exageradas corregidos. |
| **v132** | Segunda pasada, tanda 2: porcentajes sin medición de los Cap. 1, 5 y 6 convertidos en reglas prácticas; marca de agua de Anthropic fechada. |
| **v131** | Segunda pasada, tanda 1: Web Semántica como interpretación del autor; porcentajes sin fuente de los Cap. 17–19 y 10 declarados estimaciones. |
| **v130** | «Trendslop» y conservadurismo estadístico presentados como tendencia con hipótesis del autor; alucinaciones: «inevitables» matizado; temperatura 0 «casi determinista». |
| **v129** | Cap. 22 al día (imagen, vídeo, VLM abiertos, audio) con fuentes secundarias fechadas y licencias a verificar. |
| **v128** | Búsqueda híbrida deja de ser «la recomendada»; la garantía «cero desconocidos» del BPE por bytes se matiza y se retira la cifra 30-50 % del español. |
| **v127** | Apéndice A: precios de lista en USD con fecha y fuentes oficiales (23/10/2026), calculadora con input/output separados, cifras sin fuente declaradas estimaciones; Cap. 22 marcado como histórico donde describe modelos de 2023–2024. |
| **v126** | El experimento de convergencia multi-sistema (§20.1) se declara observación exploratoria del autor, con sus límites y lo que haría falta para validarlo; el checkpoint del Cap. 20 se corrige; el «70 %» del Cap. 15 deja de ser una cifra. |
| **v125** | Atención causal vs. bidireccional explicada con precisión (definición, §0.1.5, §5.2, tabla de variantes) y demo con modo causal; §5.2b.2 corregida: CLIP, GPT-4V, LLaVA y RAFT ya no se presentan como usuarios de cross-attention. |
| **v124** | Proveedor y deployer del AI Act corregidos en todo el manual: quien construye un sistema sobre una API es proveedor de ese sistema (y deployer si lo usa); nuevo test de roles en §16.2, clasificador con cuatro roles, quiz y glosario alineados, alcance territorial según el art. 2 y fechas del Omnibus en §16.3. |
| **v123** | Corrección de sobreafirmaciones señaladas por una auditoría externa: regla del delta ASR y umbrales de criticidad marcados como heurística del autor, «causa principal» y ARC-AGI-3 rebajados a hipótesis, frase de prevalencia multimodal retirada, mapa OWASP actualizado a 2026, enlaces de plantilla eliminados. |
| **v122** | Cuatro pendientes del triaje a la vez. Nueva §9.7b «Cómputo en inferencia: generar y elegir» (voto, mejor de N, autorrefinamiento, árbol/haz/MCTS, pensamiento extendido; regla de verificador primero; límites de las fuentes). Dos notas «Matiz (2026-10)» con casos fechados en §13.2 (OpenAI) y §13.7 (Anthropic), una en §14.2b (confianza y metacognición con IA, estudio exploratorio) y dos retoques en §8.8b y §10.4b (verificador con contexto fresco; tasa de aprovechamiento). |
| **v121** | §4.3 gana un recuadro «Matiz (2026-10)» sobre la reproducibilidad de la *medición* (no solo de la salida): repetir, reformular, comparar entre sistemas y validar el instrumento de extracción, con el caso de un preprint de 2026 y sus límites. |
| **v120** | §21.5.1 suma una fila a la tabla de canales de salida («la salida del agente, leída por otro agente») y un recuadro «Matiz (2026-10)» tras el Caso 4: las inyecciones que se copian (informe de laboratorio de OpenAI, sin incidente ni tasas; antecedente Morris II, 2024). |
| **v119** | §10.10.1b nuevo: una petición MCP de punta a punta (actores, ocho pasos, quién controla herramientas, recursos y prompts) con un simulador interactivo de cuatro pestañas —recorrido por revisión, transporte y escenario; qué cambia entre las revisiones 2025-11-25 y 2026-07-28; quién controla qué; capa de confianza— y un recuadro de revisión. §10.9.4 suma una línea con el segundo caso de la puerta verificable. |
| **v118** | §5.7d gana un simulador interactivo de caché KV y de las fases prefill y decode: arquitecturas reales de Llama (con GQA), pesos y caché frente a la memoria de la GPU, TTFT e ITL calculados con un modelo de techo (roofline) y el punto en que decode deja de estar limitado por la memoria. |
| **v117** | §0.1.3 gana un ejemplo interactivo de retropropagación (cuatro pasos: pasada hacia delante, gradientes por la regla de la cadena, actualización con tasa de aprendizaje ajustable y nueva predicción), con un párrafo de enlace que define retropropagación y descenso del gradiente. Ejemplo adaptado de una infografía de Tech with Mak, con las cifras recalculadas. |
| **v116** | §10.4 gana un recuadro sobre la autoridad de los esquemas de arquitectura de asistentes comerciales obtenidos preguntándole al propio asistente: hipótesis, no documentación; separar lo confirmado por el proveedor de lo autodeclarado. |
| **v115** | §20.1 y §20.3b ganan dos evidencias sobre decisiones asistidas por IA: el *trendslop* (siete modelos convergen en las mismas estrategias de moda, HBR marzo 2026) y el experimento de IMD (más confianza y peor previsión con ChatGPT que discutiendo con colegas, HBR julio 2025). |
| **v114** | §2.4 gana el "contrato de embedding" (prefijos de consulta/documento, pooling, normalización y métrica, preprocesado), verificado contra fichas de Hugging Face. §5.7b corrige una contradicción: un MoE de 671B no "cabe en hardware accesible" a 4 bits (≈335 GB de pesos); activos estiman cómputo, residentes determinan memoria. v113: matiz en §10.9.4 sobre memoria de política auto-evolutiva. Detalle en [CHANGELOG.md](CHANGELOG.md) |
| **v112** | §12.4b gana la fila que faltaba entre "clasificador especializado" (categorías fijas) y "LLM generativo" (contexto abierto): puntuación de candidatos a cardinalidad variable, a raíz de una nota técnica académica sobre Jev (Perez, EPITA) — citando Laya (código abierto, verificado) en vez de solo el producto comercial. Grounding en el reranker de HyperRAG, ya en producción sin haberlo nombrado así. v110–v111: cambios no documentados en este changelog (hueco anterior a esta sesión). Detalle en [CHANGELOG.md](CHANGELOG.md) |
| **v109** | Revisión post-auditoría: limpieza de andamiaje editorial (notas de versión y rótulos de maquetación fuera del texto), glosario reordenado y reparado, §10.9–10.10 devueltas al Cap. 10, entrada duplicada de §12.6 retirada, referencias cruzadas corregidas, Cap. 21 ampliado (inyección indirecta, tríada letal, seguridad de agentes y MCP, patrones defensivos, mapa OWASP) y su tabla AI Act/RGPD/CNIL corregida. Detalle en [CHANGELOG.md](CHANGELOG.md) |
| v61 | Unificación del sistema de caducidad bajo un único sello de fecha (62 secciones fechadas, 18 marcadas como perecederas); retirada del número de versión de los sellos, que duplicaba la fecha; deduplicación de las notas de frontera (11 → 4) y reescritura sin referencia temporal; nueva fila en la leyenda que define el sello y el significado de su ausencia |
| v60 | Versionado por sección con formato `[vNN-AAAA-MM]` y CSS propio |
| v59 | Notas de frontera en Wiki Memory, DocLang, ARC-AGI-3 y Grey Alignment; diagnóstico RAGAS con umbrales accionables (`faithfulness`, `context_recall`) y acciones correctivas |
| v58 | Dos niveles de autoridad para ★ (badge lila + aviso bajo el título: *no citar como estándar*); retirada de las 90 etiquetas 🆕 vNN; retirada de la cifra «60–90 % de reducción de alucinaciones» por carecer de fuente, sustituida por el procedimiento de línea base propia; §20.6 tercer patrón: el conteo sin método |
| v57 | §20.6 el patrón de la cita invertida ★; §13.14.6 generación multi-modelo: cuando la convergencia no es señal ★; §20.6 condiciones de falsación; refuerzo del bloque anti-antropomorfización con el hallazgo del J-space (Anthropic, Transformer Circuits, julio 2026); condicionalización del veredicto del Cap. 4 y de la columna de referencia cortical |
| v53 | §8.8b Orquestación de agentes en grafo |
| v52 | §5.7e Arquitecturas de hardware |
| v51 | Notas de campo y trazabilidad del fallback silencioso |

*Historial editorial detallado en [CHANGELOG.md](CHANGELOG.md).*

---

## Filosofía del manual

Tres principios atraviesan todo el documento:

1. **La coherencia no es corrección.** Un sistema que produce outputs plausibles sin traza verificable no es un sistema medido: es un sistema estimado. Todo el aparato de trazabilidad (DecisionRecord, `evidence_type`, *silence rate*) existe para hacer visible esa diferencia.

2. **La supervisión que no deja huella es decorativa.** Del Patrón Sándwich al sesgo de automatización: la responsabilidad solo es real si es verificable contra la traza.

3. **Toda métrica tiene una epistemología.** RAGAS, ground truth, benchmarks, conteos: el manual dedica secciones enteras a qué miden realmente las métricas estándar — y qué dejan sistemáticamente fuera. Desde v58 esa exigencia se aplica también al propio manual: una cifra sin fuente se retira, y un conteo sin método declarado no cuenta como medición.

---

## Ficha técnica

- **Formato:** HTML de un solo archivo, ~2,9 MB
- **Idioma:** español
- **Extensión:** ~175.000 palabras (≈ 390 páginas a 450 palabras/página) · 23 capítulos · 5 apéndices · 5 laboratorios · 7 simuladores · glosario de 111 términos
- **Estructura interna:** 240 secciones de nivel 2, 341 de nivel 3, 213 tablas, 25 bloques de código
- **Licencia y uso:** material de formación de autor. Los conceptos ★ son propuestas originales: quien los adopte asume la responsabilidad de validarlos en su contexto (véase §13.12 sobre adopción de métricas de autor)
- **Autor:** Wontolla00 — Senior Data & BI Project Manager · R&D en observabilidad y gobernanza de LLM (proyecto Empreinte)

### Notas de integridad

Dos salvedades sobre la autonomía del archivo, para no prometer más de lo que cumple:

- **No es totalmente offline.** El documento carga tipografías desde `fonts.googleapis.com`. Si necesitas cero llamadas de red —entorno aislado, requisito de privacidad—, incrusta las fuentes o sustitúyelas por la pila del sistema. El resto del contenido, incluidos los siete simuladores, es local.
- **Enlaces de notebooks pendientes.** Las referencias a `github.com/your-repo/…` y sus equivalentes en Colab son marcadores de posición, no destinos válidos. Sustitúyelos por el repositorio real o retíralos antes de distribuir.

---

*"La diferencia entre gobernanza aspiracional y gobernanza instrumentada: responsabilidades que dejan huella verificable en cada decisión."* — §14.2b
