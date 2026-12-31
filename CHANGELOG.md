# Changelog — Comprender la IA

Historial editorial del manual. Las notas de proceso ("se movió aquí en v91", "añadido en v98"…) viven en este fichero y no en el texto que lee el alumno.

## v261 (31/12/2026) — Cinco notas de la revisión de fuentes

Solo texto añadido; ninguna frase anterior se modifica.

**§5.7g.** Leer expertos del disco como excepción a tenerlos todos en memoria (CI-SD-1) y reparto por etapas y por contexto, con vLLM y Llama 3 405B (CI-PP-1).

**§10.9.8.** Comprobar que el grupo «sin skill» lo está de verdad: caso del benchmark de Ponytail (CI-SK-1).

**§14.7.** Agentes que una extensión de navegador no ve: detección en la red y en el equipo, con su coste de privacidad (CI-SH-1).

**§20.3.** Ilusión de profundidad explicativa con un chat de IA (Aslanov et al., 2026) y ejercicio (CI-EX-1).

**Tests.** Nueva huella en `tests/baseline/index.f5.sha256`. Las cinco notas se abrieron en Chromium (1.200 y 390 px); no se ejecutaron las pruebas de navegador del repo. Detalle en `taller/Registro_manual_v260_a_v261.md`.

## v260 (28/12/2026) — Aviso sobre temperatura, Helicone y fecha del Cap. 15

**§0.3.3.** Aviso: la versión 2026-10-21 de la API de Anthropic rechaza `temperature`, `top_p` y `top_k` (documentación oficial, comprobado el 28/12/2026).

**§15.6.** Se añade que Experiential Labs anunció el 4/12/2026 la compra de Helicone (blog del comprador).

**Cap. 15.** El recuadro indica que precios, caché, herramientas y llm-d se revisaron el 27/12/2026; el resto conserva la fecha de junio.

**Tests.** Un texto de v189 declarado como editado en `test_volatil.py` y nueva huella en `tests/baseline/index.f5.sha256`. No se han ejecutado las pruebas de navegador.

## v259 (27/12/2026) — AI Act: pymes y norma armonizada; llm-d v1.0

**§4.5.** El régimen simplificado del art. 63 para pymes exige no tener empresas asociadas ni vinculadas (Reglamento (UE) 2026/1744).

**§16.3.** Se añade EN 18286:2026, primera norma armonizada del AI Act (art. 17). Fuente: nota de la Comisión; el texto de la Decisión (UE) 2026/2274 no se ha leído.

**§15.4c.** llm-d v1.0 (20/10/2026). La cifra de 13,9× consta en el README oficial como «offloading jerárquico de KV frente a solo GPU»: se corrigen la redacción «a disco» y las dos notas que la daban por no confirmada.

**Tests.** Dos textos de v189 declarados como editados en `test_volatil.py` y nueva huella en `tests/baseline/index.f5.sha256`. No se han ejecutado las pruebas de navegador.

## v258 (27/12/2026) — Precios, modelos y ARC-AGI-3

**Apéndice A.2.** Se añaden Gemini 4 Neon y Gemini Helium; el precio de Gemini 4 Carbon y los de Claude Opus y Sonnet 5.6 pasan a fuente oficial (se quita «según prensa»); Opus 4.1 figura como retirado; el rango de lectura de caché pasa a 2 %–10 %. **A.1 y §9.5.** Nombres de modelos vigentes. **§9.1, ARC-AGI-3.** Clasificación consultada el 27/12/2026: encabeza Claude Opus 5.6 (86,6 %) y entra Claude Sonnet 5.6 (70,7 %). Detalle en `taller/Registro_manual_v257_a_v258.md`.

## v257 (27/12/2026) — Contenidos volátiles: caché de Gemini, modelos y herramientas retirados

**Caché (§15.4b).** Gemini 4 y Helium descuentan un 95 % en lectura, no un 90 %. La tabla de lectura y escritura pasa a tarifas oficiales (Claude Sonnet 5.6 y Fable 5.2, gpt-6-luna, Gemini Helium); desaparece la idea de que Gemini cobra la escritura por debajo de la entrada: Google Cloud la cobrará a 1,25× en Neon, Hydrogen y Helium desde el 12/01/2027. **Ejercicio RT-4.** `o3-mini` (apagado el 23/10/2026) se sustituye por DeepSeek-R1 en local o `gpt-6.2-sol`. **Vídeo (§22.6).** Veo 3.1 preview está apagado en la Gemini API; entra Gemini Omni 1.2 Flash. **Herramientas (§15.6).** Salen Helicone (en mantenimiento) y Prompt flow (retirada el 20/04/2027), con nota. **Robótica (§22.10).** Gemini Robotics-ER 1.6 pasa a ER 2. Detalle y lo no verificado en `taller/Registro_manual_v256_a_v257.md`.

## v256 (23/12/2026) — Retiradas de modelos de OpenAI de enero y febrero de 2027

**Voz (§22.3).** `tts-1`, `tts-1-hd` y `gpt-4o-mini-tts` se apagan el 6/01/2027; se recomienda `gpt-realtime-2.1-mini` (Realtime API) con sus límites. **Transcripción (§22.5).** Se quitan los precios de `gpt-4o-transcribe` y `gpt-4o-mini-transcribe` (retirada el 26/02/2027). **Código y texto (§6.10, §7.2, §8.2, §8.5, §8.6, §8.9, §9.7, §22 y ejercicio 15).** `gpt-4o` y `gpt-4o-mini` (retirada el 14/01/2027) pasan a `gpt-6-luna`, con `reasoning_effort="none"` en los ejemplos con límite de tokens o temperatura. Fuentes: página de retiradas y de precios de OpenAI, consultadas el 23/12/2026. Detalle y lo no verificado en `taller/Registro_manual_v255_a_v256.md`.

## v255 (22–23/12/2026) — El Cap. 5 se divide en 5A y 5B, y el Cap. 6 en 6A, 6B y 6C

El Cap. 5 (unas 21.000 palabras) se parte en **5A, cómo funciona un LLM por dentro** (§5.0–5.6) y **5B, entrenar, comprimir y servir un modelo** (§5.7–5.7g). Las secciones conservan su número, así que las remisiones siguen valiendo. El 5A cierra con su propio «Resultado de este capítulo» (primera parte del anterior); el 5B abre con cabecera, objetivos y mapa (objetivos y filas movidos desde el mapa del 5). Actualizados índice, rutas de lectura, navegación y tiempos (≈ 1 h 30 min y ≈ 2 h). Ancla nueva `#cap5b`. El 5B tiene su propio checkpoint de tres preguntas (§5.7.5, §5.7b, §5.7c). El recuadro «qué cubre» del 5A sale de la cabecera azul, donde no se leía. En modo Núcleo, los checkpoints ya no quedan ocultos dentro de una sección de profundización (le pasaba al de 5A). Detalle en `taller/Registro_manual_v254_a_v255.md`.

**Cap. 6 (23/12).** Se parte en **6A, búsqueda vectorial avanzada** (§6.1–6.5 y el ejercicio §6.14), **6B, grafos e indexación estructural** (§6.5b–6.10b) y **6C, memoria y documentos** (§6.11–6.13), sin renumerar secciones. Checkpoints nuevos en 6A y 6B; el de §6.11 sigue en 6C. El recuadro de resultado, que estaba a mitad de §6.6, se reparte entre los tres capítulos. El ejercicio §6.14 pasa al final de 6A. En el índice, las secciones de 6A, 6B y 6C cuelgan de su capítulo, el Módulo 6 va detrás del 5, como en el texto, y apéndices, índice de autor y glosario quedan al final, en un bloque propio. Los apéndices pasan a ir en orden, en el texto y en el índice: A, B, C, D, R, índice de autor y glosario.

**Cap. 13 (23/12).** Se parte en **13A, validación y QA en producción** (§13.1–13.10) y **13B, métricas, ground truth y fiabilidad** (§13.11, 13.12 y 13.14–13.16). El red teaming y su laboratorio pasan al Cap. 21 como **§21.9b** (antes §13.13); es la única sección que cambia de número y sus anclas no cambian. El pie del manual incluye el Módulo 6. 13A y 13B tienen ahora un checkpoint de cinco preguntas cada uno. Todos los capítulos con checkpoint tienen ahora cinco preguntas: se crean en los Cap. 0, 2, 3, 4, 7, 8, 10, 11, 14, 15, 16, 21 y 22, y pasan de tres a cinco en los Cap. 1, 5A, 5B, 6A, 6B, 6C, 9, 12 y 20. Los Cap. 17–19 no llevan.

**Correcciones tras verificar (23/12).** AlphaGeometry (§9.8): el 0 era de GPT-4; el motor simbólico solo resolvía 14/30. Suplantación de rol (§21.9b.4): el estudio sí usa prompt injection (CoT Forgery). Caché de Gemini (§15.4b): 90 % en 2.5 y posteriores. Se sustituyen etiquetas «no verificada» por su fuente (Gemini 5/5, sabotaje de navegación, AISec, NeurIPS, Robodebt) y se reescribe el origen de «verdad del suelo».

Pendientes menores (23/12): nota en §13.9 que distingue *silence rate* y tasa de abstención (CI-AB-1, texto propio, para revisar). Apéndice A.2: gemini-4-carbon sustituye a gemini-4-argon (obsoleto), Claude Opus 5.6 y Sonnet 5.6 sustituyen a las filas 5.5 (precio según prensa; la copia consultada de la página oficial no los listaba), filas de OpenAI contrastadas con las columnas. Cap. 22: licencias de imagen contrastadas con sus fichas, Gemma 4 con la model card de Google, Deepgram Aura-2 con su página de precios, lista de vídeo rehecha con la tarifa y las obsolescencias de Google y el catálogo de Runway. La nota de BitNet (§5.7c) ya estaba hecha (v144 y v254). Dossier jurídico de §16.2–§16.4 puesto al día en dos filas; la revisión externa sigue pendiente. **Sin verificar:** que SD 3.5 Large sea el último abierto y FLUX 3 solo API, licencias de los demás tamaños de Qwen3-VL, precios de gemini-3.8-flash en la copia consultada (no aparecía), DeepSeek (no releído hoy).

## v254 (21/12/2026) — Cap. 21 en las rutas de lectura y cifras de lectura medidas

Las tarjetas de ruta de la portada y la ruta MVP de «Antes de empezar» (0003, 0007) añaden el Cap. 21 (ciberseguridad) como complemento condicional («si tu sistema recupera contenido externo o usa herramientas») en las rutas Ingeniero, Arquitecto y Gobernanza. Las horas y semanas de cada ruta no cambian: el Cap. 21 no se cuenta en ellas. Además, las cifras de lectura dejan de ser a ojo: el Módulo 1 usa la cifra calculada por el build (~6 horas, igual que el índice; decía ~5) y la descripción de los modos Núcleo/Completo da 38 secciones plegadas y unas 40.000 palabras (medidas; decía 33 y 32.000). Además, se repara el Checkpoint del Cap. 1 (pregunta 1): los tres botones tenían el `onclick` roto desde las primeras versiones (comillas escapadas dentro del atributo) y no daban retroalimentación; se restaura el texto original (recuperado de la v53) con «grounding falso». Y se repara el Checkpoint de §6.11 (quiz-611): faltaba el recuadro de retroalimentación tras cada pregunta, así que el script fallaba al responder y no se mostraba ni la explicación ni la puntuación. Verificaciones cerradas con las capturas y el PDF de David: FACTS Grounding (0475: clasificación del 13/12/2026, 32 modelos, rango 20,1–84,2 %, método leído en la página); Sander et al. (0058: el caso por API sí está medido; dos familias de marca); BitNet (0031 y modelos/0125: Falcon-E-3B de TII, 3.000 millones, supera a los 2,4 mil millones de Microsoft). Contextual Retrieval confirmado sin cambios. Cierre del 22/12/2026: Tesla citado sobre el cierre EA22002 de la NHTSA (13 accidentes mortales y 14 muertes en los 211 choques frontales); fecha del estudio de Arcom corregida a septiembre de 2025; la frase sobre MCAS de §6 se atribuye al panel JATR (F2.7-A y O8.4-A) y la última frase queda marcada como lectura del autor; enlace al informe de OpenAI sobre inyecciones autorreplicantes; página del informe del KNKT (§1.17.7.9, pp. 153-154); cifras de jailbreak sin fuente (99,4% / 98,4%) sustituidas por EasyJailbreak y arXiv 2410.10150; multas de la SREN según el art. 10-1 de la LCEN; respaldo del efecto del chat template en el caso del arnés (arXiv 2609.31360). Tras el push: caso del arnés con su fuente (model card) y sin la frase de la «mitad de la tabla», que no tenía respaldo; Adversa/Grok con la cifra atribuida vía The New Stack y CVE-2026-149028; retirada la afirmación sobre Claude Sonnet 4.5; enlace al artículo del ICML. §13.15 cotejado con los registros de HyperRAG: corregidas cuatro frases (qué defectos invalidaron tandas, duración 1,6 h → 31,7 h, recuentos de fabricación en lugar de «×5») y precisado que el coste de 37 puntos es del modo llm. Cifras de Arcom (62% / 44%) comprobadas en la página del estudio y redacción ajustada a ella. Último repaso de pendientes: enlace a §2.4b en §4.7b; ejercicio 7.5 reescrito para la API de colecciones de RAGAS 0.4 con Ollama (ejecutado por David el 22/12/2026 con llama3.1: 0,33 / 0,72 / 1,00 / 1,00; el texto explica cómo leerlo); fecha de próxima revisión en los seis temas volátiles. Detalle en `taller/Registro_manual_v253_a_v254.md`.

**Pruebas:** las del procedimiento habitual (ver el registro).

## v253 (21/12/2026) — Revisión del material preliminar y de los Caps. 0–1

Primera revisión documentada de la portada, el índice, las guías de lectura y los Caps. 0 y 1. Detalle en `taller/Informe_revision_cap0_cap1_preliminar.md` y `taller/Registro_manual_v252_a_v253.md`.

**Cap. 1 (LoRA y RAFT)**
- §1.6b: «7.000 millones de celdas» (decía 4.000), «unas 400 matrices» (decía ~280) y la memoria de LoRA precisada (8 GB solo con el modelo base cuantizado a 4 bits).
- §1.4: el late chunking exige un embedder que devuelva vectores por token (Jina v3, nomic-embed-v1.5); se retiran Voyage 3 y Cohere Embed v4 y la cifra de «órdenes de magnitud».
- §1.7, §1.8 y glosario: RAFT atribuido a UC Berkeley; el paper (§4.4) destaca P = 80 %, con óptimo variable (40, 60, 100 %); el 80/20 del manual se rotula ilustrativo.

**Cap. 0, portada e índice**
- §0.3.3: umbral de «temperatura alta» alineado con la tabla (≈0.8–1.0).
- Caso de la portada y lección del Cap. 0 rotulados como ilustrativos, sin fuente publicada; errata «alucinoar».
- Índice: «más de 440 entradas» (decía 443; hay 447) e insignias de fecha 2026-12. Intro del Módulo 1: «Cinco capítulos». Primer objetivo del Cap. 0 sin verbo duplicado.

**Pruebas:** las del procedimiento habitual (ver el registro).

## v252 (21/12/2026) — Verificación de fuentes y cifras fechadas tras v251

Contraste de cifras, fechas y fuentes de los apéndices y de los Caps. 9, 13, 20 y 21. Detalle en `taller/Informe_verificaciones_pendientes_v251.md`, `Informe_fuentes_cap20_cap21_v251.md`, `Informe_evaluaciones_fechadas_9_v251.md`, `Informe_fechas_cap13_v251.md` e `Informe_numleak_13_2b_v251.md`.

**Verificaciones**
- Hugging Face Inference Providers: sin créditos gratuitos desde el 7/10/2026 (0369). Precios: GPT-6.3 Astra (11/12/2026, mismo precio) y GPT-6.1 Terra en A.1/A.2; Gemini 3.5 Flash-Lite 0,30 / 2,50 verificado. Licencias de los modelos abiertos de §22.7 contrastadas con sus fichas. Referencias: autores de Late Chunking, forks de Kuzu, `langchain-classic`; retirada la cifra de latencia de BGE-Reranker en CPU y la de MTP (+39–67 %); recursos en español de C.5 sustituidos por los comprobados. Detalle en `taller/Informe_verificaciones_pendientes_v251.md`.
- Cap. 20 y 21.8: cifras de Shen y Tamkin según la v3 del artículo (4,15 puntos sobre 27; 15,4 %), diseño de Romasanta precisado (15.000 ensayos solo con ChatGPT-5), fecha de la columna de VoxEU, Shaw y Nave con sus tres experimentos preregistrados, estudio de «10 minutos» identificado (arXiv 2604.04721) y matiz de OWASP actualizado. Detalle en `taller/Informe_fuentes_cap20_cap21_v251.md`.
- §9.1 y §9.5: tabla de marzo de 2026 de ARC-AGI-3 con las cifras actuales de la clasificación (0,4 / 0,5 / 0,2 %), columna «provider adapter» y coste de 7.200 a 29.500 USD; nombres de modelo de diciembre en la guía de selección. Tabla del LDT (§9.10.5) contrastada con el Apéndice J sin cambios. Detalle en `taller/Informe_evaluaciones_fechadas_9_v251.md`.
- §13.7 y §13.15: la introducción del blog de Anthropic da dos cifras del 95 % (consultas automatizadas y precisión); ganchos de Copilot Studio con la fuente primaria de Microsoft (12/10/2026). DeepSeek-V4 comprobado sin cambios. Informe `taller/Informe_pendientes_13_deepseek_v252.md`.
- §6.12.3 y Cap. 21: Van Stijn y Wensley es de 2001 (no 2005); cifras del MCAS con fuentes de prensa del informe del KNKT; el identificador de Text-DJ era erróneo (arXiv:2602.00420, enero de 2026; añadido a las referencias); cronología de Tay corregida. Informe `taller/Informe_citas_cap6_cap21_v252.md`.
- §13.2b: NumLeak (Kotawala, arXiv 2605.30393) en la fila «Contaminación del benchmark». Informe `taller/Informe_numleak_13_2b_v251.md`.
- Cap. 13: autoría y referencia del artículo de role confusion (Ye, Cui y Hadfield-Menell, arXiv 2603.12277), Adversa AI atribuido a su única fuente con cuatro detalles marcados «no verificada», y versiones mínimas de `onFailure: block` en los ganchos (0310 y 0312). Informe `taller/Informe_fechas_cap13_v251.md`.
- Cap. 13 (0310 y 0312): autoría y referencia del artículo de role confusion (Ye, Cui y Hadfield-Menell, arXiv 2603.12277), Adversa AI atribuido a su única fuente con cuatro detalles marcados «no verificada», y versiones mínimas de `onFailure: block` en los ganchos.
- §13.2b: NumLeak (Kotawala, arXiv 2605.30393) en la fila «Contaminación del benchmark».

**Pruebas**: ver el registro `taller/Registro_manual_v251_a_v252.md`.

## v251 (20/12/2026) — Apéndices y referencias revisados: costes, autoevaluaciones, índice, glosario, referencias y notas de campo

Revisión de contenido y fuentes de los apéndices. Detalle en `taller/Informe_revision_apendice_costes.md`, `Informe_revision_autoevaluaciones.md`, `Informe_revision_indice_glosario.md`, `Informe_revision_equivalencias_referencias.md`, `Informe_revision_referencias_tecnicas.md` e `Informe_revision_apendice_d.md`. Cifras sin fuente marcadas «orientativo, criterio del autor»; citas sin verificar marcadas «no verificada».

**Guía de costes (A.1–A.3)**
- Precios de lista releídos el 20/12/2026 (Fable 5.2, GPT-6.2 Astra y Sol, Gemini 4 Argon, DeepSeek con horas valle); calculadora A.1 con las nuevas razones 2/10 y 8/40; remisión de A.3 a §5.7c.

**Autoevaluaciones de módulo**
- Rúbrica C1.3 enlazada a §20.2; C2.3 independiente del modelo; etiqueta «★ Propuesta del autor».

**Índice de conceptos y glosario**
- Índice ampliado de 38 a 43 secciones (§2.5.3, §10.3, §10.5, §12.6, §13.13.5); ASR, Context Window, GRPO y cifras orientativas corregidos en el glosario.

**Equivalencias y referencias rápidas (Apéndice R)**
- Tres remisiones corregidas (patrón sándwich, doble vía de promoción, deriva de identidad); escalera de modelos sin ejemplos obsoletos; umbrales marcados como orientativos.

**Referencias técnicas (Apéndice C)**
- KuzuDB archivado (oct. 2025), licencia CC-BY-NC de Jina Reranker v3, ColBERTv2 (NAACL 2022), vLLM frente a FasterTransformer y Orca, SemanticSplitterNodeParser.

**Notas de campo (Apéndice D)**
- Razonamiento facturado como salida; Estonia como acuerdo sin fecha de entrada en vigor; ejemplo MTP con soporte posterior; fechas caducadas y nota de proceso retiradas.

**Pruebas**: ver el registro `taller/Registro_manual_v250_a_v251.md`.

## v250 (20/12/2026) — Caps. 20–22: adopción, ciberseguridad de LLM y sistemas multimodales revisados

Revisión de contenido y fuentes de los Caps. 20–22. Detalle en `taller/Informe_revision_cap20.md`, `Informe_revision_cap21.md` e `Informe_revision_cap22.md`. Citas sin verificar marcadas «no verificada».

**Cap. 20 (casos de adopción)**
- Frase de DocLang reescrita con aprobación del autor; tabla de tres instancias reescrita a partir del informe JATR, JAMA 2022 y Van Stijn y Wensley.

**Cap. 21 (ciberseguridad de LLM)**
- Recuadro de Shida et al. (técnicas combinadas: 14,3 % → 71,4 %, un modelo y una configuración); referencia ABJ/ReDPJ (Lin et al., arXiv:2407.16205; GPT-4o-2024-11-20, 82,1 %) en §21.1, test y glosario; la cifra de Mistral-7B se retira por no verificada.
- Objetivos de ASR marcados «criterio del autor»; JailbreakBench descrito como 100 comportamientos estandarizados y protocolo de temperatura marcado como recomendación del autor; caso Sydney como jailbreak conversacional prolongado.
- Sedes de Greshake (AISec '23) y AgentDojo marcadas «no verificada»; regla de 2 de la AEPD reformulada según la guía (pp. 41–42); paginación de la guía comprobada leyendo el PDF completo.

**Cap. 22 (sistemas multimodales)**
- Arquitectura de los VLM (proyección y concatenación frente a atención cruzada); tokens de imagen de GPT-4o: 85 en low y 765–1105 en high (calculadora, widget y §22.5); tabla de Whisper con velocidades relativas del README; Piper (GPL-3.0 desde octubre de 2025); casos ilustrativos marcados como tales; licencias de LLaVA-1.6 y Qwen2-VL-72B; precio de Veo 3.1 (fuente secundaria); reward models con fuente (arXiv 2607.11886) y latencia del encoder sin cifra no respaldada.

**Pruebas**: igual que v249; `menciones_movidas` mantiene el fallo preexistente de §2.4b.

## v249 (19/12/2026) — Caps. 17–19: roles, plan de 6 meses y portfolio revisados

Revisión de contenido y fuentes de los Caps. 17–19. Detalle en `taller/Informe_revision_cap17.md`, `Informe_revision_cap18.md` e `Informe_revision_cap19.md`.

**Cap. 17 (roles)**
- CAIRO presentado como rol propuesto (ISACA e ISSA, 2025), no como cargo existente; umbrales de tamaño de empresa, tiempos de brecha y afirmaciones de mercado marcados como criterio u observación del autor; «Urgente por AI Act» pasa a «Creciente»; comparación con el GDPR matizada.

**Cap. 18 (plan de 6 meses)**
- Navegador de semanas: referencias de capítulo corregidas (S2, S4, S11, S12, S17), modelos retirados sustituidos por la guía del Cap. 9.5, golden dataset coherente con el Mes 2.
- §18.5: 54 horas (24 semanas × 2,25 h) en lugar de 35-40; Mes 5 remite a §4.4 y §14.5; Hugging Face como Inference Providers con créditos «no verificada»; recuadro de §18.1 sin repetición.

**Cap. 19 (competencia real)**
- Casos y valores marcados como ilustrativos; afirmaciones de mercado marcadas como observación del autor; pregunta de entrevista sobre modelos de razonamiento sin depender de modelos retirados.

**Pruebas**: igual que v248; `menciones_movidas` mantiene el fallo preexistente de §2.4b.

## v248 (19/12/2026) — Caps. 14–16: revisión de contenido y de fuentes, AI Act contrastado con el texto oficial

Segunda pasada de contenido y fuentes de los Caps. 14–16. Detalle por punto en `taller/Informe_revision_cap14.md`, `Informe_revision_cap15.md` e `Informe_revision_cap16.md`. Citas sin verificar marcadas «no verificada».

**Cap. 14 (supervisión humana)**
- Desenlace del caso Uber, fuentes de MIT CISR, Kroll y Fernandes corregidas; redacción del art. 14; encabezados de §14.6/§14.7; párrafo sobre el CSE francés.
- Matiz SASE (Gartner, «NHI», 4/12/2025) trasladado a §14.5.

**Cap. 15 (MLOps para RAG)**
- Caso ancla marcado como ilustrativo y condicionado a `dimensions=1536`; embeddings versionados por nombre de modelo; esquema YAML etiquetado como ilustrativo.
- Tabla de caching actualizada con la documentación de Anthropic y OpenAI (19/12/2026); Google «no verificada»; Sonnet 5.5 según OpenRouter; fórmula TCO con 30,42 días.
- Matiz de Mooncake (610 trazas SWE-bench Pro; el escalado a 60 GPU usó datos sintéticos).

**Cap. 16 (AI Act)**
- Calendario contrastado con el Reglamento (UE) 2026/1744 y con el 2024/1689 (textos del DOUE): Anexo III desde 2/12/2027, prórroga del art. 50(2) hasta 2/12/2026, art. 101 aplicable desde 2/8/2026; escalones de sanciones (art. 99); pymes y pequeñas empresas de mediana capitalización; art. 27(4).
- Marco internacional: orden ejecutiva de EE. UU. y Reino Unido; calendario del Data Act; «proxies» como práctica recomendada del autor; correcciones del widget del test.

**Pruebas**: cifras, accesibilidad, remisiones, resultados de capítulo, cajas de caducidad, fragmentos equilibrados, completo (v189) y volátil OK; `menciones_movidas` mantiene el fallo preexistente de §2.4b.

## v247 (19/12/2026) — Caps. 10–13: segunda pasada de fuentes y revisión de contenido, citas no verificadas marcadas

Versión que agrupa los commits «wip» posteriores a v246 (Cap. 10 segunda pasada, Caps. 11, 12 y 13), sin regenerar entre ellos. Detalle en `taller/Informe_revision_cap11.md`, `…cap12.md`, `…cap13.md`.

**Cap. 10 (segunda pasada)**
- Fuentes de Tran y Kiela, Jwalapuram, Uber, Anthropic, OpenAI, Estonia y DseWiki contrastadas; lo no confirmado queda como «no verificada».

**Cap. 11**
- Hechos corregidos (edad Arcom, SREN, NHTSA, Robodebt, Arts. 43 y 50, ReDPJ, agentes arXiv:2507.06850), contradicciones internas y etiquetas de estimaciones.

**Cap. 12**
- Fuentes corregidas (Air Canada, Meta AI, ReDPJ), pseudocódigo, nueva §12.5b y fragmento 0290a; IBM de 0290 reducido a remisión a §13.14.7.

**Cap. 13**
- Correcciones de hechos (RAGAS, ROUGE-L → §3.7, JailbreakBench, Garak, Ganguli/Perez, Zhang, Rabanser, LangChain) y cifras de 0312 verificadas (0,9¹⁰ ≈ 35 %, subconjunto Genapp/IMS, fuente Microsoft).
- Caso ancla etiquetado como ilustrativo; Laboratorio de red teaming movido tras §13.13 (fragmento 0310a, id `lab-redteaming`).
- Origen de «red team» (simulaciones de la Guerra Fría, RAND, años 60) con matiz de fuentes.
- §13.9 pasa a ★ Propuesta del autor (Índice de conceptos: 38 secciones).
- Barrido de «LLM Salting» en 0275, 0279, 0389, 0398 y 0431.

## v246 (18/12/2026) — Cap. 10 (agentes) y traslados: revisión de contenido, fuentes verificadas, citas no verificadas marcadas

Versión que agrupa los commits «wip» posteriores a v245 (Caps. 8–10 y traslados), sin regenerar entre ellos.

**Cap. 10 — errores corregidos y fuentes**
- §10.3b (RLM) y §10.4 (tabla de Microsoft Agent Framework) corregidos contra las fuentes originales; §10.2 con identificadores arXiv (Kim et al., Tran y Kiela, Jwalapuram et al.).
- §10.9.8: la cita textual de Hegel (traducción con derechos) sustituida por paráfrasis; §10.10: Estonia, AISVS (Req. 9.5.6 y 9.5.8; el «Req. 10.6.1» citado no existe), Amodei y DseWiki reescritos según las fuentes.
- §10.9: Procedural Graphs («muestra», 19 victorias, 2 empates y 3 derrotas; la puerta acepta si no empeora) y Zhang et al. (conjunto de desarrollo) corregidos.
- Cifras y afirmaciones sin verificar marcadas «no verificada» (Jwalapuram, Tran y Kiela, Uber, DseWiki).
- Módulo 3: «el 70 % de este módulo» → «buena parte».

**Traslados**
- §8.8b → §10.4d (orquestación en grafo); §8.4d → §21.7b (confidencialidad de artefactos); recuadros «El negocio pregunta» e «intent-first» de §5.2 → §6.12. Se conservan los ids antiguos `s88b` y `s84d` como anclas de alias. Actualizados orden, índices, glosario, remisiones y duraciones.
- §9.7: párrafo nuevo sobre Panigrahy et al. (arXiv:2605.22883).

## v245 (18/12/2026) — Caps. 8 y 9: revisión de contenido (errores, fuentes, cifras orientativas, modelos fechados)

Versión que agrupa 20 commits «wip» sin regenerar (un solo `index.html` para los Caps. 8 y 9, por decisión del autor de no multiplicar versiones).

**Cap. 8 (B11–B13, C1)**
- §8.4c: «corpus labellisé» → «corpus etiquetado»; §8.8 etiquetas P-3 en español; §8.3 «5-7 instrucciones» marcado como heurística del autor.
- §8.7: fila «MLflow (Prompt Registry)» con nota que cita su descripción oficial (consultada el 18/12/2026).
- Nombres de modelo fechados o sustituidos por categorías (§8.2, §8.4b, §8.8); comentarios «ejemplo fechado» en los `dspy.LM(...)`.
- §8.4c: apertura nueva («interruptor de sesgo»), aprobada por el autor.

**Cap. 9 (A1–A8, B1–B11)**
- A1: ABJ y ReDPJ: el nombre y la cifra de 82,1 % no corresponden a la misma versión del artículo (arXiv:2407.16205, v7 de 24/08/2026); se retira «vector específico de modelos de razonamiento» y la «paradoja» pasa a hipótesis; pregunta 1 del checkpoint rehecha.
- A2: Deliberative Alignment: la especificación se aprende en el entrenamiento y se razona en la cadena de pensamiento, no se inyecta en el contexto (Guan et al., arXiv:2412.16339); la auditabilidad depende del acceso del proveedor.
- A3: retirado «reduce coste un 60-80 %» (sin fuente).
- A4: R1-Zero (RL sin SFT) frente a R1 (arranque en frío con SFT); GRPO viene de DeepSeekMath (2024).
- A5 (§9.10.5, ★ aprobado): cifras del LDT según la v2 (TRM 79,5 %; LDT 99,988 % en 13 min; 4 respuestas erróneas en 1,27 M; Maze-Hard 99,8 %), con los LLM de abril y de octubre de 2026.
- A6–A8: visibilidad del razonamiento por proveedor; temperatura fechada; `budget_tokens` en desuso en la API de Anthropic (pensamiento adaptativo).
- B1: retirada la sección «Moderación a nivel de token» (sin fuente); sustituida por texto con Kirk et al. (arXiv:2310.06452).
- B2–B3: RLVR atribuido a Tülu 3; «momento aha» acotado a R1-Zero y sin causalidad.
- B4: BSPO, Bayesian Reward Models e Iterated RLHF con referencias; atribución de modelos a RLHF suavizada.
- B5–B7: cifras de fine-tuning, «3-10×», latencias y «beneficios documentados» marcados como orientativos o hipótesis.
- B8–B9 (§9.9, ★ aprobado): widget sin Google Fonts externo, cifras «ilustrativas»; relación entrada/salida dependiente del proveedor; el prompt caching atenúa el término N².
- B10: guía de 9.5 y tabla de 9.1 con categorías y ejemplos fechados.
- B11 (§9.1 ARC-AGI-3, ★ aprobado): fotografía de diciembre de 2026 de la clasificación oficial y matiz a la hipótesis; el texto del autor no se reescribe.

**Pendiente tras esta versión:** B13 (verificación de cifras de 9.7b y 9.10); barrido de la atribución de ABJ en otros capítulos; glosario GRPO; C2/C3 del Cap. 8; C1–C3 del Cap. 9.

## v244 (18/12/2026) — Cap. 8, §8.4d (★ Concepto del autor, aprobado): uso de datos por el proveedor (B10)

- «puede haber quedado en los logs de entrenamiento del proveedor» → retención y posible uso para mejorar modelos «según el servicio, el plan y la configuración»; en consumo suele poder desactivarse, en planes empresariales y API suele excluirse por defecto; verificar en los términos vigentes. Sin cifras ni nombres de proveedor.

## v243 (18/12/2026) — Cap. 8, §8.9: coste del ejercicio medido (B9, cierre)

- «<$1 con gpt-4o-mini» (sin medir) → medición del autor: ejercicio 1, 14 llamadas, ~12.700 tokens, ≈0,002 USD a 0,15/0,60 USD por millón (tarifa de dic. 2026), con la salvedad de que con contextos RAG reales será mayor. Datos en `taller/datos_evaluacion/medicion_coste_ejercicio_8_9.json`.

## v242 (18/12/2026) — Cap. 8: cifras orientativas en 8.4, 8.5, 8.6 y 8.9 (B9, parcial)

- §8.4: frase bajo la tabla de métricas (coseno 0,85; 5–10 paráfrasis; N≥20; temperatura 0,2–0,3 = puntos de partida orientativos).
- §8.5: «≥20 ejemplos» → «del orden de decenas de ejemplos, orientativo».
- §8.6: canary 1–5 % / 24 h marcado como orientativo; comentario en `--min-exactitud 0.85`.
- §8.9: comentarios de orientativo en la estabilidad (0,80; 20-30 repeticiones; temp 0,3) y en `umbral_degradacion=0.05`.
- Pendiente: el coste «<$1 con gpt-4o-mini» de §8.9 se retira o sustituye cuando se mida (`taller/medir_coste_ejercicio_8_9.py`).

## v241 (18/12/2026) — Cap. 8, §8.5: ProgramOfThought eliminado en DSPy 3.5 (B8)

- `dspy.ReAct` se mantiene (DSPy 3.5, dic. 2026). `dspy.ProgramOfThought` se retira de la frase: obsoleto en 3.4 y eliminado en 3.5 según la página oficial de `dspy.RLM`, que se cita como alternativa para programas que ejecutan código (Zhang, Kraska y Khattab, 2025), sin equivalencia exacta.

## v240 (17/12/2026) — Cap. 8, §8.8: caching fechado y advertencia de compresión (B8)

- Caching: el descuento «50-90 %» pasa a «50-90 % o más según proveedor y modelo, dic. 2026», se añade que escribir en caché puede costar más que la entrada normal (Anthropic 1,25× o 2×) y se enlaza §15.4b.
- Compresión y modelos de razonamiento: se retira «más sensibles a la pérdida de contexto… degradar significativamente» (sin fuente); queda la recomendación de medir antes y después, con arXiv:2603.23527 como referencia.

## v239 (17/12/2026) — Cap. 8, §8.5: Self-ask, Reflexion y Generated Knowledge con fuente (B7)

- Self-ask (Press et al., 2022, arXiv:2210.03350), Reflexion (Shinn et al., 2023, arXiv:2303.11366) y Generated Knowledge Prompting (Liu et al., 2022, arXiv:2110.08387) llevan ahora su cita y una descripción ajustada a los resúmenes de los artículos.
- Se retiran lo no respaldado: «donde el orden no es obvio» (Self-ask), «evaluador separado… bucle interno de calidad» (Reflexion: lo propio es aprender entre intentos con memoria de reflexiones) y «mejora la precisión factual en dominios especializados» (el artículo mide sentido común).
- Pendiente en B8: la frase final sobre `dspy.ReAct` y `dspy.ProgramOfThought`.
- Registro: `taller/Registro_manual_v238_a_v239.md`.

## v238 (17/12/2026) — Cap. 8, §8.5: valor por defecto de max_tokens corregido

- La línea añadida en v237 decía que el valor por defecto de `max_tokens` en `dspy.LM` (1.000) dispara el error con modelos de razonamiento de OpenAI. Es falso en la documentación vigente: `temperature` y `max_tokens` valen `None` por defecto y con `None` no se dispara. El 1.000 procedía de una versión antigua de la firma que devolvió una búsqueda. Ahora: el error salta si se pasa una `temperature` distinta de 1 o un `max_tokens` menor de 16.000 (p. ej. el 300 del ejemplo, al cambiar a un modelo de razonamiento).
- Registro: `taller/Registro_manual_v237_a_v238.md`.

## v237 (17/12/2026) — Cap. 8, §8.5: DSPy con modelos de razonamiento (B6)

- Tabla «¿Usar DSPy?»: la fila «modelo de razonamiento nativo: ❌ Contraproducente» (sin fuente) pasa a «⚠️ Con matices». `ChainOfThought` usa el razonamiento nativo cuando existe (documentación de DSPy), así que no lo duplica; la optimización cuesta más porque cada llamada razona (Azure: los tokens de razonamiento se facturan como salida); optimizar lo que rodea al razonamiento antes que el razonamiento es criterio de diseño, no medido.
- Línea nueva bajo la tabla: `dspy.LM` lanza error de configuración con modelos de razonamiento de OpenAI si `temperature` ≠ 1 o `max_tokens` < 16.000 (el valor por defecto, 1.000, lo dispara), con fuentes y fechas.
- Registro: `taller/Registro_manual_v236_a_v237.md`.

## v236 (17/12/2026) — Cap. 8, §8.5: DSPy con fuente y optimizadores actualizados (B5)

- «DSPy (Stanford, 2023–2025)» → Khattab et al., 2023, arXiv:2310.03714 (título, autor principal y fecha de envío, 5/10/2023, comprobados en arXiv; solo el resumen).
- Lista de optimizadores actualizada con la documentación de DSPy (dic. 2026): se añade GEPA (usa el feedback en texto de la métrica); MIPROv2 pasa de «meta-optimizador con un LLM» a «propone instrucciones y optimiza los ejemplos few-shot»; se retiran «COPRO: más costoso, mejores resultados» y «el más avanzado; para producción de alto valor» (sin fuente). Nota: ninguno es el mejor en general; sin métrica con feedback, COPRO o MIPROv2 pueden rendir más que GEPA.
- «20-200 ejemplos son suficientes» → «decenas de ejemplos como punto de partida; el tamaño depende de la tarea».
- Registro: `taller/Registro_manual_v235_a_v236.md`.

## v235 (17/12/2026) — Cap. 8: HyperRAG y Empreinte (B4)

- §8.8: HyperRAG deja de ser «usado en producción por Empreinte» y pasa a «motor RAG de laboratorio del propio autor», coherente con §5.7d (corre sobre Ollama, un solo proceso y un solo usuario). «El bi-encoder que usa HyperRAG en producción» → «que usa HyperRAG».
- Las similitudes coseno de §8.8 (0,928 / 0,966 / 0,992) siguen siendo las medidas en v77 (`Registro_manual_v76_a_v77.md`). No se pudieron recalcular en esta sesión (Hugging Face bloqueado); se añade `taller/reproducir_similitudes_cache_semantica.py` para repetirlas.
- §15.4b: el título «Caso real citado, verificado antes de escribirlo» pasa a «Caso real: Empreinte» (voz de proceso que B3 no cubría).
- Registro: `taller/Registro_manual_v234_a_v235.md`.

## v234 (17/12/2026) — Cap. 8: voces de proceso retiradas (B3)

- §8.2: «Caso real, verificado en agosto de 2026» → «Caso real (agosto de 2026)»; «verificado contra la batería de tests» → «comprobado con la batería de tests».
- §8.8: el título del recuadro «Caso real citado, verificado antes de escribirlo» pasa a «Caso real: HyperRAG».
- §8.4c: el párrafo «Corrección (sep. 2026)» se integra en el texto como aviso de que 85 %, 1.000 ejemplos y 9-12 meses son umbrales orientativos del autor; sin cambio de contenido.
- Registro: `taller/Registro_manual_v233_a_v234.md`.

## v233 (17/12/2026) — Cap. 8: afirmación sin fuente sobre fallos en RAG (B2)

- Introducción del Cap. 8: «el prompt engineering mal hecho es la segunda causa principal de fallos en sistemas RAG en producción, después de los problemas de retrieval» no tenía fuente ni medición propia. Pasa a una formulación cualitativa («fuente frecuente de fallos»), con remisión a los cinco puntos de fallo de §7.1.
- Registro: `taller/Registro_manual_v232_a_v233.md`.

## v232 (17/12/2026) — Cap. 8: Chain-of-Thought con fuente y few-shot unificado (B1)

- §8.2: el Chain-of-Thought cita a Wei et al. (2022, arXiv:2201.11903) y acota la afirmación a lo que el artículo muestra (aritmética, sentido común y razonamiento simbólico, en modelos suficientemente grandes, con ejemplos que incluyen el razonamiento). Se retira «mejora significativamente la calidad», sin fuente.
- §8.2 y §8.4c: el número de ejemplos few-shot aparecía como 2-5, 2-6 y 4-6 sin distinguir. Ahora: 2-5 como punto de partida orientativo; 4-6 solo para los «ejemplos de oro» de frontera, también orientativo y a ajustar con el golden dataset.
- Registro: `taller/Registro_manual_v231_a_v232.md`.

## v231 (17/12/2026) — Cap. 8, §8.7b: cifras de Chakrabarti verificadas contra la v2

- Recuadro «Respaldo empírico externo» de §8.7b (sección ★ Propuesta del autor, aprobado por el autor): las cifras citaban la v1 (11/08/2026) del artículo arXiv:2608.11095; se verificaron leyendo los PDF completos de la v1 y la v2 (20/11/2026).
- Mejora del seguimiento de instrucciones: 23,1 % (v1) → 17,7 % a pequeña escala (v2; 11 repositorios reales, 680 pares, comentarios reconstruidos del historial, un solo paso de poda). Equivale a +6,7 puntos absolutos (37,5 % → 44,2 %, §4.4 de la v2).
- Reescrituras entre las «muertes» de instrucciones: 76,8 % → 67,2 % (84.233 de 125.270 muertes).
- Pendiente del log-hazard: −0,032 (valor puntual de la v1) → −0,043 por commit, intervalo −0,054 a −0,032 (v2).
- «Añadir cuesta O(1)» corregido: lo que cuesta O(1) es registrar el porqué; reconstruirlo después cuesta O(2^|D|). Crecimiento tras la reescritura verificado: +4,8 % por commit frente a +2,8 %.
- «La confirma» → «es coherente con ella». Se añaden los límites del alcance (mundos pequeños, una semilla) y el dato de que solo el 0,9 % de las instrucciones reales registra un motivo (los ficheros que lo hacen se reescriben un 33 % menos).
- Registro: `taller/Registro_manual_v230_a_v231.md`.

## v230 (17/12/2026) — Cap. 8: errores y contradicciones del informe de revisión

- §8.2: GBNF es «GGML BNF» (llama.cpp), no «Grammar-Based Neural Format». El ejemplo de «JSON garantizado» pasa de `json_object` (JSON mode: solo JSON válido) a `json_schema` con `strict: true` (Structured Outputs), con una frase que explica la diferencia y avisa de negativas y respuestas truncadas.
- §8.5, §8.6, §8.9 (DSPy): API actual (`dspy.LM('openai/…')`, `dspy.configure`, `super().__init__()`), `Evaluate(...).score` como porcentaje (se corrigen los formatos `:.1%`), paquete `dspy` en lugar de `dspy-ai`. §8.5 evalúa ahora sobre un conjunto de test separado (antes, el mismo de optimización). §8.6 importa `RAGModule` en lugar de usarlo sin definir. Etiqueta «Ejecutable» sustituida por «Sin ejecutar en esta edición» en §8.5, §8.6 y §8.8.
- §8.7: retirada Humanloop de la tabla (plataforma cerrada el 8/09/2025).
- §8.8: LLMLingua con la cifra de su artículo (hasta 20x con ≈ 1,5 puntos de pérdida sobre GSM8K y BBH, arXiv:2310.05736) en lugar de «80 % con 1–5 %». El código sigue sin ejecutarse; los nombres de argumento y de valor devuelto se marcan «comprueba en tu versión».
- §8.8b: tres remisiones corregidas (§10.3 trata fiabilidad, no latencia; el principio del verificador está en §12.2, no en el Cap. 7; GraphRAG está en §6.6 y §6.8–§6.10).
- §8.9: se retira la afirmación de un notebook `08_prompt_engineering.ipynb` en el repositorio (no existe; el manual no distribuye `.ipynb`).
- Objetivo del capítulo: «métricas de DSPy» → «métricas de prompt (§8.4)».
- No aplicado, a decisión del autor: A10 (el informe lo tomó por un error y no lo es), A11 (cifras de Chakrabarti en §8.7b), B1–B13 y C1–C3.

## v229 (17/12/2026) — Cap. 7: C14 y C15 del informe de revisión

- §7.3, recuadro «Matiz (2026-11)»: de ≈ 860 a ≈ 520 palabras. Se conservan la ordenación por momento (del autor), una o dos frases de cada artículo con su punto débil, las dos cifras de laboratorio y la tabla de remisiones, que pasa de 20 a 12 filas agrupadas (mismos destinos).
- «Fidelidad distribucional»: en §7.3 queda el núcleo (faithfulness no mide fidelidad estilística) y una remisión; los apartados «El índice hereda la deriva del corpus» y «El recuperador también centra» (con la corrección de MMR de v228) pasan a §20.5, en un apartado nuevo «El índice y el recuperador también centran». La frase de §20.5 que remitía a §7.3 apunta ahora al apartado siguiente.
- Lo retirado de la tabla es redacción, no contenido de fuente: no se han cambiado cifras ni citas. Las descripciones de Adaptive-RAG y CRAG se acortaron sobre los resúmenes ya leídos; sigue sin leerse ningún artículo completo.

## v228 (17/12/2026) — Cap. 7: puntos B6–B13 del informe de revisión

- §7.1 y §7.2: solapamiento unificado en 10-20 % (orientativo); el widget de 7.1 usa Hit Rate@5 y MRR (como §6.5) en lugar de Recall@5.
- §7.2: HyDE sin la explicación sin fuente («espacio de embeddings más denso»; ahora, la idea de Gao et al. 2022, arXiv:2212.10496, solo resumen leído); late chunking con su cita (Günther et al., 2024, arXiv:2409.04701); latencia de multi-query y umbral de deduplicación marcados como orientativos.
- §7.3: Self-RAG con arXiv:2310.11511 e ICLR 2024; frases de proceso retiradas («Caso real citado, verificado antes de escribirlo»); el recuperador «centra» pasa a hipótesis del autor y MMR deja de presentarse como contramedida estructural (solo reordena lo ya recuperado).
- Ejercicio renumerado 7.5; la etiqueta «Ejecutable» se sustituye por «Sin ejecutar en esta edición» con aviso de que el código usa la API anterior de RAGAS.
- No verificado: la API actual de RAGAS (solo la documentación de Context Precision); el código del ejercicio sigue sin ejecutarse. Pendientes: C14 (recuadro Adaptive-RAG/CRAG, ≈ 860 palabras) y C15 (fidelidad distribucional), que requieren elegir destino.

## v227 (17/12/2026) — Cap. 7: errores y contradicciones del informe de revisión

- §7.4: la regla de los tres umbrales de faithfulness contradecía sus cifras. Ahora: bloqueo 0.70 ≤ promedio semanal 0.75 ≤ alerta por interacción 0.80, con la razón de cada orden.
- §7.1 (Fallo 4, Prompt): el diagnóstico medía «Context Precision» como uso del contexto; pasa a Faithfulness y se aclara que Context Precision mide el orden de lo recuperado.
- §7.2 (prefixing con contexto sintético): retirados el coste «0,002 USD/chunk», los «~200 USD» y el «10-25 %» sin fuente; se citan las cifras de Anthropic (Contextual Retrieval, septiembre de 2024: −35 %, −49 %, −67 % sobre el top-20, marcadas como cifras de Anthropic); retiradas `ContextualCompressionRetriever` y `SemanticChunker` como herramientas de esta técnica.
- Cap. 7 (objetivo e introducción) y widget de 7.4: «5 pasos del Cap.6.5» → cinco puntos de fallo de §7.1 y protocolo de 15 minutos; «Árbol de decisión de 5 pasos» → «5 tipos de fallo».
- §7.4 (plantilla Meridian y árbol): reranking y reordenación por posición ya no se confunden; remisiones a §5.5b y §6.3. «Fallo Tipo 2 (Lost in the Middle)» se mantiene: coincide con el árbol de 7.4 (el informe lo había señalado por error).
- No verificado: el coste de Contextual Retrieval (no se leyó la cifra de coste en la fuente primaria; se quitó). Pendientes del informe: B6–B13 y C14–C15, a decisión del autor.

## v226 (17/12/2026) — Cap. 6: §6.13 contrastada con Daly; ejercicio a §6.14; §6.5a recortada

- **Contraste con Daly (PDF leído; informe en `taller/Contraste_6.13_Daly_2026-12-17.md`):** 6.13.3: el transcript «queda en la memoria de traza y de él se destilan hechos y episodios» (antes «entra comprimido en memoria episódica») y el prompt lo acota un presupuesto de tokens (antes «mismo tamaño en 200 turnos que en 10»). 6.13.4: quitado «al menos 2 turnos independientes» (criterio no presente en Daly); umbrales presentados como valores de partida; añadidas la deduplicación por hash + ámbito y el cálculo del estado por ámbito y tipo (`provisional` transitorio en Daly). 6.13.6: «la traza es un registro de eventos para replay».
- **6.13.4:** retirada la etiqueta «Concepto del autor» (la puerta, sus reglas y el antipatrón del `status` son de Daly); las aportaciones del autor siguen marcadas ★ en 6.13.6.
- **Paralelo ERP / historia clínica / MCAS (C18):** desarrollado solo en 6.13.6, con fuentes (Penn y Wrenn; KNKT según la prensa; Van Stijn y Wensley «cita no verificada»); en 6.12.3 queda una frase con remisión a §6.13.6. Corregida en 6.13.6 la causa de la duplicación de notas («campos estructurados…»), que no está en Penn ni en Wrenn.
- **Ejercicio (C19):** «6.x» pasa a «6.14», al final del capítulo (tras 6.13.7), con la navegación «← Anterior» al final. El ancla antigua `#s6x` se conserva.
- **§6.5a (C21):** párrafo del techo del oráculo recortado de ≈385 a ≈215 palabras, con la cifra de Calderon, la advertencia del compresor (42 puntos → 1-2 de 38) y el matiz del modo de compresión.
- **Pendiente:** C20 (dividir el capítulo) al terminar la revisión; MCAS sin informe primario; Van Stijn y Wensley.

## v225 (17/12/2026) — Cap. 6: citas y cifras contrastadas con sus fuentes (hallazgos B7–B17)

Lectura de los PDF aportados (Wrenn 2010, Steinkamp 2022, Cormack 2009, Carbonell y Goldstein 1998, Jina Reranker v3, Calderon 2026, RAPTOR, Reglamento 2024/1689, Daly 2026) y corrección de lo que no coincidía.

- **6.2 (widget léxico):** «Art. 6(2)(a)/(b)» → «Art. 6(3)(a)/(b)». El art. 6(2) no tiene letras; la excepción de «mejorar el resultado de una actividad humana previamente realizada» es el 6(3)(b) (texto oficial).
- **6.3:** Jina v3 «89 idiomas» → «93 idiomas listados (24 de entrenamiento; MIRACL con 18)»; «suele superar» sustituido por las cifras del paper (BEIR 61,85 frente a 56,51 de BGE; MIRACL 66,83 frente a 69,32); latencias de BGE marcadas orientativas.
- **6.3b:** quitado `MMRPostprocessor(threshold=0.7)` (API no verificada); λ de Carbonell y Goldstein (0,3 explorar, 0,7 centrarse); pool 3-4× como orientativo.
- **6.10b Lattice:** fuera «verificado de forma independiente en agosto de 2026» y «12 tareas BEIR» (no constan en la ficha del proyecto).
- **6.7.1 ② / 6.9 / 6.7.x:** declarado que el scoring por título+texto y el router ×3 son implementación del autor inspirada en PageIndex (que usa un LLM sobre el árbol); `max_token_num_each_node` sustituido por una indicación genérica.
- **6.6 widget:** niveles de GraphRAG corregidos (nivel 0 = comunidades raíz, las más amplias; Edge et al., C0–C3).
- **6.4:** «31 GB» con «768 dimensiones, float32»; afirmación sobre FAISS retirada (sin fuente).
- **6.6/6.7/6.9:** costes y latencia de GraphRAG marcados orientativos; umbrales de modelo unificados (≥32B recomendado, 14–32B calidad reducida, <14B insuficiente).
- **6.5:** Hit Rate@5 > 0,85 como objetivo y < 0,80 como alarma, ambos orientativos.
- **RRF (widget y ejercicio):** citada la fuente (Cormack et al., 2009; k=60 de un estudio piloto) y aclarado que no compararon con la combinación lineal; etiquetas «debería ganar» → «cabe esperar».
- **Notas de proceso fuera del texto del lector:** «Manual distingue/Manual:», 6.11.6 («no se ha podido confirmar…»), 6.11.7 (título «Memoria de relación y capa de grafo: el mismo objeto»; índice actualizado).
- **6.13.6 (con el sí del autor):** duplicación en notas clínicas con fuentes: 50,1 % en 104 M de notas de Penn Medicine (Steinkamp et al., 2022) y 54 % en notas de evolución (Wrenn et al., 2010); retirada la causa «incentivos de facturación», que no está en Penn. «Van Stijn y Wensley, 2005» marcado «cita no verificada» (el PDF tiene tres autores y bibliografía hasta 2000).
- **6.13.2 (con el sí del autor):** referencia a Jeremy Daly, «From RAG to Memory Systems» (Oracle Developers Blog, 4/06/2026), que el manual citaba tres veces sin presentar.
- **Pendiente:** cifras de MCAS (0,6°→2,5°) sin documento primario; estudio de Penn y Daly leídos; falta contrastar 6.13 con el artículo de Daly (umbrales, esquemas).

## v224 — Cap. 6: MeMo, LightRAG y GraphRAG con las cifras de sus papers; §6.10 con el contexto actual de Ollama (16/12/2026)

- **Qué es.** Aplicación de los puntos A1–A5 de `taller/Informe_revision_cap6.md`. Las cifras se contrastaron con los papers y la documentación el 16/12/2026.
- **Caja «poda + destilación + MTP».** Estaba en el fragmento `0129` tras la cabecera del Cap. 6; pasa al final de §5.7d (volátil/modelos). «Dos meses de antigüedad» pasa a «junio de 2026» y se declara sin fuente primaria enlazada.
- **§6.11.3 (MeMo).** Nombre y autores (Quek et al., arXiv 2605.15156). Barras de NarrativeQA con el Executive de cada una (Gemini-3-Flash: MeMo 53,58, RAG denso NV-Embed-V2 26,62, HippoRAG2 23,21; Qwen2.5-32B-I: 26,85, 20,59 y 21,39). Eliminados «38,52 %», «~18–22 %» y «+30 % sobre GraphRAG» (sin respaldo en el paper). Generador Qwen2.5-32B (el 14B es el MEMORY); protocolo de 3 etapas (Grounding, Entity identification, Answer seeking and synthesis; descripciones contrastadas con §4.4 del paper el 17/12/2026); GPU-h con su caso; ruido (N y 2N) y fusión de modelos en puntos. Mismo cambio en checkpoint, glosario, tablas y selector (MEMO → MeMo).
- **§6.8 (LightRAG).** Se sustituyen «+35/+37/+35 %» por las tasas de victoria del paper (Guo et al.): 61–84 % frente a un RAG simple, ≈50–54 % frente a GraphRAG en comprehensiveness. El modo `global` usa palabras clave de alto nivel, no comunidades; `mix` se declara de la implementación. Misma corrección en glosario y en la capa LightRAG del diagrama de §6.9.1.
- **§6.7.1 (GraphRAG).** «67 % vs 32 %» (era LightRAG vs NaiveRAG) pasa a 72–83 % de Edge et al. 2024.
- **§6.10.1.** Contexto por defecto de Ollama: 4.096 con <24 GiB (documentación del 16/12/2026), brecha 8×; columna de RAM recalculada como caché KV de Qwen2.5-7B (≈57 KB/token); glosario `num_ctx` actualizado.
- **Pendiente.** Puntos B6–B17 (v225) y C18–C21 del informe; la fuente de la caja de poda; la referencia de «Daly».
- **Tests.** Verdes salvo `menciones_movidas` (1 mención de §2.4b, preexistente). `test_volatil` con 17 prefijos EDITADOS nuevos; `index.f5.sha256` regenerada.

## v223 — §4.4 con referencias; HyperRAG reunido en una sola mención (16/12/2026)

- **Qué es.** §4.4: tras la comparativa de catálogos, párrafo que declara que la lista es una adaptación práctica del manual, no un estándar, y remite a las *model cards* (Mitchell et al., «Model Cards for Model Reporting», 2019, arXiv 1810.03993) y a OpenLineage (estándar abierto de linaje), ambos consultados el 16/12/2026. §5.7d y §5.7g: las tres menciones «no está implementado en HyperRAG» pasan a una sola frase en el recuadro de alcance de §5.7d, que cubre también §5.7g.
- **Decisiones del autor (16/12/2026) que no cambian el texto.** §5.2: mover las ≈ 650 palabras de cajas de contexto, al llegar a la revisión del Cap. 10 (destino por decidir). División del Cap. 5: se decide con la revisión completa. Arts. 19 y 26 del AI Act: se contrastan en la revisión del Cap. 16.
- **Tests.** Verdes salvo `menciones_movidas` (1 mención de §2.4b, preexistente). Referencia `index.f5.sha256` regenerada.

## v222 — Cap. 5: coherencia interna y notas de proceso fuera del texto; §4.7b: SQL de solo lectura (16/12/2026)

- **Qué es.** Tanda 3 del informe del Cap. 5 (partes no estructurales) y pendientes del informe del Cap. 4. Cap. 5: el objetivo «Comparar SFT, LoRA y RLHF» pasa a «SFT, LoRA y QLoRA» (RLHF no se trata en el capítulo; está en §9.6); el mapa dice «un núcleo y cuatro bloques» (no «tres niveles») y el núcleo es 5.0-5.7; §5.5b ya no dice que «lost in the middle» es inherente a la arquitectura (contradecía la nota de actualización de la misma sección) y «dos precauciones» pasa a «dos reglas». §4.7b: el código Text-to-SQL solo ejecuta una sentencia SELECT (probado con consultas válidas y con `DROP`, `DELETE` y dos sentencias; no se ejecutó con Ollama), con aviso de conexión de solo lectura en producción; «temperature=0, determinista» → «casi determinista»; el Art. 50.2 se precisa: 2 de agosto de 2026 para sistemas nuevos y hasta el 2 de diciembre de 2026 para los ya comercializados.
- **Notas de proceso trasladadas aquí desde §5.7d.** (1) «Patrón ya visto con la cuantización (§5.7c): el concepto general se cubre con un solo ejemplo canónico y las variantes concretas quedan fuera hasta que se revisan explícitamente» (criterio de alcance de la sección de variantes de inferencia especulativa). (2) Origen del recuadro de TPOT, goodput, chunked prefill y caché KV en FP8: post divulgativo sobre «Inference Engineering» (Tech with Mak); definiciones contrastadas con DistServe, Sarathi-Serve y la documentación de vLLM, leídos el 30/10/2026 con una herramienta de lectura web que resume (v141).
- **Verificación.** Art. 12 del AI Act: texto en artificialintelligenceact.eu (16/12/2026), coincide con §4.5 y §4.7b. Art. 50(2): Reglamento (UE) 2026/1744 (DOUE 24/07/2026, en vigor 27/07/2026); el plazo del 2/12/2026 para sistemas ya comercializados figura en el texto del reglamento publicado por Cuatrecasas y en dos resúmenes jurídicos; no se leyó EUR-Lex directamente (la página no se pudo cargar).
- **Pendiente de decisión del autor.** §5.2: mover ≈ 650 palabras de cajas de contexto («tres altitudes», *intent-first*); dividir o no el Cap. 5; las tres menciones a HyperRAG en §5.7d; fuente o etiqueta ★ para el catálogo de §4.4 (C6 del Cap. 4).
- **Tests.** Verdes salvo `menciones_movidas` (1 mención de §2.4b, preexistente). `test_volatil` con las ediciones declaradas; referencia `index.f5.sha256` regenerada.

## v221 — Cap. 5: fuentes cerradas y cifras sin fuente rotuladas (16/12/2026)

- **Qué es.** Tanda 2 de la revisión del Cap. 5 (`taller/Informe_revision_cap5.md`, partes B y D). Tabla de arquitecturas (§5.2b.4): GPT-2 1K (config oficial) y GPT-3 2K; Llama 3 8K (128K desde Llama 3.1); Mistral 7B 8K con ventana de 4096 (se retira «capas alternas» y «sink tokens», que el artículo no dice; la alternancia es de Gemma 2); Qwen 2/2.5 32K de serie y 128K con YaRN; vLLM «hasta 24×» frente a Hugging Face Transformers. Destilación (§5.7c): R1-Distill es ajuste supervisado sobre ≈ 800.000 muestras de R1 (no sobre distribuciones de probabilidad); Phi-3 Mini no declara teacher (datos web filtrados y sintéticos); se retiran «rinde como un 7B de 2023» y «supera a Llama 2 13B», sin fuente. §5.7.7: `DataCollatorForCompletionOnlyLM` sustituido por `completion_only_loss` / `assistant_only_loss` (documentación de TRL consultada el 16/12/2026); se retiran «el doble de veces» y «3 sesiones». Nota «Matiz (2026-12)» sobre el acuerdo Groq–Nvidia en §5.7e; «hasta 14× en TTFT» retirado. DeepSeek-V4: las cifras se atribuyen a la variante V4-Pro. §5.7f.1: el ~20:1 de Chinchilla es una referencia de cómputo óptimo, no un listón de calidad (Llama 3 8B, más de 15 billones de tokens); las analogías con fine-tuning y RAFT se rotulan como del autor.
- **Rotulado, no retirado.** Distribuciones de §5.7.3: «cifras ilustrativas, no medidas». Columna «Calidad vs bf16»: nota de que son órdenes de magnitud orientativos. «500 ejemplos», «10–1000×», «única forma fiable», cabezas de atención «especializadas»: matizados o rotulados como orientativos. Ventanas de GPT-4o, Claude 3.7 y Gemini 1.5 fechadas (2024-2025); la tabla de §5.5c.1 aclara que la memoria KV es de un modelo de 8B con GQA (128 KB/token; con MHA, 512 KB/token) y que la caché KV crece de forma lineal.
- **Verificación.** Leídos el 16/12/2026: ficha de Llama 3 y blog de Llama 3.1; `config.json` de GPT-2; artículo de Mistral 7B (tabla 1); DeepSeek-R1 (apéndice B); abstract de Phi-3; documentación de TRL; comunicado Groq–Nvidia recogido por IEEE ComSoc; abstract de DeepSeek-V4.
- **Verificado después.** GPT-3: «All models use a context window of nctx = 2048 tokens» (Brown et al., 2020, §2.1). Qwen2-7B-Instruct: 32.768 de serie y 131.072 con YaRN (`rope_scaling`, factor 4), igual que Qwen2.5; la fila «32K (128K con YaRN)» vale para ambos (solo se leyó la ficha de la variante 7B-Instruct).
- **No verificado.** «Gemma 2 alterna capas locales y globales» (ya estaba en el manual); la cifra de 20.000 M$ de Groq es de prensa. Fecha de DeepSeek-V4: la página de arXiv muestra envío el 26/04/2026 con identificador 2606.19348 (junio); se deja «abril 2026» y queda por aclarar.
- **Tests.** Verdes salvo `menciones_movidas` (1 mención de §2.4b, ya fallaba en v219). `test_volatil` con las ediciones declaradas; referencia `index.f5.sha256` regenerada.

## v220 — Cap. 5: correcciones verificadas contra fuente primaria (16/12/2026)

- **Qué es.** Primera tanda de la revisión del Cap. 5 (`taller/Informe_revision_cap5.md`, A1–A6 y erratas). Mixtral 8×7B deja de figurar con ventana deslizante (`config.json`: `sliding_window: null`, GQA, 32K). Qwen 2.5: YaRN se activa en inferencia (`rope_scaling`), no «incorporado en el preentrenamiento»; se avisa de que Qwen2.5-1M es otra línea. Outliers de cuantización: están en las activaciones, no en los pesos (Dettmers et al., 2022; cifra «hasta 20×» confirmada en el texto). LongBench v2: se cita a Bai et al. (diciembre de 2024), se distingue 50,1 % en respuesta directa de 57,7 % con razonamiento largo (o1-preview) y se avisa de que son modelos de 2024. MLA: «5–13×» sustituido por −93,3 % (≈15×) de DeepSeek-V2 frente a DeepSeek 67B, en cinco sitios y el glosario; recuadro de la caché KV corregido (K y V: 2 × n_heads × d_head). LoRA: «1–10 %» sustituido por la cifra del artículo (10.000× menos parámetros entrenables en GPT-3 175B); QLoRA: 65B en una GPU de 48 GB (no «7B–70B en 24 GB»). Temperatura 0: «siempre»/«perfecta consistencia» → «en principio»/«alta consistencia (no perfecta: ver §4.3)» en §5.4, §5.5b y en el Cap. 0 (dos fragmentos).
- **Texto reconstruido.** Dos botones del checkpoint de §5.5b tenían el atributo `onclick` roto por unas comillas escapadas (las opciones erróneas no mostraban su explicación); se han reescrito con comillas angulares y una explicación nueva, de acuerdo con el texto del capítulo. También se corrigieron barras invertidas visibles en la opción correcta, «Inclines»→«Inclinas», «Reservalo»→«Resérvalo», «en en qué», un punto y coma y «Cap. 5.1-5.7»→«§5.7».
- **Verificación.** Primarios releídos el 16/12/2026: `config.json` de Mixtral-8x7B-v0.1, ficha de Qwen2.5, texto de LLM.int8() (arXiv 2208.07339), abstracts de LongBench v2, DeepSeek-V2, QLoRA y LoRA, capítulo 2 del AI Index 2026 (recoge 57,7 % y 53,7 % citando a Bai et al.). Cálculo 1/(1−0,933) ≈ 14,9.
- **Tests.** Verdes salvo `menciones_movidas` (1 mención sin enlazar en §2.4b, ya fallaba en v219, no se ha tocado). `test_volatil`: ediciones declaradas en EDITADOS. Playwright no se ejecuta en este entorno. Referencia `index.f5.sha256` regenerada (cambio de contenido intencionado).
- **No hecho (tanda 2 y 3).** Llama 3/GPT-2, Mistral SWA, destilación, KV de §5.5c.1, Groq, TRL, DeepSeek-V4, cifras sin fuente, estructura del capítulo. Ver el informe.

## v219 — §4.3: medición propia de la estabilidad de una decisión con umbral (12/12/2026)

- **Qué es.** §4.3 añade el recuadro «Medición propia (2026-12)»: un agente que pide a un LLM la probabilidad de retraso de un envío y decide por umbral. 12 envíos inventados × 4 redacciones × 9 sesiones (432 peticiones, qwen2.5:14b con Ollama, temperatura 0, semilla fija). Entre sesiones, 42 de 48 combinaciones dieron el mismo valor; entre redacciones el rango medio fue de unos 27 puntos frente a 1,6 entre sesiones (unas 17 veces más). Incluye la tabla de un envío (75/45/80/25), la lectura, cinco recomendaciones de diseño (marcadas como criterio del autor) y los límites. §8.4 recibe una frase de remisión a §4.3.
- **Verificación.** Todas las cifras recalculadas desde `taller/datos_evaluacion/resultados_sesiones_qwen2.5_14b_prob.jsonl`. El cociente «17 veces» compara rango con rango; un primer cálculo (43 veces) comparaba un rango con una desviación típica y se descartó.
- **Qué no es.** No es un estándar ni una medición general: un modelo local, datos sintéticos, 9 sesiones en menos de una hora, sin valor de referencia. La pista sobre la petición anterior se presenta como hipótesis. Detalle y límites en `taller/Registro_manual_v218_a_v219.md`.

## v218 — Laboratorios de errores: procedencia declarada (11/12/2026)

- **Qué es.** Los seis laboratorios llevan una nota de procedencia: casos compuestos a partir de patrones de fallo conocidos, con cifras ilustrativas (no mediciones de un sistema real). La guía de lectura (§«Cómo leer los bloques») deja de llamarlos «casos reales». Se retiran las etiquetas «caso real auditado» (3-2) y «real, compuesto» (4-1). El caso 5-3 deja de nombrar un producto de tercero y su diagnóstico pasa a hipótesis; 5-2 suaviza «estadísticamente irrelevante»; 6.11-A retira el umbral «≥14B»; 2-1 y P-3 declaran sus umbrales como valores de partida. Detalle en `taller/Registro_manual_v217_a_v218.md`.

## v217 — Laboratorios de errores: correcciones técnicas de cuatro casos (11/12/2026)

- **Qué es.** Caso 3-4: «bajado de 24 h a 72 h» → «subido». Caso 3-3: el escenario pasa a ada-002 → text-embedding-3-small (misma dimensión), porque con dimensiones distintas las bases vectoriales rechazan la consulta; la prueba de sanidad pasa de un umbral fijo de coseno a comparar el recall con la línea base. Caso 2-4: se rehace el cálculo de la caché KV (128 KB por token en Llama 3.1 8B, ~16 GB por secuencia a 128K) y se retira el superlativo sin fuente; la corrección propone cuantizar la caché KV en lugar de solo los pesos. Caso 3-2: «viola el AI Act» → «dificulta cumplir los requisitos de alto riesgo (Anexo III, 5(b))». Quedan pendientes el etiquetado de procedencia de los 22 casos y la guía de lectura. Detalle en `taller/Registro_manual_v216_a_v217.md` e informe en `taller/Informe_revision_laboratorios.md`.

## v216 — Cap. 4: retoques del informe de revisión (11/12/2026)

- **Qué es.** §4.1 numera los cinco puntos de pérdida de linaje con su rol responsable orientativo (cumple el objetivo de la cabecera). §4.5: se retira «el GDPR del dato» y la logística del registro se ata al Art. 12. §4.6: nota en el widget que distingue nivel de control de categoría legal (Anexo III). §4.7: cifras y límites de Liang et al. (91 ensayos, siete detectores, 61 %), enlace a RAND y a la documentación de SynthID. §4.7b: Arts. 12 y 15(3) ajustados a su texto. §4.3: transparencia sobre la financiación de Pitenin (Norly). Caso 1-3: ada-002 descrito con MIRACL 31,4 % y la medición propia de §2.4b. Detalle en `taller/Registro_manual_v215_a_v216.md`.

## v215 — Cap. 4: correcciones tras la revisión del capítulo (11/12/2026)

- **Qué es.** §4.7b: el recuadro «caso con fecha» sobre el marcado de Claude se reescribe con el estado verificado el 11/12/2026 en la página de soporte de Anthropic (modelos anteriores ya adaptados, detección en vista previa privada, aplicación mundial); la versión de agosto afirmaba lo contrario. §4.7: se retira la cifra «300 $/año» de los certificados C2PA (sin fuente; las tarifas las fijan las CA y hay una oferta gratuita de SSL.com desde 2026). §4.3: el ejemplo inventado «GPT-4 de enero y de septiembre» se sustituye por Chen, Zaharia y Zou (arXiv:2307.09009, marzo frente a junio de 2023), y la causa del no-determinismo a temperatura 0 se corrige según He y Thinking Machines Lab (10/09/2025): falta de invarianza al tamaño del lote, no «el hardware paralelo». Detalle en `taller/Registro_manual_v214_a_v215.md` e informe en `taller/Informe_revision_cap4.md`.

## v214 — §3.1b y §3.7: calibración y faithfulness medidas (11/12/2026)

- **Qué es.** §3.1b sustituye «Qué pasa con los LLM no se trata aquí» por la medición propia con qwen2.5:7b sobre Belebele (confianza 0,99 frente a acierto 0,88–0,92; confianza verbalizada casi inútil) y añade una nota con Platt frente a isotónica según el tamaño de calibración. La nota de umbrales de §3.7 añade la medición con descomposición en afirmaciones por LLM (1,00 bloquea el 92 % pero castiga al 15 % de las buenas). Detalle en `taller/Registro_manual_v213_a_v214.md`; datos en `taller/datos_evaluacion/`.

## v213 — §2.6: por qué probar el modelo en tu idioma (10/12/2026)

- **Qué es.** Una frase en el test de 20 pares de §2.6 con las cifras de `all-MiniLM-L6-v2` (0,896 en inglés, 0,526 en español) y de un multilingüe (0,947 y 0,929), con remisión a §2.4b. No se añadió ninguna cifra de recall ni se tocó §2.2. Además, verificado el 10/12/2026 en la documentación oficial: 3072 dimensiones de Gemini Embedding y 0,02 USD por millón de tokens de `text-embedding-3-small` (§2.4b, sin cambios). Detalle en `taller/Registro_manual_v212_a_v213.md`.

## v212 — §1.5 y §2.4b: recuperación multilingüe medida con Belebele (10/12/2026)

- **Qué es.** §2.4b añade una tabla con MRR@10 de siete configuraciones en inglés, español y francés (Belebele, 900 preguntas, 488 pasajes; IC95 % por bloques) y sus límites; §1.5 añade una nota breve con la caída de `all-MiniLM-L6-v2` (0,896 en inglés, 0,526 en español, 0,630 en francés) y remite a §2.4b. Sin cambios en las filas existentes de la tabla de modelos.
- **Fuente.** `taller/datos_evaluacion/test_belebele.py` y `resultados_belebele/`; registro en `taller/Registro_evaluacion_recuperacion_chunking.md` y `taller/Indice_pruebas.md`. Detalle en `taller/Registro_manual_v211_a_v212.md`.

## v211 — §1.5: distancias con el mismo corpus en los tres idiomas (10/12/2026)

- **Qué es.** El recuadro del umbral sustituye la reserva sobre el tamaño del corpus por la medición en modo común (`test_chroma_distancias.py B --comun`): 97 % de las ajenas en inglés por encima de 1,5 (media 1,74), ninguna en español ni francés. Detalle en `taller/Registro_manual_v210_a_v211.md`.

## v210 — §1.5: distancias medidas con Chroma (09/12/2026)

- **Qué es.** El recuadro del umbral sustituye la conversión (2 × coseno) por la medición con Chroma real (`test_chroma_distancias.py`, banco B): 90 % de las ajenas en inglés por encima de 1,5 (media 1,69), ninguna en español ni francés (1,06 y 1,13). Añade el sesgo de tamaño de corpus. Detalle en `taller/Registro_manual_v209_a_v210.md`.

## v209 — §1.5: cifras del recuadro de troceo ajustadas a su registro (09/12/2026)

- **Qué es.** Verificación de §1.5 contra `taller/Registro_evaluacion_recuperacion_chunking.md`. Corregido: «preguntas con su hecho entero» → «hechos»; «mismos bancos» → banco B (el test de solape solo usó B); truncado de MiniLM en español «la mitad o más» → 74–78 %; AUC de preguntas cercanas con la precisión de que son medias; las distancias ≈ 1,7 y ≈ 1,06 se declaran como conversión (2 × coseno), no medidas con Chroma. Detalle en `taller/Registro_manual_v208_a_v209.md`.

## v208 — Cap. 3: nota de umbrales ampliada con la segunda medición (09/12/2026)

- La nota de §3.7 añade la medición en el corpus B (39 preguntas; qwen2.5:14b y llama3.1:8b). Datos y límites en `taller/Registro_evaluacion_recuperacion_chunking.md`; detalle en `taller/Registro_manual_v207_a_v208.md`.

## v207 — Cap. 3: umbral de faithfulness medido y lección con fuentes (09/12/2026)

- **Umbral de faithfulness (§3.4, §3.7, simulador).** La prueba del autor (09/12/2026; 40 preguntas, respuestas de 3-4 frases, jueces qwen2.5:7b y llama3.1:8b) mostró que 0,70 y 0,75 dejan pasar una frase sin respaldo de cada cuatro. El valor de partida pasa a «1,0 en respuestas cortas; calibrar en largas», con nota que declara que todos los umbrales de la tabla son del autor y resume el ejemplo medido y sus límites. El simulador añade el aviso ámbar «Afirmaciones sin respaldo» (0,75 ≤ f < 1) y solo da «saludable» con f = 1.
- **Lección del mundo real (§3.7).** Sustituido el caso sin fuente (40 %, tres de veinte, 15 %) por lo leído en Lin (2004), SummEval (Fabbri et al., 2021) y Palavalli, Bertsch y Gormley (2024), con sus límites y enlaces. Detalle en `taller/Registro_manual_v206_a_v207.md`.

## v190 — Refactor del sistema (08/12/2026)

- **Qué es.** El manual pasa de un único `index.html` (v189) a un sistema de fragmentos (`manual/src`) con un núcleo y 6 páginas de material volátil (ai-act, ciberseguridad-casos, herramientas, modelos, modelos-multimodales, precios-costes), y dos artefactos publicables: `dist/web/` y `dist/manual-completo.html`. El detalle por fase está en las entradas «Refactor sistema» siguientes; las decisiones, pruebas y fallos, en `taller/Registro_manual_v189_a_v190.md`.
- **Contenido.** Sin cambios editoriales salvo los textos nuevos listados en «F5 (parte 2, cierre)». v189 queda en `archivo/Comprender_la_IA_2026_v189.html`.
- **Fuente vigente.** `manual/src`. El `index.html` de la raíz sigue siendo el de v189 hasta que el autor decida qué se publica (pregunta abierta).

## Informe de densidad por capítulo (08/12/2026, sin cambio de versión)

- Nuevo `tests/densidad.py` (herramienta de análisis, no una prueba) e informe `manual/informes/densidad-capitulos.md`: frase y párrafo medios, párrafos largos, legibilidad INFLESZ, términos nuevos por 1000 palabras, tramos entre títulos, tablas/código/figuras/interactivos y un índice compuesto, por capítulo. Resultado principal: el salto entre el Módulo 1 y el Cap. 5 es de volumen (de ~3.300–10.300 a 20.900 palabras) más que de dificultad de frase. Indicadores de proxy; sin lectores ni medición de comprensión. El texto del manual no cambia.

## v206 — Cap. 3: objetivo del capítulo y pentágono como concepto del autor (09/12/2026)

- **Qué es.** Decisiones del autor sobre `taller/Informe_revision_cap3.md`: el objetivo «Configurar temperatura…» pasa a «Evaluar — Diseñarás un golden dataset y un conjunto de métricas con umbrales…» (A1); el «pentágono del modelo efectivo» se rotula como concepto del autor (estatus: marco interpretativo) en lugar de atribuirlo al «modelado de datos clásico» (B). Siguen pendientes A2 (lección del mundo real) y A3 (cifra única de faithfulness). Detalle en `taller/Registro_manual_v205_a_v206.md`.

## v205 — Cap. 3: correcciones que no requerían decisión (09/12/2026)

- **Qué es.** Primera parte de la revisión del Cap. 3 (`taller/Informe_revision_cap3.md`): simulador de métricas rotulado como ilustrativo y con diagnósticos que ya no afirman la causa; «Answer Relevance» con el nombre actual de RAGAS (*Response Relevancy*); Context Recall definido con su referencia y fila nueva de Context Precision; calibración (§3.1b) con la cita de Guo et al. (2017) y ejemplo rotulado como inventado; §3.3 con la opinión atribuida al autor y el margen de error de 50 preguntas. **Pendientes de decisión del autor:** objetivo del capítulo (A1), lección del mundo real (A2) y cifra única de faithfulness (A3). Detalle en `taller/Registro_manual_v204_a_v205.md`.

## v204 — Cap. 2: §2.4b con fuentes en text-embedding-3-small y nomic-embed-text (09/12/2026)

- **Qué es.** Cierra las dos verificaciones pendientes del Cap. 2. §2.4b: «buena calidad» (text-embedding-3-small) sustituido por lo que dice OpenAI y su precio publicado; aviso de que la ficha de nomic-embed-text-v1.5 solo indica inglés. Neo4j: la cardinalidad sigue sin poder reconfirmarse con una lectura más reciente; se cita con las dos copias que existen. Detalle en `taller/Registro_manual_v203_a_v204.md`.

## v203 — Cap. 2: corrección de la fila Neo4j y de Palantir, y §2.4b sin «Top MTEB» (09/12/2026)

- **Qué es.** Revisión de lo que la v202 dejó sin verificar. Se retira «versiones 1.0.0 a 1.2.0» (no reconfirmable: el blog de Neo4j cita los esquemas 1.0.0 y 1.1.0), se sustituye «operaciones controladas» de Palantir por la definición de su documentación y se quita «Top MTEB multilingüe» de §2.4b (sin fuente). Detalle en `taller/Registro_manual_v202_a_v203.md`.

## v202 — Cap. 2: tabla de similitudes medida, simulador rotulado y cifras sin fuente retiradas (09/12/2026)

- **Qué es.** Revisión del Cap. 2 aplicada en bloque (aprobada por el autor, 09/12/2026; propuestas A1–A7 y menores D de `taller/Informe_revision_cap2.md`). La tabla de «similitud coseno típica» de §2.3 (sin fuente) se sustituye por una tabla medida con tres modelos (09/12/2026, una ejecución, frases de ejemplo), el simulador avisa de que sus vectores son inventados y se quitan sus etiquetas fijas, el objetivo «Transformar» ya no promete un troceado que se enseña en §1.4, y se retiran o rotulan «multiplica por cinco», «tres socios externos», «sin versiones publicadas» (Neo4j), los vecinos del Projector y la afirmación sobre Copilot. Detalle en `taller/Registro_manual_v201_a_v202.md`.

## v201 — Cap. 0: subtítulo sin duración escrita a mano (09/12/2026)

- **Qué es.** El subtítulo del Cap. 0 deja de decir «— en 60 minutos» (incoherente con las ≈ 1 h 30 min que calcula el build y que ya muestra la cabecera del capítulo). No se pone otra cifra: la duración vive en `⏱ ≈ {{T_CAP0}}`, calculada por el build, para que no vuelva a desfasarse. Detalle en `taller/Registro_manual_v200_a_v201.md`.

## v200 — §8.5 y §8.9: umbral 0,85 sin calibrar y modelo pensado para inglés (09/12/2026)

- **Qué es.** Nota tras el código de §8.5 (`metric_semantica`) y de §8.9 (ejercicio 2, robustez): el umbral 0,85 es orientativo y no está calibrado; `all-MiniLM-L6-v2` está pensado sobre todo para inglés y no se ha medido su similitud entre respuestas en español. En §8.9 se avisa además de que con las respuestas simuladas del ejercicio la robustez sale 1,000 por construcción.
- **Base.** Pruebas del autor del 08/12/2026 (de recuperación, no de comparación de respuestas; solo se cita la diferencia de escalas entre idiomas). Texto nuevo en `taller/Registro_manual_v199_a_v200.md`.
- **También.** Revisión de las 16 preguntas C2 marcadas (13/14 en A y 2/2 en B parecen no respondibles; U044 no comprobable): `taller/Registro_evaluacion_recuperacion_chunking.md`.

## v199 — §1.5 y §6.x: troceo (chunking) y aviso de modelo en español (09/12/2026)

- **Qué es.** En el código de §1.5 el comentario sobre chunking («256-512 tokens con overlap del 10-15 %») se sustituye por tres líneas: no hay tamaño óptimo universal, comprobar `max_seq_length` del modelo, solape de al menos un 10 %. Nuevo párrafo bajo los avisos de §1.5 con las pruebas de troceo del autor (09/12/2026) y los límites de cada modelo. En §6.x, nota con remisión a §1.5 (el ejemplo usa `all-MiniLM-L6-v2` con consultas en español).
- **Base.** Cuatro ejecuciones del autor del 09/12/2026; resultados, correcciones y malos resultados en `taller/Registro_evaluacion_recuperacion_chunking.md`. Texto nuevo listado en `taller/Registro_manual_v198_a_v199.md`.
- **No se toca.** §8.5 y §8.9 (siguen usando `all-MiniLM-L6-v2` sin aviso; no se han leído para decidir).

## v198 — §1.5: etiqueta de verificación, aviso del umbral y del modelo de embeddings (08/12/2026)

- **Qué es.** En el ejercicio de RAG mínimo (§1.5): la etiqueta pasa de «No verificado…» a «Probado 08/12/2026 con Ollama local»; el párrafo final se sustituye por lo realmente probado (con Ollama, no con la API de OpenAI) y dos avisos: el umbral de distancia 1,5 no se traslada entre modelos e idiomas, y `all-MiniLM-L6-v2` rinde peor en español (alternativa: `multilingual-e5-small` con prefijos `query:`/`passage:`). Una línea de comentario en el código remite al aviso.
- **Base.** Pruebas del autor del 08/12/2026 con dos bancos de preguntas sintéticos; resultados y límites en `taller/Registro_evaluacion_recuperacion_chunking.md` y `taller/Registro_manual_v197_a_v198.md`.
- **Pendiente.** Diseño del test de chunking (aplazado por el autor). No se tocan §6.x, §8.5 ni §8.9, que también usan `all-MiniLM-L6-v2`.

## v197 — Código de ejemplo: saltos de línea corregidos en tres bloques (08/12/2026)

- **Qué es.** En tres bloques de código Python el texto tenía un salto de línea real dentro de una cadena (`"\n".join(...)`, `print(f"\nPregunta…")`), de modo que al copiar el código daba `SyntaxError`. Corregido en §1.5 (ejercicio RAG: 3 cadenas), en §6.x (búsqueda híbrida: 2 `print`) y en §7.x (diagnóstico RAG: 1 `print`). Ahora los tres bloques compilan. No cambia ningún otro texto.
- **Cómo se buscó.** Revisión de todos los bloques `<pre>` de `manual/src` en busca de líneas con comilla abierta sin cerrar. Se descartó el caso de §8.7b (cadena YAML entre comillas partida en dos líneas: es válida). Verificado solo que compilan; ninguno se ha ejecutado. Detalle en `taller/Registro_manual_v196_a_v197.md`.

## v196 — Cap. 1: ejercicio como §1.5, RAFT opcional, cifras y remisión corregidas (08/12/2026)

- **Qué es.** Propuestas 1–9 y 11 de `manual/informes/capitulos/cap01.md`, con la 10 en su opción A (retomar el caso ancla) y la 12 en su opción A (aviso de «no verificado»). Aprobadas por el autor.
- **Estructura.** El ejercicio práctico («1.x») pasa de después del Resultado a §1.5, entre §1.4 y §1.6b, con id `s15` y entrada en el índice. §1.8 queda marcada como profundización (oculta en modo núcleo). En modo núcleo el capítulo pasa de ≈ 6.400 a ≈ 3.400 palabras visibles. El Resultado va ahora al final y se separa de §1.8 (fragmento 0477); el pie de navegación y la cabecera del Cap. 2 quedan en el fragmento 0059.
- **Correcciones.** «+35 % recall» → «−35 % de fallos de recuperación (Anthropic, 2024)»; RAFT: el recuadro del 80/20 se reescribe según el paper (la P óptima varía entre 40 % y 100 %; arXiv 2403.10131, §4.4); «ver §2.5» → «ver §2.4b» (ahora enlazado); el enlace «1.x — Ejercicio práctico» de §1.6b apuntaba a §1.8 y ahora apunta a §1.5.
- **Cifras sin fuente.** Costes de §1.8 y §1.6b etiquetados «estimación del autor sin medición, dic. 2026». Regla de chunking unificada: 256–512 tokens, solapamiento 10–15 %.
- **Texto nuevo (a aprobar).** Dos objetivos, recuadro «Caso ancla» en §1.4, frase del Resultado, etiquetas de estimación, aviso de ejercicio no verificado, entrada «1.5» del índice.
- **Notas de proceso retiradas** (literal en `taller/Registro_manual_v195_a_v196.md`): nota de numeración de §1.6b y «Reemplaza el diagrama estático».
- **Comprobado.** Nueve pruebas y `test_completo` (1.083 ids) en verde; navegador: orden de ids, §1.6b y §1.8 ocultas en núcleo, `#s18raft-radio` reabre §1.8, sin errores de página.

## v195 — Cap. 0: remisiones, cifras de tokenización y alivio del final de §0.4 (08/12/2026)

- **Qué es.** Las siete propuestas de `manual/informes/capitulos/cap00.md`, aprobadas por el autor («haz todo»; para las cifras, opción A).
- **Remisiones.** Siete referencias sin «§0.» corregidas («ver 2.3b» → «§0.2.3b», «4.6.1» → «§0.4.6.1», etc.); retirado el paréntesis a «el ejemplo del plazo de reclamación del Módulo 0», que no existía.
- **Cifras de tokenización (opción A).** Los dos recuadros duplicados del final de §0.2.7 se funden en uno, que pasa a estar tras §0.2.3b. Se retiran «30–50 %», «triplicar», «×1,3 / ×1,6» y los dos recuentos de tokens de una fecha, sin fuente, que contradecían a §0.2.3b («el manual no fija un porcentaje»). La frase de ejemplo del laboratorio deja de decir «un 30 % mayor».
- **Alivio de §0.4.** §0.4.6.6 (abducción) y la nota de las siete pruebas de alucinación pasan a «Avanzado · Opcional» (oculto en modo núcleo). Se queda **sin marcar** la nota «deriva de identidad» de §0.4.3: el mecanismo de ocultar solo funciona por bloques de sección y habría que partir §0.4.3. La figura de 11 pasos pasa del final del capítulo al final de §0.3.
- **Avisos de adelanto.** §0.2.4 y §0.2.6 remiten al bloque opcional y a §0.1.5.
- **Objetivos.** «las tres causas» → «las causas»; retirado el objetivo duplicado.
- **Notas de proceso retiradas del texto del alumno** (el texto literal queda en `taller/Registro_manual_v194_a_v195.md`).
- **Comprobado.** Nueve pruebas y `test_completo` (1.082 ids) en verde; navegador: orden, ocultación en núcleo, `#s0466` abre el bloque, sin errores de página. v194 queda en `archivo/`.

## v194 — Capítulo 0: tokens y probabilidad antes de las redes neuronales (08/12/2026)

- **Qué es.** Propuesta 1 de `manual/informes/coherencia-dificultad.md`, por una queja de lectores («salto brusco de lo básico a las redes neuronales»). El orden del Cap. 0 pasa de 0.1 (incl. neurona, retropropagación, RNN/LSTM/GRU, Transformer y atención) → 0.2 → 0.3 a: 0.1.1–0.1.3 (primer párrafo) → **0.2 completo (tokens, probabilidad, generación)** → bloque «neurona, retropropagación, redes recurrentes» → 0.1.4 Transformer y 0.1.5 atención → 0.3.
- **Qué no cambia.** Ningún párrafo, ejemplo interactivo ni identificador (`#s013`, `#s013b`, `#s014`, `#s015`…): se movió sin reescribir. Los fragmentos 0012, 0016 y 0022 se trocearon; nuevos: 0469, 0470, 0471, 0472.
- **Texto nuevo (pendiente de aprobación del autor).** Dos rótulos `h2` («Sección 0.1 (continuación) · Cómo aprende una red neuronal — Avanzado · Opcional» y «Sección 0.1 (continuación) · Transformer y atención»), una nota «Avanzado · Opcional» y una frase de enlace antes de 0.1.4.
- **Modo núcleo.** El bloque neurona/retropropagación/RNN-LSTM-GRU queda como sección de profundización (`data-nivel="profundidad"`): se oculta en modo núcleo con el botón «Desplegar», y los enlaces a `#s013b` la reabren. Transformer y atención siguen visibles.
- **Índice general.** Las entradas del Cap. 0 en el índice (fragmento 0004) se reordenaron igual; 0.1.3b lleva «avanzado · opcional». Las páginas volátiles y el índice temático no listaban estas secciones.
- **Comprobado.** Nueve pruebas y `test_completo` (1.081 ids únicos) en verde; en el navegador: orden correcto, bloque oculto en núcleo, `#s013b` lo abre, sin errores de página, escritorio y móvil. v193 queda en `archivo/Comprender_la_IA_2026_v193.html`.

## v193 — Ritmo de lectura a 100 palabras por minuto (08/12/2026)

- **Decisión del autor (08/12/2026):** bajar `ritmo_ppm` de 150 a 100 en `manual/src/duraciones.json`, por la densidad del texto. Todo se recalcula: capítulos (Cap. 5 ≈ 3 h 30 min, Cap. 6 ≈ 3 h 40 min, Cap. 10 ≈ 4 h 05 min, Cap. 13 ≈ 3 h 45 min en el archivo completo), módulos (M1 5,5 h; M2 16,5 h; M3 9,5 h; M4 2,5 h; Módulos 1–4 ≈ 34 h) y rutas del Módulo 0: Ingeniero 18 h (6–12 semanas), Gobernanza 5 h (2–3), Arquitecto 24 h (8–16), Manager 8 h (3–5).
- **Error mío de v192, corregido.** «Gestión del tiempo» (fragmento 0009) todavía llevaba tecleadas las horas y semanas de las cuatro rutas antiguas («~8 h ≈ 3–5 semanas; ~12 h; ~20 h; ~30 h») y los «2–4 meses» de la ruta completa; no las había visto en v192, así que el manual se contradecía. Ahora usan los mismos valores calculados que las rutas del Módulo 0. También salen del build los meses de ruta completa (Módulos 1–4, 3–5 meses) y del manual íntegro (4–7 meses, +4–8 semanas de Módulos 5 y 6, como decía el texto); antes ponían «2–4» y «4–5». Se corrige además «las 4–5 meses… citadas» → «los … meses… citados» (concordancia).
- **Pruebas:** `test_cifras` vigila ahora los fragmentos 0003 y 0009 (sin horas de ruta ni «N–N meses» tecleados). v192 queda en `archivo/Comprender_la_IA_2026_v192.html`.
- **Sin validar:** 100 palabras/min es un ritmo supuesto, no medido con lectores.

## v192 — Rutas de lectura del Módulo 0 calculadas (08/12/2026)

- **Qué cambia.** Las horas y las semanas de las cuatro rutas («Ingeniero / Datos», «Gobernanza / Compliance», «Arquitecto / Producción», «Manager / Producto») salen ahora del build: suma de los tiempos de sus capítulos (método de v191) y de sus apéndices (A: 2.700 palabras, B: 2.543, medidas en v189), y semanas = horas ÷ 3 y horas ÷ 1,5, que es el calendario de 1,5–3 h/semana que el manual ya declaraba. Definición de rutas en `manual/src/duraciones.json` (`rutas`).
- **Antes → ahora.** Ingeniero 20 h (7–13 sem.) → 13,5 h (4–9); Gobernanza 12 h (4–8) → 4 h (1–3); Arquitecto 30 h (10–20) → 17,5 h (6–12); Manager 8 h (3–5) → 6 h (2–4).
- **Aviso.** Las cifras antiguas eran más altas que la suma de los tiempos de sus capítulos, incluso con los minutos declarados de v190 (9,0 h, 3,7 h, 10,4 h y 3,8 h para las cuatro rutas, sin apéndices); eran estimaciones tuyas que probablemente incluían práctica y ritmo de lector no experto. Las nuevas son solo lectura a 150 palabras/min. Si 150 es optimista, basta cambiar `ritmo_ppm` y todo se recalcula (a 100 palabras/min, p. ej., sale Gobernanza ≈ 6 h y Arquitecto ≈ 26 h). Sin medición con lectores.
- **Pruebas.** `test_cifras` falla si el fragmento 0003 vuelve a llevar horas de ruta tecleadas; `test_volatil` admite las cuatro cifras antiguas como texto sustituido a propósito. v191 queda en `archivo/Comprender_la_IA_2026_v191.html`.

## v191 — Tiempos de lectura corregidos (08/12/2026)

- **Por qué.** Varios lectores dicen que el manual es muy denso y poco gradual. Los minutos por capítulo eran estimaciones sin método y no escalaban con la longitud: los capítulos van de 1.500 a 24.400 palabras (16 veces) y los minutos declarados solo de 50 a 90. El Cap. 10 prometía 60 min para 24.412 palabras (unas 400 palabras/min, ritmo que no corresponde a texto técnico); Caps. 5, 6, 9 y 13, entre 260 y 400. Además el índice y las cabeceras discrepaban (Cap. 5: 90 en el índice, 80 en la cabecera; Cap. 1: 90 y 55).
- **Método (en `manual/src/duraciones.json`, `ritmo_ppm: 150`).** Tiempo de un capítulo = máx(minutos declarados, palabras ÷ 150). Con 150 palabras/min las ~21 h que el manual ya anunciaba para los Módulos 1–4 cuadraban con sus 189.000 palabras; lo que fallaba era el reparto entre capítulos. Los minutos declarados solo se conservan cuando son mayores (Caps. 17–19 incluyen práctica, no solo lectura). Antes de este cambio ningún tiempo bajaba; solo suben.
- **Cifras que cambian (completo):** Cap. 5: 80 → 2 h 20 min; Cap. 6: 55 → 2 h 27 min; Cap. 9: 55 → 1 h 36 min; Cap. 10: 60 → 2 h 43 min; Cap. 13: 60 → 2 h 32 min; Cap. 12: 60 → 65 min; Cap. 0: 60 → 61 min; resto sin cambio. Módulos 1–4: 20,9 h → 26,1 h (M2: 6,7 → 11,6 h; M3: 5,6 → 7,2 h; M1 y M4 sin cambio apreciable). En la página del lector el capítulo muestra su parte en el núcleo (p. ej. Cap. 5: ≈ 1 h 25 min, el resto está en `volatil/`), como ya hacía el Cap. 16.
- **Cifras tecleadas → calculadas.** Los «⏱ N minutos» de 20 cabeceras y los «· N min» del índice son ahora `{{T_CAPn}}`; los «~5 h», «~8 h», «~2 h» de los Módulos 1, 2 y 4 (índice y mapa del Módulo 0) y las «~21 horas» de «Gestión del tiempo» salen de `{{H_Mx_*}}`. Formato: múltiplos de 5 min, «2 h 20 min» desde 90 min. La prueba `test_cifras` exige ahora que ningún capítulo dure menos de lo que permiten sus palabras y que no quede un «⏱ N minutos» tecleado.
- **No se ha tocado (decisión del autor pendiente).** Las cuatro rutas de lectura del Módulo 0 («~20 h», «~12 h», «~30 h», «~8 h de lectura · N semanas») y el calendario de «Gestión del tiempo». Sumando solo capítulos con el método nuevo salen 13,1 h (Ingeniero/Datos), 3,7 h (Gobernanza), 17,0 h (Arquitecto) y 5,6 h (Manager), sin Apéndices A/B (sin palabras medidas), y no coinciden con las cifras escritas ni se pueden derivar sin fijar qué incluye cada ruta. Los Caps. 20 y 21 y los apéndices siguen sin tiempo calculado.
- **Sin cambios de texto del autor** salvo esas cifras. v190 queda en `archivo/Comprender_la_IA_2026_v190.html`.

## v190 · publicación (08/12/2026)

- El `index.html` de la raíz pasa a ser `dist/manual-completo.html` (archivo único, 1.079 ids únicos, sin enlaces rotos). Se genera con `python -I manual/dist.py --publicar`; ya no se edita a mano. Las pruebas `test_volatil` y `test_completo` comparan ahora contra `archivo/Comprender_la_IA_2026_v189.html`. Decisión del autor (08/12/2026); Firefox verificado por él.

## Refactor sistema · código en línea en móvil (08/12/2026)

- **Una regla CSS** en `manual/src/css/base.css`: `:not(pre) > code { overflow-wrap: anywhere; }`. A 320 px la página desbordaba 9 px en horizontal por un `<code>` largo; tras la regla, 0 px (a 375 px ya era 0). Medido sobre el archivo único en Chromium. No toca texto. Referencia de `test_reensamblado` regenerada (cambia el CSS).

## Refactor sistema · dos artefactos desde la misma fuente (08/12/2026)

- **`python -I manual/dist.py`** genera `dist/web/` (núcleo `index.html` + `css/` + `js/` + `volatil/*.html`, modo externo) y `dist/manual-completo.html` (un solo archivo, 3,4 MB, núcleo y material volátil **en su sitio original**, como en v189). Ambos salen de `manual/src`; `dist/` es salida generada y no se versiona (como `build/`).
- **Modo `--completo` de `build.py`:** coloca cada pieza volátil según `manual/src/completo/posiciones.json` (sustituye la remisión del núcleo con el mismo número; el Cap. 16 vuelve con su cabecera de v189, `cabecera-cap16-v189.html`; los avisos breves del núcleo se retiran porque el contenido vuelve a estar delante; los «← volver a §N» se eliminan; los enlaces `volatil/x.html#id` pasan a `#id`). La entrada del Cap. 16 en el índice recupera su título y subtítulo de v189 (`_textos` en `posiciones.json`).
- **Comprobaciones (`tests/test_completo.py`):** 1.079 ids únicos, los 1.067 de v189 presentes (12 nuevos de F4/F5), 0 anclas rotas, 0 enlaces a `volatil/`, ningún resto de `vida-enlace`/`aviso-ejemplos`. Orden de v189 conservado (0 saltos). Las 165 entradas del índice temático resuelven. `abrirDestino`: `#s161`, `#s215-caso4`, `#s215-matiz-2026-10`, `#s45`, `#s610`, `#s91` se abren y quedan visibles; sin errores JS; localStorage funciona en `file://` (Chromium). **Firefox:** probado por el autor el 08/12/2026, funciona correctamente. **No probado:** Safari. Las 9 pruebas de F5 siguen en verde sobre el artefacto web, idéntico byte a byte al build de referencia.
- **Diferencias de texto del archivo único frente a v189 (revisadas bloque a bloque, 50 frente a 60):** sellos «⚡ caduca rápido · revisión pendiente» en los `<h2>` de las piezas volátiles; etiquetas «⚡ Alta caducidad» del índice restauradas (las deduce el build); cifras de horas calculadas (`~5,5 h completo · ~4,5 h núcleo`, Cap. 16 ≈ 50 min en lugar de 60); «Cap. 16» y remisiones citadas ahora son enlaces; panel «Borrar mi progreso» (F4); fecha de edición «rev. diciembre 2026 · v189».
- **Impresión del archivo único:** núcleo y volátil se imprimen juntos (ningún `h2` volátil queda oculto en `@media print`: 0 de 39), que es lo que se pidió. Sin cambios de CSS.

## Refactor sistema · F6 (contraste de enlaces en modo oscuro) — 7 diciembre 2026

- **Un solo defecto, una sola regla** al final de `manual/src/css/base.css`: los enlaces sin clase salían en el azul por defecto del navegador sobre fondo oscuro. Afectaba al enlace «← Comprender la IA» de las páginas volátiles, a «Rabanser, Kapoor et al.» (13.16) y a «§13.11» (callout de 13.16). Contraste medido en oscuro: 8,07:1 en los tres. En claro no cambia nada (9,4 / 9,4 / 7,7).
- **Sin cambios de texto.** Solo CSS; baseline regenerado y nueve tests en verde.
- **Comprobación visual en navegador (07/12/2026)**, claro y oscuro, páginas volátiles y cajas movidas: sin errores de JavaScript, sin desbordamiento horizontal, sin enlaces internos rotos en las 6 páginas volátiles; avisos del núcleo, cajas «Resultado» enlazadas (Caps. 2, 13, 21, 22 y A.3) y barra superior legibles. Los únicos errores de consola son las fuentes de Google (sin red en el entorno de prueba).
- **Móvil e impresión (08/12/2026):** a 375 y 768 px, ni el núcleo ni las 6 páginas volátiles desbordan horizontalmente (0 elementos fuera de pantalla fuera de contenedores con scroll); cabeceras, avisos y la caja «Resultado» del Cap. 13 se leen. En impresión (A4, estilos de impresión), las 6 páginas volátiles salen sin desbordar (4 a 17 páginas cada una). No se probó la impresión del núcleo completo ni dispositivos reales.
- **Impresión del núcleo completo y perfiles de dispositivo (08/12/2026):** el núcleo imprime sin desbordar (578 páginas frente a 614 en v189; el núcleo tiene 179.510 palabras impresas, v189 191.219, y las 6 páginas volátiles suman 16.630; la suma, 196.140, supera a v189 en unas 4.900 palabras por las cabeceras y avisos de las páginas volátiles y por las cajas «Resultado» que ahora se ven, cifra no desglosada al detalle). Que no se pierda texto lo garantiza `test_volatil` (6.460 textos de v189 localizados). Perfiles de Playwright (iPhone 13, Pixel 7, iPad gen. 7, Galaxy S9+): sin desbordes salvo el Galaxy S9+ (320 px), con 9 px en el núcleo por un `<code>` ancho, **idéntico en v189** (no es de F5, sin corregir). **No son dispositivos reales:** es emulación de Chromium (tamaño, DPR y tacto), sin motores Safari ni Samsung Internet.
- **Observación, no de F5:** en móvil la barra superior fija con los enlaces de módulos ocupa en torno a un tercio de la pantalla.
- **Regresión hallada y corregida: el «Resultado de este capítulo» del Cap. 13 quedaba oculto en modo núcleo.** En v189 se veía solo porque el recuadro erróneo de 13.14.6–13.16 lo mantenía dentro de otro bloque; al arreglar el marcado quedó a continuación de una sección de profundización y el modo núcleo lo ocultaba con ella. Corrección en `js/core/57-modo-lectura.js`: un `.resultado-final` cierra el bloque ocultable. **Efecto secundario, ya presente en v189 (aprobado por el autor el 08/12/2026):** el «Resultado» del Cap. 4 también estaba oculto en modo núcleo y ahora se ve. Comprobado: con la regla, ninguna caja «Resultado» queda oculta (antes, 5 en v189 y 3 tras F5).

## Refactor sistema · F5 (parte 2, revisión de redacción del autor, 07/12/2026)

Cambios de redacción pedidos por el autor al leer los textos nuevos:

- **§22.3 (remisión):** «Lo que sigue es la lección que no caduca» → «Lo que sigue es el pipeline y sus fallos, que cambian más despacio.»
- **§4.5 (remisión):** «Calendario vigente del AI Act…» → «Calendario del AI Act…» (la página volátil dice «revisión pendiente»).
- **Cap. 16 (puente):** «porque caduca más rápido que el resto del manual» → «porque caduca rápido.»
- **Rótulos `<h2>` de continuación unificados** como «N.N (continuación) Título»: 4.5 pasa de «…(continuación)» al final a «4.5 (continuación) El AI Act y lo que implica para ti»; 22.3 recupera su título original («Audio: Whisper (STT) y TTS en producción») en lugar de la descripción que se había escrito; 9.1 recupera el guion «—» del título original del recuadro. 8.8 ya era el título original (`<strong>`, sin emoji).
- **Cap. 15:** el enlace «changelog del manual» apunta al `CHANGELOG.md` del repositorio en GitHub. El autor confirma (07/12/2026) que el repositorio es público: el lector puede abrirlo; sin cambios.
- **Meta del Cap. 16:** 18 min = 50 min declarados × (2.262 palabras del núcleo ÷ 6.115 de v189), la misma fórmula que el resto de capítulos (ritmo implícito ≈ 122 palabras/min; los capítulos van de 28 a 407). No es comparable con 200 ppm.
- **Build:** la etiqueta «⚡ Alta caducidad» del índice ignora el texto de los párrafos `vida-enlace` (una remisión que dice «caduca rápido» no es un sello). Mismo criterio en `tests/test_cifras.py`.
- **Prueba nueva `tests/test_remisiones.py`:** las 33 remisiones resuelven a id y página reales, el «§N» citado es el número del título de destino, EchoLeak, «la inyección que se copia» y la guía de la AEPD existen en `volatil/ciberseguridad-casos`, los «← volver a §N» resuelven y los rótulos tienen un único formato.
- **Texto añadido:** ninguno nuevo; solo cambia la redacción de los ya listados.

## Refactor sistema · F5 (parte 2, cierre: caja del Apéndice A, avisos y lista única de texto nuevo) — 7 diciembre 2026

- **Aviso del Cap. 9 (decisión del autor):** se quita la frase «El marco conceptual de este capítulo es estable» (era un juicio nuevo, no una descripción de lo movido) y se nombra el recuadro de ARC-AGI-3 de 9.1, que también está en `volatil/modelos`. **D.3:** aprobado tal cual. Nota: «antes de diciembre 2026» ya ha pasado; el aviso lo cubre al decir que las fechas no se han revisado.
- **Enlace «obligación del AI Act o del RGPD» (Cap. 21):** comprobado, apunta a `#s2111` (§21.11, AI Act, RGPD y CNIL; `volatil/ai-act.html#s2111`), no a §21.12. El «§21.12 (referencias)» que figura junto a él es otro enlace, el del párrafo de remisión.
- **Caps. 5, 8, 9 y 15 leídos a mano** (cajas «Resultado»): no nombran 5.7b–g, 8.8, 9.5, 9.7b, 15.4b/c ni 15.6. Sin cambios.
- **Apéndice A:** la caja «Alta caducidad — orden relativo de coste, no cifras» (texto literal, «A julio de 2026…») viaja a `volatil/precios-costes`, antes de A.2 y A.3. En el núcleo queda el aviso breve nuevo «Este apéndice se ha dividido…», con enlaces y sin fecha de verificación. La caja «Resultado de este apéndice» enlaza tres frases (A.2 ×2, A.3 ×1), sin cambiar palabras.
- **Fallo del test corregido:** `test_resultados_capitulo.py` ocultaba «precios», «lista», «latencia» y «dimensión» en su lista de palabras genéricas y por eso no marcaba el Apéndice A. Se quitaron de esa lista.

### Texto nuevo añadido en toda la F5 (lista única, para revisión del autor)

Todo lo demás es texto de v189 movido o enlazado sin cambiar palabras.

- **Rótulos `<h2>` estructurales** (repiten el título de la sección y la marcan como continuación): «4.5 El AI Act y lo que implica para ti (continuación)»; «8.8 (continuación) Caching como capa externa: proxies transparentes»; «9.1 (continuación) Concepto del autor: ARC-AGI-3…»; «22.3 (continuación) Whisper y TTS: modelos, tablas de WER, precios y proveedores». Cada uno con su «← volver a §N.N».
- **Avisos breves en el núcleo** (`.aviso-ejemplos`, sin fecha de verificación):
  - Cap. 9: «Los modelos de razonamiento evolucionan rápidamente. Los nombres de modelos concretos son ejemplos, no una lista vigente. Lo que más caduca (la guía de selección, 9.5; el cómputo en inferencia, 9.7b; y el recuadro de ARC-AGI-3 de 9.1, 9.1 (continuación)) está en volatil/modelos, donde también está el aviso de caducidad que tenía este capítulo.»
  - Cap. 15: «El MLOps para RAG evoluciona rápidamente. Comprueba el changelog del manual antes de usar en producción. Lo que más caduca de este capítulo (prompt caching y prefix caching, 15.4b y 15.4c) está en volatil/precios-costes (donde también está el aviso de caducidad que tenía este capítulo), y las herramientas del ecosistema (15.6), en volatil/herramientas.»
  - Cap. 22: «Ejemplos, no una lista vigente. Los nombres de modelos de 22.1, 22.5 y 22.8 son ejemplos, no una lista vigente. Lo que más caduca de este capítulo (modelos de visión-lenguaje, voz, imagen, vídeo, licencias y rendimiento) está en volatil/modelos-multimodales, junto con el aviso de caducidad que tenía este capítulo.»
  - Apéndice A: «Este apéndice se ha dividido. La tabla de precios (A.2) y la latencia (A.3) están en volatil/precios-costes, donde llevan el aviso de caducidad que tenía el apéndice.»
  - Apéndice D (D.3): «Este apéndice se ha dividido. D.1 (facturación de razonamiento) está en volatil/precios-costes y D.2 (identidad de agente), en volatil/herramientas, donde llevan el aviso de caducidad que tenía el apéndice. D.3 es un patrón de diseño; las fechas que cita («auditorías Q3 2026», «antes de diciembre 2026») son las de la redacción de v189 y no se han revisado.»
- **Cabecera del Cap. 16:** título «Detección técnica de proxies discriminatorios en producción» (el de 16.x), subtítulo tomado de la frase de apertura de 16.x y meta «⏱ ≈ N min de lectura, sin ejecutar el código», con N calculado al construir (hoy 18; el «≈ 11» de la entrada anterior, 2.182 palabras a 200 ppm, quedó superado por el cálculo de duraciones). Público «Ingeniería de datos y ML, arquitectos, gobernanza» en el núcleo y «Gobernanza, liderazgo, arquitectos, legal» en `ai-act`.
- **Párrafos de remisión `vida-enlace`** (33 en el núcleo, del tipo «Material volátil: §N (título), en volatil/tema.»), el puente del Cap. 16, el del Checkpoint y el párrafo de hueco de 21.11.
- **Enlaces** (sin cambiar palabras): 12 en los recuadros «Resultado» de los Caps. 2, 13, 21 y 22 y 3 en el del Apéndice A; las menciones en prosa a secciones movidas (`tests/menciones_movidas.py`).
- **Etiquetas derivadas, no tecleadas:** «⚡ Alta caducidad» del índice y las horas de lectura se calculan al construir.

## Refactor sistema · F5 (parte 2, recuadros «Resultado de este capítulo») — 7 diciembre 2026

Los recuadros «Resultado de este capítulo» resumen competencias y algunos nombran material que ahora vive en una página volátil (p. ej. Cap. 13: «el protocolo de intersección verificada», que es §13.14). Corrección **solo de enlaces**: no cambia ninguna palabra y no se reescribe ningún resumen (texto del autor).

- **Capítulos afectados:** 2 (`0070`, §2.4b), 13 (`0313`, §13.11 y §13.14), 21 (`0402`, §21.2, §21.8, §21.12) y 22 (`0417`, §22.x). 12 frases enlazadas a la página volátil donde está ahora la sección. Revisados sin hallazgos: 0, 1, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16 (su caja vive en `volatil/ai-act`), 17–20, A.3 y autoevaluación.
- **Verificado:** el texto plano de los cuatro fragmentos es idéntico al anterior; solo se añaden `<a href>`.
- **Prueba nueva `tests/test_resultados_capitulo.py`:** extrae palabras clave de los títulos de las secciones de `volatil/` y marca, en cada recuadro «Resultado…» del núcleo, las frases que las nombran sin enlace (con lista de falsos positivos revisados: la caja de §3.7 cita RAGAS, que se explica en §3.4/§3.5, no en §13.11). Sin los enlaces marca 20 frases; con ellos, 0.
- **Texto añadido en esta fase (para revisión del autor):** ninguno en este paso. Los avisos de Cap. 9 y D.3 siguen pendientes de su lectura.

## Refactor sistema · F5 (parte 2, unidades que se parten por dentro: 6.10, 9.1 y 3.4) — 7 diciembre 2026

Decisiones del autor, tomadas tras leer cada unidad (el manifiesto no traía el tramo volátil de estas tres).

- **6.10 (GraphRAG con modelos locales) entera a `volatil/modelos`:** 6.10 y 6.10.1–6.10.3 más 6.10b (embeddings estáticos, caso Lattice de agosto de 2026), con el script del estimador (`25-calc-pages.js`). El núcleo conserva el comentario de 6.11 y el separador que había al final del fragmento; el fragmento del script sale de `orden.txt` del núcleo (457 fragmentos). **Es la primera página que carga un JS de widget deducido por el build** (`js: ['25-calc-pages.js']`). Verificado: el estimador da los mismos resultados que en el núcleo en cuatro combinaciones de sliders, en claro y oscuro, sin errores JS; 123 nodos con estilos idénticos (delta −1: el `<hr>` que se queda).
- **9.1: solo el recuadro «Concepto del autor: ARC-AGI-3»** (entero, con su consejo final, su aviso «Frontera con alta caducidad» y el badge de concepto del autor) a `volatil/modelos`, bajo un `<h2>` estructural añadido «9.1 (continuación) …» con enlace «← volver a §9.1» (texto añadido, mismo recurso que en 8.8). El resto de 9.1 y su badge `2026-08` se quedan. 41 nodos del recuadro con estilos idénticos.
- **3.4: no se mueve.** El recuadro «Matiz (2026-11)» (BERTScore, METEOR, perplejidad) se marca con `data-vida` y el sello «caduca rápido · revisión pendiente». **Efecto visible:** el sello aparece en el recuadro y la etiqueta «⚡ Alta caducidad» pasa a la entrada del Cap. 3 en el TOC (se deriva de los sellos). Si no se quiere, basta quitar el sello y `data-vida` de ese recuadro.
- **Enlaces en prosa:** «6.10» en los fragmentos `0164` (6.8), `0171` (6.11), `0191` (7.3) y `0431` (glosario). `tests/menciones_movidas.py` incluye 6.10, 6.10.1–3 y 6.10b. Menciones de «ARC-AGI-3» en 20.1 (`0380`): son referencias al benchmark, no a la sección; no se tocan.
- `tema.json`, duraciones y baseline actualizados; estáticos en verde.
- **13.3 (decisión del autor, 07/12/2026): se queda entera en el núcleo, sin cambios.** El aviso «Cuando el arnés miente» (caso de 2026 de un derivado de Qwen3.6) enseña una lección conceptual estable.

## Refactor sistema · F5 (parte 2, ciberseguridad-casos: 21.2, 21.8 y 21.12) — 7 diciembre 2026

- **Movido:** 21.2 (casos reales) y 21.8 (mapa OWASP Top 10 para aplicaciones LLM, con «Y la lista para agentes» y su Matiz 2026-11) enteras, con `git mv`; 21.12 (referencias) cortada antes de «Resultado de este capítulo»: el núcleo conserva el resultado, la navegación y la cabecera del Cap. 22. 21.12 conserva `data-nivel="profundidad"`; 21.2 lleva el sello «caduca rápido · revisión pendiente». En el núcleo queda un párrafo de enlace en cada hueco del Cap. 21. Con 21.5, la página reúne ya 21.2, 21.5, 21.8 y 21.12; `tema.json` actualizado.
- **Menciones en prosa:** una sola sin enlazar («21.1–21.2», en 21.4); el patrón de `tests/menciones_movidas.py` incluye 21.2, 21.8 y 21.12. Comprobado además con una búsqueda independiente más amplia (cualquier «21.2/21.8/21.12» fuera de enlaces y etiquetas): sin resultados. Los enlaces de la tabla OWASP hacia el núcleo se reescriben a `../index.html#…` y los entrantes a `volatil/ciberseguridad-casos.html#…`.
- **Sin cajas de capítulo** en el Cap. 21 (el test de cajas pasa).
- **Comprobado:** estáticos en verde; test visual contra la construcción inmediatamente anterior: 288 nodos con estilos idénticos en claro y oscuro (deltas declarados: +24 en 21.2, porque las piezas de 21.5, que no llevan `<h2>` propio, quedan tras su `<h2>` en la página; −10 en 21.12, los nodos que se quedan en el núcleo); navegación, TOC y modo núcleo correctos; baseline regenerado.

## Refactor sistema · F5 (parte 2, tema modelos) — 7 diciembre 2026 · sexto tema con página volátil; quedan sin mover otras unidades del manifiesto

**Pendiente en el manifiesto (no tocado):** 21.2, 21.8 y 21.12, que el manifiesto propone para `ciberseguridad-casos` (hoy solo contiene 21.5), y las unidades marcadas «se parte por dentro» (p. ej. 6.10 y 9.1).

`volatil/modelos` reúne 2.4b (elegir un modelo de embedding), 5.7b (MoE), 5.7c (cuantización y destilación), 5.7d (optimización de inferencia, con la nota «Matiz (2026-10)» y las tarjetas de glosario de FlashAttention, inferencia especulativa y continuous batching), 5.7e (hardware), 5.7g (servir un modelo MoE), 9.5 (guía de selección) y 9.7b (cómputo en inferencia).

- **Enteras, con `git mv`:** 2.4b, 5.7b, 5.7c, 5.7d y 5.7e (5.7b y 5.7c dejan su `<hr>` final en el núcleo). **Cortadas en el límite exacto:** 5.7g (el núcleo conserva «Resultado de este capítulo», la navegación y la apertura del Cap. 6), 9.5 (el núcleo conserva el separador y el puente «Hasta aquí, el manual práctico») y 9.7b (el núcleo conserva el separador final). Cada pieza movida está equilibrada (el script lo exige). Solo se añaden `data-vida` y, donde el `<h2>` no tenía ya su sello con mes, el sello «caduca rápido · revisión pendiente»; se conservan `data-nivel` y el badge «★ Propuesta del autor» de 5.7b.
- **Enlaces en prosa** (se envuelven en `<a>` menciones que ya existían): §5.7b/c/d/e en los fragmentos `0031`, `0101`, `0117`, `0129`, `0146` y las cuatro entradas «→ Ver sección…» del glosario extendido (`0431`); «9.5» en el puente de `0215`; §9.7b en `0247`. `tests/menciones_movidas.py` incluye ahora 2.4b, 5.7b/c/d/e/g, 9.5 y 9.7b.
- **Caja del Cap. 9** («Capítulo de alta caducidad — Verificar antes de aplicar»): el Cap. 9 se parte, así que se aplica la regla de los Caps. 15 y 22. La caja viaja literal a la página (la primera, como las otras dos) y el núcleo recibe un **aviso nuevo (texto añadido)**: «Los modelos de razonamiento evolucionan rápidamente. El marco conceptual de este capítulo es estable; los nombres de modelos concretos son ejemplos, no una lista vigente. Lo que más caduca (la guía de selección, 9.5, y el cómputo en inferencia, 9.7b) está en volatil/modelos, donde también está el aviso de caducidad que tenía este capítulo.» Sin fecha de verificación. **Pendiente de aprobación del autor.** Primero la puse antes de 9.5; colgaba del `<h2>` de profundidad de 5.7g y el modo núcleo de la página la habría ocultado.
- **Duraciones:** lo que queda en el núcleo ya no cuelga de un `<h2>` de profundidad; sus entradas pasan a 0 y las piezas cortadas tienen entrada nueva.
- **Sin widgets que ejercitar.** El «widget» de 5.7d es su código fuente escapado dentro de un `<pre>` (con un enlace al fichero editable), no un widget vivo; el build deduce `css: [] | js: []` para esta página. El mecanismo de dependencias de widgets sí lo usa `ai-act` (`25-act16.css`, `45-act16cuerpo.js`).
- **Observación editorial (no se toca):** en el núcleo, un recuadro «Un caso real con números: poda + destilación + MTP en un solo pipeline» (2026-06, caduca rápido) queda dentro de la cabecera del Cap. 6, tras su etiqueta de capítulo; es de v189 y parece una pieza de 5.7 mal colocada.
- **Comprobado:** estáticos en verde; test visual contra la construcción inmediatamente anterior: 851 nodos con estilos idénticos en claro y oscuro (deltas declarados: los nodos que se quedan en el núcleo), sin errores JS; navegación, TOC y modo núcleo correctos; la caja del Cap. 9 visible en ambos modos; baseline regenerado.

## Refactor sistema · F5 (parte 2, tema herramientas: 13.14) — 7 diciembre 2026 · 13.14 pasa a `volatil/herramientas`; cierra el tema

Con el arreglo de marcado del Cap. 13 ya aplicado (commit propio) y la caja del Apéndice D resuelta, 13.14 entera (13.14.1–13.14.7) se mueve con `git mv`.

- **Movido:** `0311_html_s1314.html` → `volatil/herramientas/`, entre 13.11 y 15.6. Solo se añaden `data-vida="volatil"` y el sello al `<h2>`; **se conservan `data-nivel="profundidad"` y el badge «★ Propuesta del autor»**. En el núcleo queda un párrafo de enlace en el hueco.
- **Enlaces en prosa** (texto añadido solo en el marcado: se envuelven en `<a>` menciones que ya existían): los fragmentos `0116` (cabecera), `0220` (s97b), `0279` (cabecera), `0290` (s126), `0305` (s138, «ver 13.14»), `0385` (s206, «sección 13.14»), `0430` (índice de conceptos del autor, tres filas) y `0432` (tabla de equivalencias). `tests/menciones_movidas.py` incluye ahora `13.14` y `13.14.1–7`.
- **`tema.json`:** la descripción de la página nombra el protocolo de crítica multi-modelo y el caso de IBM watsonx.governance de agosto 2026 (13.14.7).
- **Comprobado:** estáticos en verde; test visual contra la construcción inmediatamente anterior (la de v189 tiene el fallo del recuadro, así que no sirve de referencia para este paso): 204 nodos con estilos idénticos en claro y oscuro, sin errores JS, 7 enlaces entrantes; navegación, TOC y modo núcleo correctos; baseline regenerado.
- **Tema `herramientas` cerrado:** 8.8 (proxies), 13.11, 13.14, 15.6 y D.2.

## Refactor sistema · F5 (parte 2, caja del Apéndice D) — 7 diciembre 2026 · la caja viaja con D.1 y D.2

Decisión del autor: la caja «Naturaleza de este apéndice» describe lo que se verificó y cada página volátil debe declararlo, así que se repite literal en las dos.

- **Movido literal (sin tocar una palabra, «Revisión programada: enero 2027» incluida):** la caja pasa a `volatil/precios-costes` (antes de D.1) y a `volatil/herramientas` (antes de D.2), como `00_caja-alta-caducidad-apd.html` en cada una. En el núcleo ya no hay caja.
- **Texto añadido (no estaba en v189):** aviso breve en la cabecera del Apéndice D del núcleo: «Este apéndice se ha dividido. D.1 … y D.2 … donde llevan el aviso de caducidad que tenía el apéndice. D.3 es un patrón de diseño; las fechas que cita («auditorías Q3 2026», «antes de diciembre 2026») son las de la redacción de v189 y no se han revisado.» Sin fecha de verificación, porque el núcleo no se ha revisado.
- **Retirado del núcleo (no movido):** la etiqueta «⚠️ Alta caducidad — revisar enero 2027» de la meta de la cabecera del Apéndice D (decía lo mismo que la caja) y la etiqueta «⚠️ Alta caducidad» de la entrada del TOC (escrita a mano en `0004`). Las páginas volátiles llevan la suya, derivada de sus sellos. La etiqueta de la cabecera se registra en `EDITADOS` de `tests/test_volatil.py` como retirada deliberada. `caducidad-pendiente.json` queda vacío.
- **D.3** no lleva caja.
- `manual/informes/f5-cajas-caducidad.md` actualizado.
- Comprobado: `test_volatil`, `test_cifras`, `menciones_movidas`, `test_reensamblado`, `test_accesibilidad`, `test_cajas_caducidad` y `test_fragmentos_equilibrados` en verde; baseline regenerado.

## Refactor sistema · F5 (arreglo de marcado, Cap. 13) — 7 diciembre 2026 · el recuadro «Resultado de este capítulo» ya no engulle 13.14.6, 13.15 y 13.16

**Es un fallo de marcado de v189, no una decisión de diseño.** En `index.html` v189 el `<div class="resultado-final">` se abría al final de 13.14 (antes del `<h3 id="s13146">`) y se cerraba en «Resultado de este capítulo», de modo que 13.14.6, 13.15 y 13.16 (335 etiquetas) quedaban dentro de un recuadro que en los demás capítulos solo contiene el h3 y un párrafo. Detectado al intentar mover 13.14 a `volatil/herramientas`.

- **Qué se cambió (un solo traslado, dos fragmentos):** la apertura `<div class="resultado-final">` pasa de `0311_html_s1314.html` (−1 línea) a `0313_html_s1316.html` (+1 línea, justo antes de `<h3>✅ Resultado de este capítulo</h3>`). No se añade ni se quita ningún `</div>`.
- **Corrección de mi diagnóstico previo:** había dicho que el `</div>` de la cabecera del Cap. 14 era sobrante. Era incorrecto: ese `</div>` cierra el `chapter-header c14` de `0313`. El fallo era una sola apertura mal colocada; por eso el arreglo mueve una apertura y no cierra ni quita otros `</div>`.
- **Ya no es byte a byte v189**, y es lo esperado. `tests/baseline/index.f5.sha256` se regenera con este commit.
- **Verificación del DOM** (`tests/verif_dom_resultado_final.py`, navegador): 4271 elementos con la misma firma y profundidad antes y después; la única diferencia son 339 elementos (13.14.6, 13.15, 13.16) que salen del recuadro; el recuadro pasa de 74 hijos / 342 descendientes a `['H3','P']` / 3. Capturas en claro y oscuro enviadas al autor.
- **Efecto visible:** el borde y el fondo de `resultado-final` rodean ahora solo «Resultado de este capítulo», como en los demás capítulos; 13.14.6, 13.15 y 13.16 se ven sin recuadro. **El autor debe mirar las capturas y la clase `resultado-final` antes de aprobar.**
- **Test nuevo:** `tests/test_fragmentos_equilibrados.py` ahora parsea con pila las páginas volátiles construidas (la anidación mal cerrada que contar no detecta) y falla si un `.resultado-final` contiene más de 40 etiquetas. Comprobado: falla con el marcado v189 original y pasa con el arreglo.
- **Informe** `manual/informes/f5-fragmentos-desequilibrados.md` (`--informe`): de los 97 fragmentos del núcleo con `<div>`/`<details>` desequilibrado, 95 son cabecera de capítulo, 2 son contenedores partidos en la frontera de fragmento y 0 quedan sin compensar. **Límite:** el balance neto no detecta el fallo de 13.14 (había un `<div>` abierto de más y un `</div>` de más); no sustituye a la revisión editorial de los recuadros.

## Refactor sistema · F5 (parte 2, tema herramientas) — 7 diciembre 2026 · quinto tema volátil; 13.14 no se mueve

`manual/tools/f5_partir_herramientas.py` crea `manual/src/volatil/herramientas/`. Al volátil: el bloque «proxies transparentes» de 8.8 (bajo un `<h2 id="s88-proxies">` estructural «8.8 (continuación) Caching como capa externa: proxies transparentes»; el laboratorio de errores del Cap. 8, que vive en el mismo fragmento, se queda), 13.11 (`data-nivel="profundidad"` y la etiqueta «★ Propuesta del autor» intactos; su separador final se queda), 15.6 hasta su separador (el «Resultado de este capítulo», la navegación y la cabecera del Cap. 16 del mismo fragmento se quedan) y D.2 (sin su separador). Núcleo: un párrafo de enlace en cada hueco.
- **13.14 (crítica multi-modelo) NO se mueve: defecto de marcado de v189, decisión del autor.** El fragmento de 13.14 abre un `<div class="resultado-final">` en 13.14.6 que no cierra; el navegador anida dentro de esa caja 13.14.6, 13.15 y 13.16 (en v189, esas tres secciones salen dentro del recuadro de «resultado»), y un `</div>` de la cabecera del Cap. 14 lo cierra. Mover 13.14 con su `<div>` abierto engulliría el resto de la página volátil; moverlo cerrado dejaría el `</div>` de la cabecera del Cap. 14 cerrando `.container` en el núcleo. No se ha tocado ningún `<div>`. Opciones: (a) corregir el marcado (cerrar el div al final de 13.14.6; 13.14.6, 13.15 y 13.16 dejan de estar dentro de la caja) y entonces mover 13.14; (b) dejarlo como está, 13.14 en el núcleo. Se deshizo el movimiento ya hecho y los tres enlaces que se habían puesto a 13.14.
- **Test nuevo** `tests/test_fragmentos_equilibrados.py`: cada fragmento de `volatil/` debe tener `<div>` y `<details>` equilibrados. Con `--lista` imprime los 97 fragmentos del núcleo de v189 desequilibrados: la mayoría son cabeceras de capítulo (abren un `<div>` que cierra el fragmento siguiente, por diseño); los demás son de v189 y no se han revisado.
- **Texto nuevo añadido (lista completa, junto a los anteriores)**: el rótulo «8.8 (continuación)…» con su enlace de vuelta; un párrafo de enlace por cada sección movida (8.8, 13.11, 15.6, D.2); el aviso del Cap. 15 pasa a decir «…está en volatil/precios-costes (donde también está el aviso de caducidad que tenía este capítulo), y las herramientas del ecosistema (15.6), en volatil/herramientas».
- **Referencias**: 5 menciones en prosa pasan a enlace (13.11 en 7.3 y 13.16, el índice de conceptos del autor, D.2 en el checklist y la nota del Apéndice D).
- **Tests**: estilos idénticos a v189 en claro y oscuro; diferencias de nodos declaradas (13.11 −1, 15.6 −18, D.2 −1: separadores, resultado del capítulo y navegación que se quedan); 0 errores JS; el modo núcleo oculta 13.11 en la página volátil; núcleo con la estructura de 13.14.6–13.16 y la cabecera del Cap. 16 intacta. Sin widgets en este tema.
- **Cajas** (`manual/informes/f5-cajas-caducidad.md`): la del Cap. 8 se queda (sigue siendo cierta); la del Apéndice D, decisión del autor (partida entre dos páginas).

## Refactor sistema · F5 (parte 2, tema precios-costes) — 7 diciembre 2026 · cuarto tema volátil, con la caja del Cap. 15

`manual/tools/f5_partir_precios.py` crea `manual/src/volatil/precios-costes/`. Al volátil: 15.4b y 15.4c (con `data-nivel="profundidad"`), A.2 (tabla de precios de lista), A.3 hasta antes de «Resultado de este apéndice» (que, con la cabecera de la Autoevaluación del mismo fragmento, se queda en el núcleo), D.1 sin su separador final, y la **caja «Contenido de alta caducidad» del Cap. 15, literal** («Última verificación: junio 2026» intacto). A.1 (fórmula y calculadora) y A.2b se quedan en el núcleo. A.2 y A.3 reciben `id` (`a2-precios`, `a3-latencia`): en v189 no tenían.
- **Texto nuevo añadido (lista completa, junto a los ya anotados)**: un párrafo de enlace por cada sección movida (15.4b, 15.4c, A.2, A.3, D.1) y un aviso nuevo en el núcleo del Cap. 15, sin fecha de verificación: «El MLOps para RAG evoluciona rápidamente. Comprueba el changelog del manual antes de usar en producción. Lo que más caduca de este capítulo (prompt caching y prefix caching, 15.4b y 15.4c) está en volatil/precios-costes, junto con el aviso de caducidad que tenía este capítulo.» Las dos primeras frases son las de la caja original; **al mover 15.6 a `herramientas` hay que actualizar la tercera**.
- **TOC**: el Cap. 15 deja de llevar «⚡ Alta caducidad» (su región del núcleo ya no tiene sellos; sale de `caducidad-pendiente.json`). Queda solo `apendice-notas-campo`.
- **Test de cajas**: con el Cap. 15 partido, `test_cajas_caducidad.py` habría fallado de haberse quedado la caja; ahora pasa. **Apéndice A**: su caja («Alta caducidad — orden relativo de coste, no cifras») se queda en el núcleo; no describe lo movido (A.2, A.3), pero es una decisión del autor (ver `manual/informes/f5-cajas-caducidad.md`).
- **Referencias**: 8 menciones en prosa a §15.4c, Apéndice A.2 y D.1 pasan a enlace (5.7d, 5.7g, 22.1, checklist y nota del Apéndice D); `tests/menciones_movidas.py` cubre 15.4b/c, A.2, A.3, D.1 y ya no cuenta el texto de los SVG.
- **Tests**: `test_volatil_visual.py` busca por texto el `<h2>` de v189 cuando la sección no tenía `id`, y admite `id:delta~w` (ancho no comparado). Estilos idénticos en claro y oscuro, 0 errores JS; A.3 −3 nodos (el «Resultado» queda en el núcleo). Excepción declarada: **D.1 mide 1280 px en v189 y 844 px en la página volátil**: en v189 el Apéndice D cuelga de un `.page` sin el ancho máximo del resto del manual (D.2 y siguientes lo conservan en el núcleo). Pendiente de autor: si D debe tener el mismo ancho que el resto.
- **Sin widget** en este tema (el de A.1 se queda en el núcleo). **Pendiente**: marcar con `data-vida` los tramos con precios y modelos con fecha de A.1 (decisión del manifiesto: marcar, no mover).

## Refactor sistema · F5 (parte 2, caja de caducidad del Cap. 22) — 7 diciembre 2026 · una caja describe lo que se verificó

- **Caja del Cap. 22 → página volátil, literal** (`modelos-multimodales/00_caja-alta-caducidad.html`; «octubre de 2026 (v159)» intacto: describe lo verificado y eso está allí). Una caja de «alta caducidad con fuentes primarias» sobre secciones que ya no contienen esas fuentes daría una falsa sensación de revisión.
- **Texto nuevo añadido en el núcleo del Cap. 22 (lista completa, junto al `<h2>` de 4.5 y los párrafos de enlace)**: un aviso breve, sin fecha de verificación («Ejemplos, no una lista vigente. Los nombres de modelos de 22.1, 22.5 y 22.8 son ejemplos, no una lista vigente. Lo que más caduca… está en volatil/modelos-multimodales, junto con el aviso de caducidad que tenía este capítulo»). Se apoya en la última frase de la caja original, que sigue siendo cierta para lo que queda.
- **Etiqueta «⚡ Alta caducidad»**: fuera de la entrada del Cap. 22 del TOC (el id sale de `caducidad-pendiente.json`; ya no hay sellos en su región). Las páginas volátiles la llevan en el título, derivada de los sellos `caduca rápido` que contienen (no escrita a mano).
- **Corrección de un defecto mío anterior**: la línea de meta de las páginas volátiles (⏱, público, prerrequisito) salía en blanco sobre fondo claro (heredaba el estilo de la cabecera morada de capítulo); ahora usa el color apagado del tema. Afectaba también a `ai-act`.
- **Revisión de todas las cajas** (`manual/informes/f5-cajas-caducidad.md`): hay tres de capítulo con la redacción «Contenido de alta caducidad» (Caps. 15, 16, 22; la del 16 ya viajó) y otras cinco con otra forma (Cap. 9, Apéndice A, Apéndice D, aviso del Cap. 8 y de 10.6). El Cap. 15 **no** tiene aún nada movido (15.4b, 15.4c y 15.6 siguen en el núcleo), así que su caja es hoy cierta; se trata cuando se muevan.
- **Test nuevo** `tests/test_cajas_caducidad.py`: falla si una caja de capítulo queda en el núcleo de un capítulo con secciones ya movidas. Hoy 0; fallará con el Cap. 15 en cuanto se mueva cualquiera de sus secciones, a propósito.

## Refactor sistema · F5 (parte 2, tema modelos-multimodales) — 7 diciembre 2026 · tercer tema volátil (sin widget; con tablas)

`manual/tools/f5_partir_multimodales.py` crea `manual/src/volatil/modelos-multimodales/`. Al volátil, con `git mv` y sin tocar el texto: 22.2, 22.4, 22.6 y 22.7 enteras; 22.3 salvo la «Lección del mundo real» (Whisper, tabla de WER, TTS, precios y tabla de elección: 22.3.1 y 22.3.2 bajo un `<h2 id="mm3-detalle">` estructural «22.3 (continuación)…»); 22.10 con su plegable. Núcleo: 22.1, 22.5, 22.8, 22.9, la lección de 22.3 (con su `<h2 id="mm3">`), el cierre del capítulo y la cabecera del Apéndice A. Sellos: `caduca rápido · revisión pendiente` (22.6 conserva el suyo, 2026-08); 22.10 conserva `data-nivel="profundidad"`.
- **Trampa encontrada**: el `<details>` plegable de 22.10 se abría al final del fragmento de 22.9 y se cerraba dentro del fragmento de 22.10, que además contiene el cierre del capítulo y la cabecera del Apéndice A. Se parte en el `</details>`; la apertura (`<details>` + `<summary>`, 2 líneas) viaja a la página volátil. Comprobado: el cierre del capítulo y el Apéndice A no quedan dentro de ningún `<details>`.
- **Texto nuevo añadido (lista completa)**: el rótulo «22.3 (continuación) Whisper y TTS: modelos, tablas de WER, precios y proveedores» y su enlace de vuelta; un párrafo de enlace por cada sección movida en su sitio del núcleo (22.2, 22.4, 22.6, 22.7, 22.10) y otro encima de la lección de 22.3.
- **Referencias**: 7 menciones en prosa pasan a enlace (§22.2.1 en 7.3, §22.10 en 10.4c, 22.4.2 en 22.5 y dos en el glosario); `tests/menciones_movidas.py` cubre ahora 22.x. El índice temático lleva «Whisper» y «TTS» a 22.3.1 y 22.3.2 (antes a `#mm3`, que ahora solo guarda la lección).
- **Duraciones**: 22.3 y 22.10 nuevas piezas en `duraciones.json`; la página dice ≈ 51 min (declarados 80 × palabras ÷ palabras de v189); Cap. 22 en el núcleo ≈ 31 min.
- **Tests**: `test_volatil_visual.py` admite `id:delta` (diferencia de nodos declarada nuevo − original): 22.3.1 y 22.3.2 −6 (la lección queda en el núcleo), 22.7 +41 (su recorrido de hermanos llega al plegable de 22.10); estilos calculados idénticos en claro y oscuro, 0 errores JS. `test_volatil_nav.py`: el modo núcleo oculta 22.10 en la página volátil; 17 entradas del TOC y el índice llegan al archivo correcto.
- **No probado en este tema**: dependencias de widget. El único widget del Cap. 22 (costes de tokens visuales, en 22.1) se queda en el núcleo; el mecanismo de CSS/JS por widget ya funciona en `ai-act` (16.6b). Los fragmentos de este tema no llevan `onclick` ni scripts.
- **Pendiente de autor**: el aviso «Contenido de alta caducidad» (la caja de la cabecera del Cap. 22, «última revisión octubre de 2026 (v159)») y la etiqueta del TOC siguen en el núcleo (`caducidad-pendiente.json`) aunque la mayor parte de lo que caducaba haya salido; decidir si se reescribe, se mueve a la página volátil o se queda. Los dos «Matiz (2026-10)» de 22.3.1 viajan con su sección.

## Refactor sistema · F5 (parte 2, ai-act: cifras de tiempo y etiquetas derivadas) — 7 diciembre 2026 · el build calcula horas y «⚡ Alta caducidad»

- **Regla general**: la meta de una unidad (duración, público, prerrequisito, etiqueta de caducidad) es propiedad de lo que contiene; si la unidad se parte, se recalcula para cada mitad. Cap. 16 (núcleo): «⚡ Alta caducidad» fuera del TOC; público «Ingeniería de datos y ML, arquitectos, gobernanza» (16.x pide Python/Pydantic/logging, un LLM local, conceptos de proxy y correlación y negociar con negocio). La página volátil `ai-act` conserva la etiqueta y recibe «Gobernanza, liderazgo, arquitectos, legal».
- **Etiqueta derivada** (`build.py`, `toc_etiquetas`): una entrada de capítulo del TOC lleva «⚡ Alta caducidad» si su región del núcleo contiene sellos `caduca rápido`. Excepción transitoria: `manual/src/caducidad-pendiente.json` (cap15, cap22, apéndice de notas de campo) conserva la etiqueta manual hasta que se mueva y selle su contenido volátil.
- **Horas del Módulo 3 calculadas, no tecleadas.** Método hallado en el propio manual: total de módulo = suma de los minutos declarados en las cabeceras de capítulo (estimaciones del autor; sin Checkpoint, Entregable ni laboratorios), redondeada. Nuevo: minutos del capítulo en el núcleo = declarados × (palabras del núcleo ÷ palabras de v189); «modo núcleo» = lo mismo sin los fragmentos `profundidad`. Declarados en `manual/src/duraciones.json`. Resultado (min, completo / núcleo / modo núcleo): M1 280/276/255 · M2 400/400/288 · **M3 335/303/182** · M4 160/160/160. El Módulo 3 muestra «~5,5 h completo · ~5 h núcleo · ~3 h en modo núcleo» (antes «~6 h» en cabecera y «~7 h» en TOC y mapa). Cap. 16 (núcleo) ≈ 18 min; la página `ai-act` ≈ 36 min. Verificado en navegador: palabras visibles por capítulo en modo núcleo frente al cálculo, dentro de ±10 % (Cap. 16 +32 % por contar el Checkpoint, que el cálculo excluye).
- **Informe** `manual/informes/f5-cifras-de-tiempo.md`: método, tablas e inventario de 62 cifras tecleadas. Incoherencias que quedan **para el autor**: minutos del TOC ≠ minutos de cabecera (Cap. 11: 50/55; Cap. 16: 60/50); mapa del M2 «~8 h» frente a 6,7 h; M4 «~3 h / ~2 h» frente a 2,7 h; «núcleo obligatorio ~21 horas» frente a 19,0 h calculadas; los perfiles de ruta (~8/12/20/30 h) usan «lectura activa con práctica» y no se pueden derivar sin un factor de práctica declarado. Solo se han sustituido las cifras del Módulo 3.
- **Pendiente editorial (no F5)**: mover 16.x a otro capítulo (13 o 14). Arrastra: versión mayor del núcleo por el renumerado; menciones en prosa a «Cap. 16» y «16.x»; Checkpoint y Entregable del Módulo 3; INDEX y TOC; y el título, la meta y la duración rehechos hoy.
- Tests: `tests/test_cifras.py` (nuevo). `index.f5.sha256` actualizado.

## Refactor sistema · F5 (parte 2, ai-act: ajustes del autor) — 7 diciembre 2026 · cabecera del Cap. 16, huecos y menciones en prosa

- **Cabecera del Cap. 16** (`f5_cap16_cabecera.py`): título «Detección técnica de proxies discriminatorios en producción» (el de 16.x), subtítulo tomado de la propia frase de apertura de 16.x, y meta «⏱ ≈ 11 min de lectura, sin ejecutar el código». **Criterio de la duración**: 2.182 palabras de 16.x (1.787 de prosa + 395 de código) a 200 ppm. El manual **no documenta un método** para las duraciones de sus cabeceras (las 20 cabeceras con minutos implican entre 28 y 418 palabras por minuto, según el reparto de palabras por capítulo del manifiesto), así que esta cifra es la única de la cabecera con criterio reproducible; el resto no se ha tocado. Los 50 minutos anteriores medían el capítulo con el AI Act dentro.
- **Prerrequisito «Cap. 11»: se deja y se anota.** 16.x cita explícitamente el Cap. 14 (rubber-stamping) y el Cap. 15 (enlace de navegación) y nunca el Cap. 11; pero una cita no es un prerrequisito y no hay criterio para decidirlo. Pendiente de autor.
- **Enlaces desde el núcleo**: TOC y tabla de consulta con el nuevo título; puente de entrada al capítulo; Checkpoint del Módulo 3 (Escenario 3 y prerrequisito del Entregable llevan una frase y un enlace al material volátil); hueco de 21.11 en el Cap. 21 (un párrafo con enlace donde estaba la sección); 16.x recibe `id="s16x"` para poder enlazarla.
- **Menciones en prosa** (`tests/menciones_movidas.py`, nuevo): busca «§16.2», «16.6b», «21.11», «R.4», «Cap. 16», «Cap. 16.3» fuera de los enlaces. Había 30; 27 pasan a enlace (`f5_enlazar_menciones.py`, solo envuelve el texto existente), 1 es un falso positivo («16.7M pesos») y 2 son el rango «Caps. 11–16», que sigue siendo válido. El test queda en 0 y falla si reaparece alguna.
- **Texto nuevo añadido en esta fase (lista completa)**: el rótulo `<h2>` «4.5 El AI Act y lo que implica para ti (continuación)» (repite el título de §4.5; sin afirmaciones nuevas; lleva el sello 2026-08 que ya tenía el bloque); el subtítulo y la meta del Cap. 16; las frases de enlace de los párrafos `vida-enlace`, del puente del Cap. 16 y del Checkpoint; el párrafo de hueco de 21.11.
- **Pendiente de autor**: el aviso «⚡ Alta caducidad» del TOC para el Cap. 16 y el público de la meta («Gobernanza, liderazgo, arquitectos, legal») describen el capítulo antiguo; los totales de módulo («~6 horas» del Módulo 3) suman capítulos enteros y no se han recalculado. A largo plazo, un capítulo con una sola sección (16.x) pide moverla a otro (¿13 o 14?): renumera, es fase editorial, no F5.

## Refactor sistema · F5 (parte 2, tema ai-act) — 7 diciembre 2026 · segundo tema volátil, con widget

`manual/tools/f5_partir_aiact.py` mueve a `manual/src/volatil/ai-act/` (git mv, historial conservado) 16.1–16.7 (con el widget del clasificador y su CSS/JS), 21.11 y R.4 enteros, el calendario del Digital Omnibus de §4.5 y el cuerpo de la cabecera del Cap. 16. Núcleo: la introducción de §4.5 y el esqueleto de la cabecera del Cap. 16 (título, subtítulo, meta; el `#cap16` sigue existiendo), con enlaces al volátil. Sellos: los que ya tenían (§4.5, 16.1, 16.6) se conservan; el resto `caduca rápido · revisión pendiente`.

Build (`manual/build.py`, reescrito): **reescribe los enlaces entre archivos** (`#id` en los fragmentos; el build resuelve a `volatil/tema.html#id`, `../index.html#id` u `otro.html#id`, también en el índice temático y el TOC), **deduce dependencias** de cada página volátil (CSS de widgets por ids presentes, funciones de `onclick` que ningún script de la página define → error) y añade la infraestructura mínima (barra superior, tema, modo núcleo/completo, `abrirDestino`).

Tests nuevos: `test_volatil.py` generalizado (enlaces entre archivos, ids únicos, ningún texto de v189 perdido: 6.460 comprobados), `test_volatil_visual.py` (estilos calculados de las 10 unidades iguales a v189 en claro y oscuro, widget con 0 errores JS) y `test_volatil_nav.py` (modo núcleo oculta las secciones de profundidad en la página volátil, 12 entradas del TOC y el índice temático llegan al archivo correcto, el hash abre la sección oculta). Línea base `index.f5.sha256` actualizada. Decisiones para el autor: el título «AI Act en la práctica» y la meta «50 minutos / Prerrequisito Cap. 11» quedan en el esqueleto del Cap. 16 del núcleo; el calendario de §4.5 lleva un `<h2>` nuevo («4.5 (continuación)…») para no dejar un `<h3>` suelto en la página.

## Refactor sistema · F5 (parte 2, prueba con 21.5) — 7 diciembre 2026 · primera partición real núcleo / volátil

§21.5 partida con `manual/tools/f5_partir_215.py` (bytes movidos, no reescritos). Núcleo: tríada letal, tabla de canales y el recuadro «Por qué el clasificador no basta» (la «Lección de diseño», opción A del autor, sin su línea de fuente), con enlaces al volátil. Volátil: `manual/src/volatil/ciberseguridad-casos/` (Caso 4 EchoLeak con la fuente del CVE, Matiz 2026-10, Matiz 2026-11), cada bloque con `id`, `data-vida="volatil"`, sello `caduca rápido · revisión pendiente` y enlace de vuelta. El build genera `volatil/ciberseguridad-casos.html` (revisión «pendiente de verificar» dentro de la página, no en el nombre). Nuevo `tests/baseline/index.f5.sha256` (el reensamblado cambia a propósito), `tests/test_volatil.py` (enlaces cruzados, texto movido íntegro, data-vida con id y sello) y `tests/test_volatil_visual.py` (estilos calculados idénticos a v189, claro y oscuro; 0 errores de JS). Pendiente de esta pieza: el índice temático (JS 53), el TOC y `abrirDestino` (JS 55) aún no conocen los destinos movidos; el modo núcleo no se ha medido.

## Refactor sistema · F5 (parte 1c) — 7 diciembre 2026 · lectura completa y veredictos (sin mover ni marcar nada)

Leídas completas 21.4, 21.5, 21.6, 22.3, 8.8, 5.7f, A.1 y 16.x. Veredictos: 21.4 y 21.6 núcleo; 21.5 se parte (Caso 4 EchoLeak y dos «Matiz» fechados al volátil); 22.3 casi todo volátil, salvo la «Lección del mundo real»; 22.10 volátil con `data-nivel="profundidad"`; 8.8 núcleo con solo el bloque de proxies transparentes al volátil (el caching de prefijo ya está en 15.4b/c: enlace, no copia); 5.7f pasa a núcleo; A.1 núcleo con `data-vida` en los tramos con precios; 16.x núcleo (arrastra el «Laboratorio de errores — Módulo 3», a separar al mover). Sellos nuevos solo en lo que se mueve, con `caduca rápido · revisión pendiente` (sin mes inventado). Manifiesto: núcleo 254 · volátil 36 · se parte 8. Decisión del autor (opción A): la «Lección de diseño» del Caso 4 de 21.5 se queda en núcleo; su fuente va al volátil. Siguiente: aprobación del autor antes de marcar `data-vida` y mover fragmentos.

## Refactor sistema · F5 (parte 1b) — 7 diciembre 2026 · manifiesto con las decisiones del autor (sin mover nada)

El manifiesto aplica el encargo v2 y las respuestas del autor: «Módulos 0–5» = capítulos 0–20 menos lo volátil; Cap. 21/22 partidos según el reparto; 4.5 se parte por dentro; el Checkpoint del Módulo 3 pasa a núcleo fuera del Cap. 16; A.1 a núcleo; 3.5, 5.5 y 15.3 se quedan en núcleo con `data-vida`; los pares duplicados solo se enlazan; archivos de `volatil/` por tema (la fecha va dentro, no en el nombre). Resultado: núcleo 255 unidades (212.586 palabras ≈ 17,7 h), volátil 37 (30.562), se parten 6 (4.175). Listados en el informe: lecturas pendientes, sellos que habría que añadir (cambio de contenido, requiere aprobación) y destino sugerido por tema. No se ha movido ningún fragmento.

## Refactor sistema · F5 (parte 1) — 7 diciembre 2026 · manifiesto de partición (sin mover nada)

`manual/tools/manifiesto.py` (solo lectura) genera `manual/informes/f5-manifiesto.md` y `.json`: 298 unidades (h1/h2 + sus `<style>`/`<script>`), clasificadas como núcleo 254 / volátil 37 / se parte por dentro 7 a partir de la propuesta de partida del encargo y de los sellos «caduca rápido» (solo 14 de las 37 volátiles tienen el sello; 23 vienen de la lista del encargo). Incluye avisos, pares duplicados del encargo con sus palabras, menciones del AI Act y los bloques de texto ≥ 400 palabras (9: 4 son bloques de código `<pre>`, 5 son `div`). No se ha movido ningún fragmento; esperando la validación del autor. `index.html` y el build no cambian.

## Refactor sistema · F4 — 7 diciembre 2026 · persistencia local

Nuevo `js/core/00-almacen.js` (cargado justo tras `<body>`, antes de pintar): `ManualAlmacen` con prefijo `manual.`; si `localStorage` no existe o falla (modo privado, `file://` restringido) todo degrada en silencio. Claves: `manual.modo` (`nucleo`|`completo`, JS 57), `manual.tema` (`claro`|`oscuro`, JS 50), `manual.quiz` (`{quizId: {intentadas, correctas, respuestas}}`, JS 54; al cargar se reaplican las respuestas), `manual.checklists` (casillas con id y `.check-box`) y `manual.progreso` (`{capituloId: % máximo}`, calculado al desplazarse). Cambios visibles: línea «Progreso guardado en este navegador…» con el botón **Borrar mi progreso** (pide una segunda pulsación y recarga) bajo el aviso de modo núcleo, y el comentario de JS 57 («El estado no se persiste») actualizado. Sin valores guardados el comportamiento es el de v189 (núcleo, claro).
Verificado (`tests/test_persistencia.py`): guardado de las cinco claves, restauración tras recargar, borrado, y funcionamiento sin errores con `localStorage` bloqueado. Capturas y huellas idénticas a v189 con el panel nuevo oculto (`capturas.py --ocultar '#panel-progreso'`); con el panel visible hay un desplazamiento de 1 px.
**Fallo ya presente en v189, no corregido (pendiente del autor):** 5 botones de quiz con error de sintaxis en su `onclick` (comillas dobles dentro del atributo): 3 opciones de la pregunta 1 de `quiz-cap1` y 2 de la pregunta 2 de `quiz-cap5`; al pulsarlas no pasa nada. Propuesta: sustituir las comillas por « » o `&quot;`. Obsoleto: `test_solo_cambios_f3.py` queda como histórico (etiqueta `refactor-f3`); la referencia de reensamblado pasa a `index.f4.sha256`.

## Refactor sistema · F3 — 7 diciembre 2026 · consistencia y accesibilidad barata

Cambios de contenido mínimos, solo los del §7 del encargo (`manual/tools/f3_aplicar.py`; `tests/test_solo_cambios_f3.py` comprueba que el resto es idéntico a v189):
- Fecha de edición única generada por el build desde `manual/src/edicion.json` (versión `v189`, «diciembre 2026»): el `<title>` decía «rev. octubre 2026» y la barra superior «dic 2026». **Cambio visible:** el título pasa a «rev. diciembre 2026».
- Nº de términos del glosario (`{{N_TERMINOS}}`) contado por el build: 111 `gterm` dentro del glosario (los 134 de un análisis previo incluyen 23 `gterm` de fuera del glosario; el «111» era correcto).
- 40 de los 41 `h1` pasan a `<h2 class="h1">`; solo queda el título del manual como `h1`. El aspecto no cambia (reglas `h2:where(.h1)` en `base.css` y en los widgets `ragw72`, `hibw72`, `entw72` y `labtok`; mismo cálculo de estilos en los 41 encabezados). Los capítulos siguen al mismo nivel que sus secciones `h2`.
- `scope="row|col"` en las 828 `<th>` (`row` si la fila tiene `<td>`).
- `aria-label` en el botón 🌙 (único botón sin nombre accesible).
- `<meta name="description">` y Open Graph básico (texto tomado de la portada del manual; sin `og:url` ni imagen).
Verificado en navegador (build externo): 0 errores JS, 35 globales presentes, huellas de estilo y 248 capturas idénticas a v189. Obsoleto: la comprobación «SHA de v189» de F1/F2; ahora `tests/baseline/index.f3.sha256`.

## Refactor sistema · F2 — 7 diciembre 2026 · CSS y JS externos (sin cambios en `index.html`)

`manual/tools/externalizar.py` saca el contenido de los 28 `<style>` y 58 `<script>` a `manual/src/css/` y `manual/src/js/` (86 archivos) y deja en cada fragmento un `<link rel="stylesheet">` o `<script src>` en el mismo sitio, sin `defer`/`async`. Cambio respecto al encargo: los estilos 1–26 no se fusionan en un `widgets.css` único porque cada `<style>` está junto a su widget y fusionarlos movería su posición en la cascada; quedan uno por archivo en `css/widgets/` (fusión posible más adelante, en F6). Estilo 0 → `css/base.css`; estilo 27 → `css/parche-v146-contraste-widgets-oscuros.css` (sin cambios); JS 50–57 → `js/core/`, JS 0–49 → `js/widgets/`. `manual/src/externos.json` guarda las etiquetas originales. `build.py` genera el modo externo (por defecto) y `--inline`, que reintegra todo y reproduce el SHA-256 de v189 (`tests/test_reensamblado.py`). Verificado en navegador: cero errores JS, las 35 globales de `onclick` existen, y huellas de estilo y capturas (claro/oscuro, escritorio/móvil) idénticas a v189. Las huellas ya no cuentan las etiquetas `style`/`link`/`script`. Nada queda obsoleto.

## Refactor sistema · F1 — 7 diciembre 2026 · fragmentos verbatim (sin cambios en `index.html`)

`manual/tools/fragmentar.py` parte `index.html` en 469 fragmentos por bytes (28 `<style>`, 58 `<script>` y el resto del HTML cortado antes de cada `<h1>`/`<h2>` a inicio de línea) en `manual/src/frag/`, con el orden en `manual/src/orden.txt`. `manual/build.py` los concatena y el SHA-256 resultante coincide con v189 (`tests/test_reensamblado.py`). Sin dependencias ocultas: no hubo que tocar saltos de línea ni entidades. `.gitattributes` fija `-text` en `index.html` y los fragmentos para que Git en Windows no convierta finales de línea. Nada queda obsoleto; `index.html` sigue siendo la fuente vigente hasta que se decida el corte.

## Refactor sistema · F0 — 7 diciembre 2026 · línea base (sin cambios en `index.html`)

Rama `refactor/sistema`, tag `v189`, SHA-256 del original en `tests/baseline/index.v189.sha256`. Añadidos `tests/metricas.py` (reproduce el §1 del encargo; salida en `tests/baseline/metricas.v189.json`), `tests/capturas.py` y `tests/comparar.py` (capturas claro/oscuro, escritorio/móvil, y huellas de estilos computados; huellas de referencia en `tests/baseline/huellas.v189.json`). Medido distinto del encargo: 36.357 saltos de línea. (Corrección en F4: el recuento de `onclick` por texto dio 279–299 porque cuenta también ejemplos de código; en el DOM son 197, como dice el encargo), `addEventListener` 63 llamadas, 36.357 saltos de línea. Nada queda obsoleto.

## v189 — 7 diciembre 2026 · §8.8: para quién es una respuesta cacheada

Nota nueva `s88-cache-ambito-2026-12` tras el caso de la caché semántica: la clave debe cubrir todo lo que determina la respuesta, incluida la persona. Documenta un fallo de HyperRAG reproducido con dobles de prueba (la respuesta generada con memoria de un usuario se servía a otro y sobrevivía al borrado) y su corrección, y plantea cuatro preguntas de diseño, marcadas como razonamiento y no como incidentes. Origen: Triaje `2026-12-07 (a)`, CI-GW-1 (el fallo es HR-GW-1). Versión v188 → v189; copia de la v188 en `archivo/`.

## v188 — 7 diciembre 2026 · §0.4.6: Context Rot y matiz de RIKER en la nota de medidas de alucinación

Se añade Context Rot (Chroma, 2025) a la nota de §0.4.6 y se matiza RIKER con los resultados de Qwen3 del artículo original: la fabricación no crece con el contexto en todos los modelos. La nota pasa a recoger siete pruebas e informes. Origen: Triaje `2026-12-06 (o)`, CI-HB-1. Versión v187 → v188; copia de la v187 en `archivo/`.

## v187 — 7 diciembre 2026 · §0.4.6: FACTS Grounding en la nota de medidas de alucinación

Se añade a la nota de §0.4.6 una fila de FACTS Grounding con las puntuaciones leídas en la clasificación de Kaggle (actualizada el 14/11/2026, 24 modelos). Se declara que la publica Google. Origen: Triaje `2026-12-06 (o)`, CI-HB-1. Versión v186 → v187; copia de la v186 en `archivo/`.

## v186 — 7 diciembre 2026 · §0.4.6: corrección de la nota de medidas de alucinación

Corrección escrita de la nota de v185 tras leer las fuentes de AA-Omniscience y HalluHard. AA-Omniscience es ahora la v1.1 (3.000 preguntas, no 6.000): Opus 5.5 marca 48 de índice y 50 % de alucinación, y no el 46 que figuraba en v185, copia sin fecha. HalluHard: Opus 4.5 es el mejor solo con búsqueda web; sin ella la media va de 53,8 % a 85,1 %. Origen: Triaje `2026-12-06 (o)`, CI-HB-1. Versión v185 → v186; copia de la v185 en `archivo/`.

## v185 — 6 diciembre 2026 · §0.4.6: nota sobre cómo se mide la alucinación

Nota nueva en §0.4.6 con cinco pruebas públicas (Vectara, HalluHard, RIKER, AA-Omniscience, FaithBench): qué mide cada una, cómo cuenta y lo que dice en su fecha. Se aclara que las cifras no se pueden comparar entre pruebas. Solo entran cifras comprobadas en la fuente primaria. Origen: Triaje `2026-12-06 (o)`, CI-HB-1. Versión v184 → v185; copia de la v184 en `archivo/`.

## v184 — 6 diciembre 2026 · §10.9.8: nota sobre cómo mide Uber la utilidad de un skill

Nota nueva al final de §10.9.8 con lo verificado en el blog de ingeniería de Uber (skills generados desde un `spec.md`, comparación con y sin skill con juez a ciegas, fallos registrados por los propios agentes, coste de las definiciones de herramientas MCP y recortes por script y subagente). Se declara que son cifras de Uber sobre su sistema y que la página se leyó mediante resumen automático. No se traslada la cifra «1,4 M → 900 tokens» (solo figura en el texto alternativo de una figura, como estimación). Origen: Triaje `2026-12-06 (g)`, CI-UB-1. Versión v183 → v184; copia de la v183 en `archivo/`.

## v183 — 6 diciembre 2026 · §21.8: identificadores OWASP LLM04–LLM10 y fecha de la lista

En §21.8, la tabla del OWASP Top 10 para aplicaciones LLM (2026) pasa a llevar los diez identificadores (LLM01–LLM10) en el orden oficial: Supply Chain (LLM04), Data and Model Poisoning (LLM05), Unbounded Consumption (LLM06), Misinformation (LLM07), Hidden Context Exposure (LLM08), Vector and Embedding Weaknesses (LLM09) e Improper Output Handling (LLM10). Se contrastaron con el README del proyecto OWASP GenAI Security Project; hasta v182 la tabla fijaba solo LLM01–LLM03 porque las fuentes secundarias discrepaban. Se corrige también la fecha: la lista se publicó el 4 de agosto de 2026 (el 1 de septiembre, que figuraba en el matiz y en la bibliografía, corresponde a un comunicado de prensa posterior). Las posiciones respecto a 2025 siguen apoyadas en fuentes secundarias y se dice así. CI-OW-1.

## v182 — 3 diciembre 2026 · §20.3: precisión sobre Kosmyna et al.

En el apartado de Kosmyna et al. de §20.3 se añade el estado del preprint (v2 del 31/12/2025; 54 participantes en las sesiones 1 a 3 y 18 en la cuarta; el resumen no da porcentajes), el dato que el texto sí cuantifica sobre las citas (sesión 1: 15 de 18 con LLM frente a 2 de 18 en los otros grupos; tarea de escritura) y el aviso de que otra cifra circulante («12 % frente a 89 %», recogida en un informe oficial francés de 2026) no se encontró en el texto leído. La advertencia sobre el 55 % no cambia. El informe no se cita como evidencia. Detalle en `taller/Registro_manual_v181_a_v182.md`.

## v181 — 3 diciembre 2026 · Tablas legibles en pantallas estrechas

En pantallas de hasta 768 px, 103 tablas del manual (anteriores a v173, más las nuevas de §13.2b y de la nota de §10.9.6) sobresalían del ancho y la página ganaba desplazamiento horizontal. Se añade una regla de estilo para anchos de hasta 768 px: cada tabla se desplaza horizontalmente dentro de su propio recuadro. Comprobado a 390 px: el desplazamiento horizontal de la página desaparece (de 591 a 390 px) y las tablas se desplazan por separado; en escritorio no cambia nada. Sin cambios de contenido.

## v180 — 3 diciembre 2026 · Corrección visual de la figura del Cap. 0

La comprobación visual en navegador de lo añadido entre v173 y v179 mostró dos solapamientos en la figura de 11 pasos del Cap. 0: la referencia del paso 3 («§0.2.4 · Mód. 1») chocaba con la etiqueta PREFILL y el texto del paso 5 desbordaba su recuadro y pisaba «§5.5c». Se acorta la referencia del paso 3 a «§0.2.4» y el texto del paso 5 a «Prefill: contexto en paralelo, llena el KV cache». Sin cambios de contenido. Tablas, notas, widgets de §0.1.3b y entradas del índice se vieron correctos.

## v179 — 2 diciembre 2026 · §12.4b: estudio independiente sobre modelos de decisión tipada

- Párrafo nuevo al final de §12.4b: un estudio controlado con modelos abiertos (Rastogi, arXiv 2611.15592, noviembre de 2026) que no evalúa Jev. Con el mismo modelo base, datos y receta, la complejidad de la cabeza no cambió la precisión en dominio, responder todas las preguntas de un texto en un solo prompt igualó la precisión por pregunta con inferencia 1,6 veces más rápida, y el tamaño del modelo base fue lo que más pesó. Declara que solo se leyó el resumen y que este no informa de calibración ni de coste y latencia frente a LLM, por lo que no respalda las cifras de proveedor.
- Origen: Triaje `2026-12-02 (h)` (artículo largo de @Mr_Buzzoni sobre Jev y Kimi K3, observado), CI-JV-1. Versión v178 → v179; copia de la v178 en `archivo/`. Sin nombrar proyectos propios.

## v178 — 2 diciembre 2026 · Corrección de la nota de §10.9.6 tras leer los dos artículos a texto completo

- La columna final de la tabla pasa de «riesgo que suele omitirse» a «riesgos (fuente o manual)»: Anthropic sí advierte de que una compactación agresiva puede perder contexto sutil y recomienda cómo ajustarla; LangChain sí menciona la dificultad de seleccionar memorias, la sobrecarga de herramientas, la dificultad de resumir decisiones concretas y el coste en tokens de los multiagente (hasta 15 veces un chat, citando a Anthropic). Lo que sigue siendo aportación del manual se rotula como tal.
- Corrección de un error de la v177: la nota decía que ninguna de las fuentes orienta sobre la elección; Anthropic sí indica cuándo conviene cada técnica y cita una mejora de los multiagente en investigación compleja. Lo que no hay es una comparación cuantitativa entre las cuatro maniobras.
- «Aislar» incluye ahora los entornos aislados y los campos de estado de LangChain.
- Fuentes: los PDF de ambas páginas guardados el 02/12/2026 (LangChain, 12 pp.; Anthropic, 11 pp.), leídos enteros. Versión v177 → v178; copia de la v177 en `archivo/`.

## v177 — 2 diciembre 2026 · §10.9.6: cuatro maniobras para gestionar la ventana de contexto

- Nota nueva `s1096-cuatro-maniobras-2026-12` al final de §10.9.6: tabla de las cuatro maniobras (escribir, seleccionar, comprimir, aislar; LangChain, 2025) con el nombre de Anthropic (2025), qué hacen, dónde las trata el manual y el riesgo que suele omitirse. Recoge el presupuesto de atención y la recuperación «justo a tiempo».
- La nota declara sus límites: mapa de prácticas, sin comparación de eficacia; la columna de riesgos es del manual.
- Fuentes: LangChain, «Context engineering for agents» (2 de julio de 2025); Anthropic, «Effective context engineering for AI agents» (29 de septiembre de 2025); ambas leídas por resumen de página, no a texto completo.
- Origen: Triaje `2026-12-02 (f)` (infografía y post de AI Coach John, ProITbridge, descartados como fuente), CI-CE-1. Versión v176 → v177; copia de la v176 en `archivo/`. Sin nombrar proyectos propios.

## v176 — 2 diciembre 2026 · §13.2b: fuga de datos en la evaluación

- Subsección nueva `cap132b` (§13.2b) tras §13.2: qué es la fuga de datos, tabla de cinco mecanismos (fuga del objetivo, contaminación entre entrenamiento y prueba, fuga de grupo, fuga temporal, contaminación del benchmark) con su versión en evaluación de LLM y RAG y cómo evitarla, advertencia de que un hueco validación-producción no prueba una fuga, tres preguntas de control y el patrón `Pipeline` de scikit-learn. Entrada en el índice y remisión desde §5.7.5.
- Nota `cap132b-fuga-2026-12`: separa lo establecido (definición y patrón de scikit-learn; Kapoor y Narayanan, 2023: 294 artículos, 17 disciplinas, ocho tipos) de la adaptación propia a LLM y RAG, que se declara extrapolación del manual.
- Origen: Triaje `2026-12-02 (e)` (infografía de DataInterview, descartada como fuente), CI-FL-1. Se omiten sus cifras (0,97 → 0,61), que contradicen su propia fórmula. Versión v175 → v176; copia de la v175 en `archivo/`. Sin nombrar proyectos propios.

## v175 — 2 diciembre 2026 · Figura-síntesis del Cap. 0: pasos de posición y softmax

- La figura «pipeline completo de inferencia» pasa de 9 a 11 pasos: se añaden «Posición» (se suma al embedding o, con RoPE, rota Q y K; remite a §0.1.4 y §5.5d) y «Softmax» (remite a §0.2.5 y §0.3.3; la nota al pie recuerda que la temperatura actúa antes); «Logits» queda como paso propio. Reajustadas las barras PREFILL y DECODE y el bucle.
- La nota al pie aclara que, con RoPE, la posición no se suma al embedding y que la temperatura reescala los logits antes de la softmax.
- Origen: Triaje `2026-12-02 (d)` (post de Sangram Birje, descartado como fuente; mejora menor). Ningún post se cita. Versión v174 → v175; copia de la v174 en `archivo/`.

## v174 — 2 diciembre 2026 · §0.1.4: tabla de familias de redes previas al Transformer

- Tabla nueva al final de §0.1.4 (MLP, CNN, RNN/LSTM/GRU, autoencoder, GAN, Transformer): idea central, qué aprovecha, usos típicos y límite principal, con enlaces a §0.1.3b y §0.1.5.
- Nota `s014-familias-2026-12`: la tabla es una simplificación de las versiones clásicas; las familias conviven y existen variantes que difuminan los límites.
- Fuentes: Goodfellow et al. (2014) para las GAN; Vaswani et al. (2017) para el Transformer; el resto son descripciones de conocimiento general, sin cifras ni fechas no verificadas. Los artículos originales no se releyeron para esta tabla.
- Origen: decisión del autor sobre CI-AR-1 (opcional). Versión v173 → v174; copia de la v173 en `archivo/`.

## v173 — 2 diciembre 2026 · §0.1.3b: redes recurrentes (RNN, LSTM y GRU) con dos ejemplos interactivos

- Subsección nueva `s013b` (§0.1.3b, antes de 0.1.4): qué es una RNN, por qué olvida (gradiente que se desvanece o crece), qué añade la LSTM (celda de memoria y puertas) y qué simplifica la GRU. Entrada nueva en el índice.
- Dos ejemplos interactivos propios, de una sola unidad y pesos escritos a mano: «Por qué una RNN simple olvida» (sensibilidad Sₜ frente a la ruta directa de la LSTM, escala lineal y logarítmica, ajustes rápidos) y «La celda LSTM, paso a paso» con la GRU como variante (cuatro pasos, sesgos de −6 a 6). Valores comprobados contra un cálculo independiente; sin errores de consola; sin desbordes a 390 px.
- Nota `s013b-recurrentes-2026-12`: límites de los ejemplos (una unidad; la línea azul es una aproximación de la ruta directa; una puerta cerca de 1 no garantiza dependencias largas), convención de la GRU (la de Cho et al., 2014; las bibliotecas difieren) y lo que dice, y no demuestra aquí, el artículo del Transformer sobre la recurrencia.
- La puerta de olvido se atribuye a Gers, Schmidhuber y Cummins (2000), no al artículo de 1997.
- Fuentes: Hochreiter y Schmidhuber (1997); Gers, Schmidhuber y Cummins (2000); Cho et al. (2014); Bengio, Simard y Frasconi (1994); Pascanu, Mikolov y Bengio (2013); Vaswani et al. (2017). Resúmenes de arXiv de Vaswani, Pascanu y Cho consultados; los artículos de 1994, 1997 y 2000 no se releyeron (se cita lo que se sabe de ellos; ver registro). Ningún post se cita. Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-12-02 (c), CI-AR-1. Versión v172 → v173; copia de la v172 en `archivo/`. Fuentes de los ejemplos en `taller/widget_rnn_olvido.html` y `taller/widget_celda_lstm_gru.html`.

## v172 — 2 diciembre 2026 · §10.2: ¿uno o varios agentes? (más §10.3 y una errata)

- Nota nueva `s102-cuando-varios-2026-12` en §10.2 (tras la nota de los cinco workflows, antes de 10.2b): criterios para elegir entre uno y varios agentes a partir de seis fuentes (punto de partida, cuándo compensan varios, cómo dividir, umbral, comparación a igual presupuesto, coste), con la lectura del manual y los límites.
- Párrafo nuevo en §10.3 (tras el aviso sobre errores independientes): amplificación de errores medida por Kim et al. (1,0 con un agente; 4,4 con orquestador; 7,8 con debate; 17,2 con agentes independientes), con la cautela de los autores (no significativa tras controlar, p = 0,658) y sin tocar la fórmula, que sigue siendo una intuición.
- **Fe de erratas.** La tabla de anti-patrones (anti-patrón 1) decía «3-10× más latencia y coste». La cifra coincide con la que da Anthropic (23/01/2026), que se refiere a **tokens**; de la latencia solo dice que suele ser mayor, sin cifra, y el manual no daba fuente para la latencia. Corregido a «3-10× más tokens y coste (Anthropic, sus pruebas); la latencia suele ser mayor, sin cifra».
- Fuentes: guía de OpenAI sobre agentes; Anthropic, «Building multi-agent systems: when and how to use them» (23/01/2026) y «How we built our multi-agent research system»; Kim et al., arXiv 2512.08296 (v3); Tran y Kiela, arXiv 2604.02460 (v2); Jwalapuram et al., arXiv 2606.13003 (v2). PDF leídos. Ningún post se cita. Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-12-02 (a), CI-MA-1. Versión v171 → v172; copia de la v171 en `archivo/`.

## v171 — 1 diciembre 2026 · §14.2b: quien responde sin poder decidir (zona de deformación moral)

- Nota nueva `s142b-crumple-2026-12` en §14.2b (tras el aviso «Por qué "clarificar responsabilidades" no basta», antes de la matriz): el concepto de Elish (2019), sus casos (Three Mile Island, Air France 447, Uber en Tempe) y el contraejemplo del Therac-25 con las dos condiciones; la actualización a IA de Kroll et al. (HDSR, 2026); su relación con «nadie decidió» (cara opuesta) y con la fila «Responder» (información, autoridad real, retoma practicada, marcado como lectura del manual); enlace con §13.15 y §13.16; límites.
- Fuentes: Elish, ESTS 5 (2019) 40–60 y preprint de We Robot 2016; Kroll, Smart, Geiger y Jacobs, HDSR 8(3) (2026); MIT Technology Review (Uber). PDF leídos. Ningún post se cita. Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-12-01 (b), CI-MC-1. Versión v170 → v171; copia de la v170 en `archivo/`.

## v170 — 1 diciembre 2026 · §20.3: descargar la tarea no es rendir el juicio

- Nota nueva `s203-descarga-2026-12` en §20.3 (tras la nota de Strömberg et al., antes del remite a «Tres domesticaciones»): distinción entre descarga y rendición cognitivas; Shaw y Nave (preprint, diseño y límites; cifras que circulan sin comprobar y por eso no reproducidas) y Shen y Tamkin (ensayo aleatorizado, 52 ingenieros, 50 % frente a 67 % = 17 puntos porcentuales, no «17 % menos»; subgrupos post hoc; autores de Anthropic). Enlaces a §13.10.2, §14.2b y §20.6. El par «ciclo de crecimiento» / «espiral de dependencia» solo como nombres, con Fortune marcada como entrevista.
- Fuentes: arXiv 2601.20245 y su resumen; página de Anthropic sobre el estudio; resumen del preprint de Shaw y Nave (SSRN 6097646); entrevista de Fortune (19/08/2026), leída en PDF. Ningún post se cita. Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-12-01 (a), CI-CS-1. Versión v169 → v170; copia de la v169 en `archivo/`.

## v169 — 30 noviembre 2026 · §13.16: un benchmark de agentes puntúa a la vez el modelo y su harness

- Nota nueva `s1316-harness-2026-11` en §13.16 (tras la nota de evaluación de agentes, antes del cierre del capítulo): la puntuación de un benchmark de agentes es el resultado conjunto de modelo y harness; órdenes de magnitud con el modelo fijo (LangChain; Zhang et al., arXiv 2605.23950), qué hacer (declarar el harness, medir ambos juntos, «ficha de harness» de siete capas) y límites. No afirma que un modelo anterior con buen harness supere a uno puntero.
- Fuentes: entrada de LangChain «Improving Deep Agents with harness engineering» (17/02/2026) y arXiv 2605.23950 (7/05/2026, artículo de posición). Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-11-30 (a), CI-HB-1. Versión v168 → v169; copia de la v168 en `archivo/`.

## v168 — 29 noviembre 2026 · §12.x: la PII también tiene una ruta de ingesta; los embeddings no son anónimos

- Nota nueva `cap12x-ingesta-2026-11` al final del bloque de PII de §12.x (antes del cierre del capítulo): la ruta documentos → troceado → embeddings → almacén vectorial, la inversión de embeddings (Morris et al., EMNLP 2023) y lo que recoge OWASP LLM08:2025, con tres consecuencias prácticas y límites.
- Fuentes: Morris et al. (arXiv 2310.06816) y la página OWASP GenAI de LLM08:2025. Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-11-29 (e), CI-PV-1. Versión v167 → v168; copia de la v167 en `archivo/`.

## v167 — 29 noviembre 2026 · §10.4b: ejecución duradera, cuándo hace falta y cuándo no

- Nota nueva `s104b-duradera-2026-11` al final de §10.4b (antes de 10.4c): qué pasa si el proceso se cae a mitad del loop; definición, tabla de cuatro situaciones (hace falta / no), trampas (reintentos al-menos-una-vez e idempotencia, no determinismo del LLM, código entre pasos, versionado, coste de repetición) y lo que no resuelve.
- Fuentes: artículo de Kiran Prakash (Thoughtworks, martinfowler.com, 10/11/2026), preprint arXiv 2610.03140, documentación de LangGraph y FAQ de un proveedor (marcado como fuente interesada). Sin nombrar proyectos propios.
- Origen: Triaje, entrada 2026-11-29 (d), CI-DX-1. Versión v166 → v167; copia de la v166 en `archivo/`.

## v166 — 29 noviembre 2026 · §10.2: los cinco workflows de Anthropic entre «una llamada» y «un agente»

- Nota nueva `s102-workflows-2026-11` al final de §10.2 (antes de 10.2b): distinción workflow / agente y tabla de cinco patrones (encadenamiento de prompts, enrutado, paralelización con sus dos variantes, orquestador-trabajadores, evaluador-optimizador) más el agente, cada uno con qué hace, cuándo usarlo según el artículo y su ejemplo; enlace con 10.3 y 10.4 y límites (artículo de 2024, sin medidas, patrones no prescriptivos, nota actual sobre el panorama de herramientas).
- Fuente: PDF de «Building effective agents» (Anthropic, 19 de diciembre de 2024; 15 páginas), aportado por el autor y leído entero.
- Origen: Triaje, entrada 2026-11-29 (c), CI-WF-1. Versión v165 → v166; copia de la v165 en `archivo/`.

## v165 — 29 noviembre 2026 · §6.5: las cuatro métricas de retrieval sobre una consulta, a mano

- Nota nueva `s65-ejemplo-2026-11` al final de §6.5 (antes de 6.5a): una consulta con K = 5 y tres relevantes; Precision@5 0,40, Recall@5 0,67, RR 0,50, DCG@5 1,13 y nDCG@5 0,53; el mismo conjunto con los relevantes en los puestos 1 y 2 (RR 1,00, nDCG@5 0,77) para ver que Precision y Recall no ven el orden. Añade el techo de Precision@K, el límite del MRR, la relevancia graduada de nDCG y dónde medir cada una (Recall@K sobre candidatos, nDCG tras el reranker).
- Motivo: el manual ya definía las cuatro métricas en una tabla, pero sin un ejemplo resuelto. Cifras propias; el post de origen no se cita.
- Corrección en la misma versión: la fila de MRR de la tabla de §6.5 decía «posición media del primer resultado relevante»; pasa a «media, sobre las consultas, del inverso del puesto del primer resultado relevante (1/puesto)». Corregido por escrito, sin cambio de versión.
- Origen: Triaje, entrada 2026-11-29 (a), CI-RM-1 (didáctico, decidido por el autor). Versión v164 → v165; copia de la v164 en `archivo/`.

## v164 — 27 noviembre 2026 · §6.6: GraphRAG agéntico entrenado con refuerzo (Graph-R1)

- Nota nueva `s66-graphr1-2026-11` al final de §6.6 (tras el bloque interactivo, antes del recuadro de resultado del capítulo): la recuperación como política que se aprende (Luo et al., ICML 2026, arXiv:2507.21892); agente de varios turnos sobre un hipergrafo, entrenado con GRPO y una recompensa de formato más F1 de la respuesta final; montaje (Qwen2.5 de 1,5B, 3B y 7B, 4 GPU A100 de 80 GB, hipergrafo construido con GPT-4o-mini, seis conjuntos estándar, 5.120 ejemplos de entrenamiento y 128 de prueba por conjunto); resultado con el modelo de 7B (unos 57 de F1 frente a 32 del RAG estándar y 46 de Search-R1) y la observación de los autores de que los GraphRAG solo con prompts suelen quedar por debajo del RAG estándar; límites (benchmarks públicos, muestras pequeñas sin intervalos, dos valores distintos para el 7B en el propio texto, evaluación de generación con rúbricas de un LLM) y enlace con 8.0b y 6.6b.
- Fuente: PDF de la v2 (2 de junio de 2026), 21 páginas, leído entero.
- Origen: Triaje, entrada 2026-11-27 (a), CI-GR-1. Versión v163 → v164; copia de la v163 en `archivo/`.

## v163 — 26 noviembre 2026 · §13.15.2: la validación en la migración de código heredado

- Nota nueva `s13152-heredado-2026-11` al final de §13.15.2 (tras el contrato fail-to-pass): tabla de cinco trabajos con lo que midió cada uno y lo que no dice — Google (migración de enteros de 32 a 64 bits, 595 cambios, seis filtros previos a la revisión humana, ahorro del 50 % como percepción), IBM (tests por ejecución simbólica, cobertura de ramas no es equivalencia; comprobadores analíticos y juez LLM con tres fallos inyectados), MITRE (comentarios de código, acuerdo pobre entre revisores en ensamblador) y COBOL-Coder (la especialización gana al generar COBOL; en COBOL→Java gana el modelo general). Lectura común (la validación decide; el error se compone, con la cifra del 34 % marcada como ilustrativa) y límites. Las cifras de proveedores no se reproducen.
- Fuentes: los cinco PDF leídos enteros. Dos inconsistencias internas de los papers (COBOL-Coder, Diggs) no se trasladan al texto.
- Origen: Triaje, entrada 2026-11-25 (b), CI-LG-1. Versión v162 → v163; copia de la v162 en `archivo/`.

## v162 — 26 noviembre 2026 · §10.2: la pregunta anterior a la tabla («¿hace falta un LLM?»)

- Fila nueva al principio de la tabla de §10.2: «¿Se resuelve con una regla, una consulta, una API, un script o un modelo clásico?» → no uses un LLM. Antes la tabla arrancaba en «una sola llamada a un LLM» y daba por hecho que el LLM ya estaba sobre la mesa.
- Nota nueva `s102-sinllm-2026-11` bajo la tabla: ordenación por naturaleza del problema (reglas y datos estructurados; análisis o predicción; respuesta que emerge experimentando; lenguaje o información no estructurada; acciones encadenadas que se adaptan) con lo que suele bastar y dónde entra el LLM, declarada como regla de criterio y no como medida; comprobar que un paso sirve antes de automatizarlo (cartografiar el flujo: dobles capturas, validaciones que nadie lee, esperas), atribuido a la práctica Lean y sin cifras; límites (problemas que caen en dos filas, remite a 10.2b y a la evaluación del Cap. 13).
- Sin fuente primaria: el texto es la síntesis del manual a partir de un post sin autor identificado, que no se cita. Origen: Triaje, entrada 2026-11-26 (b), CI-LL-1. Versión v161 → v162; copia de la v161 en `archivo/`.

## v161 — 25 noviembre 2026 · §3.4: METEOR 1.5 y apéndice A de BERTScore

- Nota `s34-similitud-2026-11` (§3.4), fila de METEOR reescrita con el texto completo de Denkowski y Lavie (WMT 2014, Baltimore): cuatro emparejadores (idénticas, raíz, sinónimos y paráfrasis), alineación única con el mínimo de «trozos», pesos por emparejador y por palabras de contenido o funcionales, parámetros ajustados a juicios humanos, juegos propios para inglés, checo, alemán, español y francés (solo el inglés con peso para sinónimos) y uno «universal» para cualquier idioma, que exige aprender palabras funcionales y paráfrasis de un corpus paralelo. Se declara que los resultados en los idiomas del ajuste están sesgados a favor de la versión universal y que el ruso fue el único idioma ajeno (0,128 frente a 0,068 de BLEU, tau de Kendall por frase). La descripción de 2005 deja de ser la principal; se retira la frase «existen versiones posteriores que no se han revisado aquí».
- Fila de BERTScore: la limitación con los errores de hecho pasa de «consecuencia del cálculo, sin medir» a lo que dicen los autores en el apéndice A (tabla 7: alemán por inglés, martes por lunes, 5 ft 11 in frente a 1,80 m; ejemplos cualitativos, no una tasa de fallo); se añaden los modelos de embeddings que recomiendan (RoBERTa-large para inglés, BERT multilingüe para otros idiomas, menos estable con pocos recursos) y se precisa que el reescalado deja los valores «típicamente» entre 0 y 1.
- Fuentes: BERTScore y Meteor Universal leídos enteros; Banerjee y Lavie (2005) y Jurafsky y Martin siguen leídos con una herramienta que resume.
- Origen: Triaje, entrada 2026-11-25 (a), CI-ME-1 completado. Versión v160 → v161; copia de la v160 en `archivo/`.

## v160 — 25 noviembre 2026 · §3.4: BERTScore, METEOR y perplejidad

- Nota nueva `s34-similitud-2026-11` al final de la tabla de §3.4 (antes del diagrama de RAGAS): tabla «qué hace / qué no ve / cuándo tiene sentido» para BERTScore (embeddings contextuales y coseno, emparejamiento voraz, recall, precisión y F1, idf opcional, reescalado solo de legibilidad), METEOR (tres fases de alineación, media armónica con recall muy ponderado, penalización por fragmentación; versión de 2005) y perplejidad (inversa de la probabilidad normalizada, solo comparable con el mismo vocabulario, menor es mejor, no mide la calidad de una respuesta). Regla común: ninguna sustituye al golden dataset de §3.3 ni a la revisión humana.
- Motivo: el índice de búsqueda anunciaba BERTScore en el Cap. 3 y el cuerpo no lo explicaba; METEOR no aparecía en ningún sitio y la perplejidad no estaba definida. Fuentes primarias leídas con una herramienta que resume (Zhang et al., ICLR 2020; Banerjee y Lavie, 2005; Jurafsky y Martin, cap. 3).
- Origen: Triaje, entrada 2026-11-25 (a), CI-ME-1. Versión v159 → v160; copia de la v159 en `archivo/`.

## v159 — 21 noviembre 2026 · §7.2 y §7.3: cifra corregida, Adaptive-RAG y CRAG, mapa de técnicas

- §7.2, aviso sobre reformulación de consulta: la cifra «10,0 puntos a k=5» venía de una mezcla de variantes defectuosa del laboratorio; se sustituye por la medida corregida (−5,8 a k=5 y −4,7 a k=20; con la consulta original incluida, −4,2 y −1,6; ninguna variante mejora la peor población). Se declara que es un conjunto ya visto (190 preguntas) y una sola pasada. Se elimina la frase sobre una «tanda pequeña y no reproducible».
- §7.2, tabla de query expansion: la fila de HyDE cita su fuente primaria (Gao et al., 2022, arXiv:2212.10496) y precisa que los autores sostienen que el codificador filtra los detalles falsos, sin cuantificarlo en el resumen.
- Nota nueva `s73-control-2026-11` en §7.3 (antes de «Más allá de faithfulness»): tres momentos de control (antes: Adaptive-RAG, arXiv:2403.14403; después de recuperar: CRAG, arXiv:2401.15884; después de generar: Self-RAG), con una medición propia de cada idea marcada como no reproducción; tabla de equivalencias de las veinte técnicas de las listas con su sección; «una lista no es un plan»; límites. La tabla remite al RAG multimodal de §22.8 y §22.2.1 y declara que no se trata la recuperación visual directa de páginas.
- Origen: Triaje, entrada 2026-11-20 (a). Versión v158 → v159; copia de la v158 en `archivo/`.

## v158 — 17 noviembre 2026 · AEPD, Strömberg y SASE

- Nota nueva `s109-aepd-2026-11` al final de §10.9: guía de la AEPD de febrero de 2026 (76 páginas, para responsables y encargados; estudio introductorio, medidas en condicional): memoria de trabajo y de gestión, mínimo necesario, catalogar y borrar, compartimentar, plazos, «no log» por componente, desactivar la memoria frente a pedir que se ignore, limpieza.
- Nota nueva `s215-aepd-2026-11` al final de §21.5: puntos de aprobación humana (alto impacto, irreversibles, atípicos), criterios para valorar la intervención, riesgo de cargar la responsabilidad al supervisor, «cuatro ojos» como opción, «regla de 2» con su atribución; el decálogo para personas usuarias es otro documento.
- Nota nueva `s203-stromberg-2026-11` en §20.3: Strömberg, Lei y Wu (CEPR DP 21577): 26.811 alumnos, deberes +18 %, exámenes mensuales −20 %, acceso −24 % y −18 %; diseño cuasi-experimental con datos observacionales de un condado; cómo citarlo. Frase de «sigue sin datos» matizada.
- Nota nueva `s145-sase-2026-11` al final de §14.5: tres capas de control (acceso y tráfico; contenido y llamadas a herramientas; decisión de negocio) con lo documentado por Cisco, Palo Alto y el resumen de Gartner.
- Origen: Triaje, CI-AE-1, CI-AE-2, CI-ST-1 y CI-SASE-1. Versión v157 → v158; copia de la v157 en `archivo/`.

## v157 — 17 noviembre 2026 · §10.9.2 y §10.5c: bucles y contexto; dimensionado del índice

- Nota nueva `s1092-agentes-2026-11` antes de §10.9.3: dos bucles (dentro de un turno y entre turnos), los cuatro fallos de contexto de Breunig (envenenamiento, distracción, confusión, conflicto; el primero lo atribuye él a DeepMind, no se presentan como estándar y se distinguen del ASI06), vocabulario «sistema agéntico / flujo de trabajo / agente» según Anthropic (dic. 2024) y una línea sobre Reflexion (arXiv:2303.11366, solo resumen leído).
- Nota nueva `s105c-indice-2026-11` al final de §10.5c: 200 M × 1024 dimensiones (820 / 205 / 26 GB) como memoria de vectores, no como dimensionado; lo que no incluye (vectores originales en disco, bytes de corrección, grafo HNSW, sobremuestreo y reordenación, recall según modelo) y camino de escritura como diseño de referencia sin primario.
- Origen: entradas `2026-11-16 (b)` y relacionadas del Triaje, CI-LP-1, CI-AG-1 y CI-RS-1. Versión v156 → v157; copia de la v156 en `archivo/`.

## v156 — 17 noviembre 2026 · §14.2b: «derechos de decisión» sí tiene literatura

- Aviso de la cabecera de §14.2b corregido: la matriz Delegar / Supervisar / Retomar / Responder es propia de este manual, pero el término tiene literatura (Weill y Ross, 2004; MIT CISR, 2026). Antes decía que no tenía adopción externa ni literatura de referencia.
- Nota de convergencia reescrita: MIT CISR como fuente primaria; el hilo de LinkedIn queda como señal secundaria.
- Nota nueva `s142b-cisr-2026-11`: origen del término (Weill y Ross, citado por una reseña), matriz ambigüedad × riesgo del CISR (cuatro tipos; encuadrar, actuar y aprender), cómo se relaciona con la matriz del manual y límites, incluida la discrepancia entre el texto y la figura del propio briefing.
- Origen: entrada `2026-10-25 (l)` del Triaje y su actualización del 2026-11-17, CI-CR-1. Versión v155 → v156; copia de la v155 en `archivo/`.

## v155 — 16 noviembre 2026 · §13.16: evaluar a un agente (resultado, juez, ejemplo concreto)

- Nota nueva al final de §13.16: estado final frente a transcripción; elegir calificador (código, modelo, personas) y pruebas de capacidad frente a regresión; juez estrecho con salida «no sé» y contrastado con personas; comparar ejemplo por ejemplo, conjunto de reserva y leer trazas; pass@k frente a pass^k.
- Atribución separada: el aprobado/suspenso en lugar de 1–10 es de LangChain; Anthropic no fija una escala. HyperRAG se usa como ejemplo de dos posturas convivientes (según sus propias notas).
- Origen: entrada `2026-11-16 (g)` del Triaje (infografía y post de Rakesh Gohel), CI-EV-1. No se porta la infografía (roles de orquestador, trabajadores, jueces y asesor). Versión v154 → v155; copia de la v154 en `archivo/`.

## v154 — 16 noviembre 2026 · §2.5.5.4: cuatro «ontologías» de plataforma

- Nota «caso con fecha» al final de §2.5.5.4: Databricks Genie Ontology (disponible de forma general desde el 11/11/2026, con el gestor de ontología aún «próximamente en beta»), Microsoft Fabric IQ (ontología en vista previa; importa RDF/OWL), Palantir Foundry (objetos, vínculos y acciones) y Neo4j Ontology Graph Specification (formato abierto, sin versiones publicadas). Enlaces a la documentación de cada una.
- Lectura: salvo la importación RDF/OWL de Fabric y el formato abierto de Neo4j, son modelos locales con vocabulario de ontología (tabla de §2.5.5.5). Cautelas: fuentes de los propios proveedores, cifra de precisión de Databricks de una prueba propia en un espacio simulado, y nadie documenta el coste de mantenimiento.
- Enlace con §6.13.4: Databricks usa el conocimiento aprendido antes de promoverlo.
- Origen: entrada `2026-11-16 (f)` del Triaje (post de Neo4j), CI-ON-1. Versión v153 → v154; copia de la v153 en `archivo/`.

## v153 — 16 noviembre 2026 · §6.3: por qué hay dos etapas y qué cuesta la segunda

- Nota nueva tras la tabla de §6.3: el bi-encoder precomputa vectores y el cross-encoder no puede (lee consulta y documento juntos), de ahí el embudo y un coste aproximadamente lineal con el número de candidatos. Extrapolación con la cifra propia del manual (BGE-v2-m3, ~500 ms por 20 documentos en CPU → ~2,5 s para 100), marcada como no medida.
- Misma nota: la sigmoide de un logit lo acota a [0, 1] pero no lo calibra; enlace a §3.1b.
- Aviso bajo la tabla: las cifras de «ganancia típica» son órdenes de magnitud orientativos, sin fuente única ni medición propia.
- Origen: entrada `2026-11-16 (e)` del Triaje (post de DataInterview sobre reranking), CI-RK-1. No se portan sus cifras ni sus consejos sin fuente. Versión v152 → v153; copia de la v152 en `archivo/`.

## v152 — 16 noviembre 2026 · §6.4b: calculadora del tamaño de un índice vectorial

- Sección nueva §6.4b con una figura interactiva propia (`#cal64`): documentos × chunks por documento × dimensión × precisión (float32, float16, int8, 4, 2 y 1 bit) × sobrecarga × réplicas, con comprobación contra la RAM disponible y proporciones. Gigabytes decimales; solo cuenta los vectores, y la sobrecarga la aporta quien usa la figura.
- Dos casos precargados: el del §6.4 (10 M de vectores, 768-d: 30,7 GB en float32, que coincide con los «~31 GB» del texto) y un corpus masivo de 200 M de chunks en 1024-d (819,2 GB en float32).
- Enlaza las dos palancas: dimensión (§2.4c, Matryoshka) y precisión (§6.4, §5.7c).
- Origen: infografía de Sahu sobre RAG a 10 M de documentos, de la que solo se reaprovecha la idea del dimensionado; cifras, diseño y casos son propios y no se atribuyen. Versión v151 → v152; copia de la v151 en `archivo/`.

## v151 — 16 noviembre 2026 · §6.13.7: lo promovido caduca

- Sección nueva §6.13.7 «Lo promovido caduca: recibo de versión y obsolescencia determinista»: afirmación + evidencia + recibo de versión, comprobación determinista (sin llamar al modelo), «obsoleta» distinta de «falsa», y cuatro estados (respaldada, obsoleta, alucinada, no verificada). Con nota de atribución: el patrón es de LangChain (OpenWiki, agosto 2026) y sus resultados no se pueden verificar; se presenta como diseño transferible.
- Figura interactiva propia (`#obs67`, documento y política ficticios): cambiar la fuente, ver qué se marca, verificar caso a caso; selector de granularidad del recibo (fragmento o documento entero).
- Puentes: §6.11.2 (el límite «requiere recompilación» remite a §6.13.7) y §6.13.4 (`superseded_by` es el disparador por contradicción; la fuente que cambia es otro).
- §3.2: nota «Fundamentado no es vigente» tras la tabla de dimensiones (cierra CI-AR-1).
- Origen: post de Dandes Academy sobre memoria autocorregida; sin entrada de Triaje propia (decisión del autor). Versión v150 → v151; copia de la v150 en `archivo/`.

## v150 — 16 noviembre 2026 · §5.7b.3: los expertos de un MoE no son especialistas por tema

- Se retira de «Ventajas MoE» el punto «Especialización emergente» (decía que los expertos tienden a especializarse en dominios como código, razonamiento e idiomas) y se sustituye, en «Limitaciones», por una cautela con el primario: en el análisis de enrutamiento de Mixtral (Jiang et al., 2024, §5) no hay patrones evidentes por tema (solo DM Mathematics difiere algo) y sí patrones sintácticos. Otros trabajos discrepan según modelo y tipo de enrutamiento; no se citan.
- Se reformula el punto de fine-tuning para que no presuponga expertos por dominio.
- Contraste: el enlace al artículo de Mixtral en las tarjetas de §5.7b.3 se lee en tema oscuro.
- Origen: entrada `2026-11-16 (d)` del Triaje (post de JoinAI sobre MoE), CI-MX-1. Versión v149 → v150; copia de la v149 en `archivo/`.

## v149 — 16 noviembre 2026 · §21.8: OWASP agéntico cotejado en ASI05 y ASI07

- Leído el PDF completo del OWASP Top 10 for Agentic Applications 2026. Cotejados contra el manual ASI05 y ASI07: ambos quedan marcados como **cobertura mínima** (el manual solo tiene una línea de sandboxing en §10.4 y la descripción de A2A en §10.10.1, sin seguridad de mensajes). El recuadro resume en palabras propias lo que OWASP recomienda y el manual no desarrolla.
- Ajustadas las descripciones de ASI05, ASI07 y ASI10 en la tabla a la definición de OWASP. Los otros ocho cruces siguen sin cotejar línea a línea.
- Versión v148 → v149; copia de la v148 en `archivo/`.

## v148 — 16 noviembre 2026 · §21.8 y §14.5: OWASP agéntico y registro de riesgos de agentes

- **§21.8, subapartado «Y la lista para agentes»** (`id="s218-agentico"`) y recuadro «Matiz (2026-11)» (`id="s218-agentico-2026-11"`): tabla del OWASP Top 10 for Agentic Applications 2026 (ASI01–ASI10) con la sección del manual más cercana a cada entrada. Identificadores y nombres tomados del blog de lanzamiento de OWASP (9/12/2025); no se leyó el documento completo ni se reproducen sus correspondencias con la lista LLM. El recuadro avisa de que ASI05 y ASI07 son los de menor cobertura específica.
- **§14.5, recuadro «Matiz (2026-11)»** (`id="s145-registro-agentes-2026-11"`): tres campos que suelen faltar en un registro de riesgos de agentes (autoridad, evidencia, disparador), la regla de «bloquear lo irreversible, vigilar lo reversible» y subir un nivel la valoración si la peor acción no se puede deshacer. Presentado como práctica sugerida por un profesional, no como estándar. La tabla coloreada «bloquear / vigilar» de diez filas queda sin hacer.
- Corrección de contraste: enlaces dentro de `.nota` en tema oscuro (antes azul por defecto sobre fondo marrón, 1,55:1).
- Origen: CI-OA-1 y CI-RR-1 de la entrada `2026-11-16 (a)` del Triaje. Versión v147 → v148; copia de la v147 en `archivo/`.

## v147 — 16 noviembre 2026 · §9.8: widget interactivo del RAG agéntico con bucle

- **§9.8, «Combinación 3: RAG agéntico»:** el `.pipeline` lineal de seis cajas (que no mostraba el bucle) se sustituye por un widget interactivo (`id="ragag14"`): 8 nodos, bucle de reformulación, tres escenarios (fácil, difícil, sin respuesta con abstención), máximo de iteraciones configurable, contadores de llamadas y coste relativo ilustrativo, y comparación con el RAG lineal. Datos ficticios, etiquetados como ejemplo ilustrativo.
- Origen: figura propuesta en la comparación de gráficos externos del 2026-11-16; candidatos generados por seis LLM, elegido el de Gemini y corregido (contraste de `<strong>` en tema claro, etiqueta del bucle, nodo 8). Fuente en `taller/widget_ragag14_fuente.html`. Versión v146 → v147; copia de la v146 en `archivo/`.

## v146 — 16 noviembre 2026 · Contraste en tema claro de los widgets oscuros

- **Corrección de legibilidad, sin cambio de contenido.** En tema claro, los widgets de tarjeta oscura (§1.2 ETL↔RAG, §3.4 diagnóstico de métricas, §6.13.2 tipos de memoria, tablas de herramientas, y los widgets `arb10`, `err13`, `act16`, `mm22`) heredaban de las reglas globales (h4, strong, td, .nota) un texto oscuro sobre fondo oscuro. Se añade un bloque `<style id="fix-contraste-widgets-oscuros">` al final del documento que fuerza el color a las variables propias de cada widget. También se aclaran los grises de `#rag-mec-es`, la cabecera de `#w-numctx` y los títulos de `#memo-phase-build`.
- Tema oscuro: sin cambios. Versión v145 → v146; copia de la v145 en `archivo/`.

## v145 — 9 noviembre 2026 · §13.15.4: ganchos, fallo cerrado o abierto

- **§13.15.4, recuadro «Matiz (2026-11)»** (`id="s13154-ganchos-2026-11"`): un control en un gancho debe decidir de antemano si falla cerrado o abierto. Microsoft Learn «Hooks (GitHub Copilot)» (vista previa, 29/09/2026) y la documentación de Claude Code y del Agent SDK, leídas íntegras: valor por defecto abierto, interruptor `onFailure: block` / `on_failure="block"` donde existe, permisos para prohibiciones sin excepción. No se generaliza a otras plataformas.
- Origen: CI-HK-1 del Triaje. Versión v144 → v145; copia de la v144 en `archivo/`.

## v144 — 9 noviembre 2026 · §5.7c y §0.4: BitNet, entrenar en ternario no es cuantizar después

- **§5.7c, recuadro «Matiz (2026-11)»** (`id="s57c-bitnet-2026-11"`): BitNet b1.58 se entrena en ternario desde el principio, a diferencia de la cuantización post-entrenamiento; único modelo entrenado a escala con informe: 2B4T (2,4 mil millones de parámetros, 4 billones de tokens, arXiv 2504.12285); las cifras de eficiencia son de los autores y la energía del 2B4T es estimada. Se trata como línea a observar.
- **§0.4, recuadro «Matiz (2026-11)»** (`id="s04-demo-sintetica-2026-11"`): ejemplo de verificación de cifras: los «100B a 5–7 tok/s» son pruebas de velocidad con pesos sintéticos (arXiv 2410.16144, apéndice A; README de bitnet.cpp), no un modelo entrenado.
- No se afirma la ventana de contexto de 4.096 del 2B4T: figura solo en el README y no en los artículos.
- Origen: CI-BN-1 y CI-BN-2 del Triaje (lectura de arXiv 2504.12285, 2502.11880 y 2410.16144). Versión v143 → v144; copia de la v143 en `archivo/`.

## v143 — 9 noviembre 2026 · §10.10.4: cotejo de la cifra de 70.000

- **§10.10.4:** la salvedad «la de 70.000 mensajes no se ha vuelto a cotejar» se sustituye por el cotejo con el blog de METR/Redwood (26/08/2026): unos 1.200 agentes, unos 700 en el ataque y más de 70.000 mensajes y archivos distintos; se aclara que la cifra cuenta mensajes y archivos. Leído en extractos de búsqueda, no el informe íntegro (se dice en el texto).
- Origen: entrada `2026-11-07 (d)` del Triaje (CI-HF-1). Sin otros cambios de contenido; copia de la v142 en `archivo/`.

## v142 — 30 octubre 2026 · §12.x y §14.y: enmascarar no es anonimizar

- **§12.x, recuadro «Matiz (2026-10)»** (`id="s12x-terminos-2026-10"`): enmascarado, seudonimización y anonimización según el considerando 26 del RGPD y el dictamen 05/2014 del Grupo del artículo 29; la capa pre-API enmascara y no se presenta como dato anónimo; matiz de la sentencia EDPS contra SRB (C-413/23 P, 4/9/2025), leída en su texto de EUR-Lex con una herramienta que resume (frase sobre el que envía acotada al deber de información tras esa lectura, misma v142). Las directrices 01/2025 del EDPB solo existían como borrador en consulta.
- **§12.x, correcciones:** «la PII nunca sale del perímetro» y «la API nunca ve PII real» pasan a «reduce» y «recibe el texto enmascarado»; se quita la cifra de «5-20 ms» (sin contrastar) y se explica que los nombres sin contexto exigen NER; se corrige la afirmación de que las respuestas del LLM «nunca contienen nombres reales».
- **§14.y:** la extensión ya no «anonimiza en el cliente antes de que salga ningún dato»: observa tras el envío, protege el log y no impide la salida. Coherente con el caso post-API del Cap. 12.
- **§4.2:** «user_id anonimizado» → «seudonimizado» (identificador estable).
- **Glosario** «Anonimización pre-API» y buscador (entrada nueva) actualizados.
- Origen: entrada `2026-10-30 (f)` del Triaje (análisis de un artículo de un proveedor de anonimización, que se descartó como fuente; lo aprovechado salió de contrastar con la implementación del autor y con los primarios).
- Versión v141 → v142. Copia de la v141 en `archivo/`.

## v141 — 30 octubre 2026 · §5.7d: CUDA Graphs, TPOT, goodput, chunked prefill y caché KV cuantizada

- **§5.7d, bloque «overhead-bound»**: se nombra la técnica de captura (CUDA Graphs) y su coste (grafo estático, varios tamaños capturados, relleno o ejecución eager, más memoria y arranque). Fuentes: diseño de CUDA Graphs de vLLM y tutorial de CUDA, leídos el 30/10/2026 con una herramienta que resume. Sin cifras de aceleración. Cierra CI-CG-1 (entrada `2026-10-30 (c)` del Triaje).
- **§5.7d, recuadro «Matiz (2026-10)»** tras el párrafo sobre continuous batching: TPOT (sin igualarlo a ITL), goodput según DistServe (arXiv 2401.09670), chunked prefill según Sarathi-Serve (OSDI 2024) y caché KV en FP8 según la documentación de vLLM. Sin cifras de aceleración de los papers. Cierra CI-IE-1 (entrada `2026-10-30 (b)`).
- **Buscador del manual**: palabras clave nuevas en la entrada overhead-bound y una entrada nueva para el recuadro.
- Versión v140 → v141. Copia de la v140 en `archivo/`.

## v140 — 30 octubre 2026 · §12.4c: el precio de lista no es el coste de enrutar (caché, reintentos, espera)

- **§12.4c** (Model routing y cascading): recuadro «Matiz (2026-10)» al final de la sección. Tres términos que el precio de lista no recoge: caché (escritura 1,25× o 2× y lectura normalmente 0,1× del precio base de entrada, según la documentación de Anthropic consultada el 30/10/2026; la página no dice si la caché se reutiliza entre modelos, así que se pide medirlo), reintentos (coste de la llamada dividido por la tasa de éxito: 1,00 con 80 % de éxito = 1,25 por respuesta válida) y espera. Métrica propuesta: coste por tarea completada. Si hay conmutación automática entre proveedores, registrar el modelo y el proveedor servidos.
- **Fuente del concepto de «coste aterrizado»**: Walker (OpenRouter), 22/10/2026; declarada como publicación de un proveedor con datos propios, sin reproducir sus cifras (no contrastadas con un primario).
- Pendiente CI-RT-1 del Triaje (entrada `2026-10-30 (a)`) cerrado. Versión v139 → v140.

## v139 — 23 octubre 2026 · Cap. 22: licencias y precios de voz contrastados con fuentes oficiales; Sora 2 discontinuado

- **Sora 2**: según la documentación de OpenAI, modelos y API de vídeo cerrados el 24/9/2026; se retiran precios y duración y se presenta como ejemplo de caducidad.
- **Licencias** (fichas de Hugging Face): Kokoro-82M Apache 2.0; CogVideoX-2B Apache 2.0 pero **5B con licencia propia** (corrige el «Apache 2.0» genérico); Qwen3-VL Apache 2.0; Gemma 4 Apache 2.0 (prensa, por confirmar); XTTS-v2 con Coqui Public Model License (se quita el «open source» y el «Apache» de Coqui).
- **Precios de voz** con fuente oficial: tts-1 $15 y tts-1-hd $30 por M caracteres; ElevenLabs $40 y $80; transcripción gpt-4o-transcribe $0,006/min y gpt-transcribe $0,0045/min (whisper-1 ya no figura). Deepgram queda como secundaria.
- **faster-whisper**: «hasta 4× más rápido» y MIT, según su README.
- Versión v138 → v139.

## v138 — 23 octubre 2026 · F-03 contrastado: AIPD frente a evaluación de derechos fundamentales; Shida verificado

- **§21.11**: nota sobre la relación entre la AIPD (art. 35 RGPD) y la evaluación de impacto en derechos fundamentales (art. 27 AI Act): son distintas, la segunda solo la hacen ciertos deployers y, si hay AIPD, la complementa (art. 27(4)); el deployer usa la información del proveedor para su AIPD (art. 26(9)).
- **Verificado sin cambios**: Shida et al. (arXiv:2604.02652, 3/4/2026, gpt-oss-20b, 14,3 % → 71,4 %); calendario del art. 50 (50.1, 50.3 y 50.4 desde 2/8/2026; marcado 50.2 de sistemas anteriores hasta 2/12/2026).
- Versión v137 → v138.

## v137 — 23 octubre 2026 · Criterios de superación y caso de transferencia (Apéndice B); Módulo 1 ~5 h

- **Apéndice B**: nuevo recuadro «Cuándo das un módulo por superado» con criterios para preguntas F y C y para el entregable, y un caso de transferencia para los Módulos 1–4. Se declara que el manual aún no se ha probado con lectores reales (propuesta del autor).
- **Módulo 1**: el mapa decía ~4 h y la cabecera ~5 h; los Caps. 0–4 suman 280 min de lectura, así que ambos pasan a ~5 h.
- Versión v136 → v137.

## v136 — 23 octubre 2026 · Segunda pasada, tanda 3 (Cap. 7, 8, 9, 13, 14) y F-18 (estatus de los conceptos del autor)

- **Cifras sin fuente suavizadas o etiquetadas**: «80 % de los problemas RAG» (Cap. 7), heurística de fine-tuning 85 % / 1.000 ejemplos / 9–12 meses (Cap. 8, ahora «umbrales orientativos del autor»), «3-10×», «80 % de las tareas», «LoRA 90 % menos parámetros» y «90 % de los agentes» (Cap. 9), «92,78 % multi-turn» y «>99 % de consistencia» (Cap. 13), «60-80 % de usuarios» (Cap. 14).
- **Casos marcados como ilustrativos** (Cap. 8 y 14). Chakrabarti: «hasta un 23,1 %».
- **F-18**: la leyenda de marcas incorpora el estatus del concepto del autor (marco interpretativo, criterio de diseño, hipótesis, observación exploratoria) y cada uno de los 19 «Concepto del autor» lleva su etiqueta. Ninguno equivale a validación externa.
- **Cap. 12 y 19**: caso 99,8 %/23 % marcado ilustrativo; afirmaciones sobre el mercado de talento marcadas como apreciación del autor. Cap. 18 revisado sin cambios necesarios.
- Versión v135 → v136.

## v135 — 23 octubre 2026 · ALiBi y RoPE en la enciclopedia, contrastados con los artículos de BLOOM y Falcon

- **ALiBi**: BLOOM (Scao et al., 2022) y MPT lo usan; el informe de Falcon lo dice y señala que Falcon adoptó RoPE (confirmado en los PDF completos, no solo en el resumen).
- **RoPE**: se añade Falcon a la lista de modelos que lo usan, junto a GPT-J y PaLM.
- Versión v134 → v135.

## v134 — 23 octubre 2026 · §5.2b.3: las 40 entradas restantes de la enciclopedia contrastadas con los artículos

- **Contrastado con arXiv** (fecha de primera versión): Performer (30/9/2020; evalúa proteínas, no ADN), Persistent Memory (2/7/2019), Hierarchical Co-Attention (31/5/2016), Ring Attention (3/10/2023), Sparse Transformers (23/4/2019) y ALiBi (27/8/2021).
- **Años corregidos**: Memory-Augmented 2018 → 2019; Co-Attention 2018 → 2016; Compressive 2020 → 2019-2020; ALiBi 2022 → 2021-2022; Ring Attention 2024 → 2023-2024; GAT 2018 → 2017-2018; Cross-Modal 2021 → 2019-2021; Self-Attention 2017 → 2016-2017 (con nota: el concepto existía antes del Transformer).
- **Atribuciones corregidas**: Cross-Modal Attention ya no cita CLIP ni GPT-4V (CLIP son dos encoders con pérdida contrastiva; coherente con el Cap. 22); ALiBi ya no cita Falcon (no verificado); Performer ya no habla de ADN; Linear Attention ya no habla de robótica; StreamingLLM deja de prometer «chats infinitos» y de citar Mistral; Ring Attention ya no cita LLaMA-3.1/Gemini; RoPE ya no es «el estándar absoluto».
- **Entradas genéricas** (Self-Attention con Bias Aprendible y Gated Attention) marcadas como patrón sin artículo único.
- Versión v133 → v134.

## v133 — 23 octubre 2026 · §5.2b.3: la «enciclopedia de los 47 mecanismos» pasa a catálogo de 47 entradas

Origen: la matriz de la auditoría pedía revisar la «taxonomía de 47 mecanismos» del Cap. 5.

- **Título y rótulos** (índice, cabecera, subtítulo del visor): «los 47 mecanismos» → «47 variantes y técnicas»; nueva nota que explica que no son 47 mecanismos distintos (hay variantes, técnicas de posición y optimizaciones de implementación como FlashAttention o PagedAttention) y que la clasificación es del autor.
- **Años**: Strided y Fixed Pattern 2020 → 2019 (Sparse Transformers); Relative Positional 2019 → 2018-2019; FlashAttention 2023-2025 → 2022-2024.
- **Dot-Product con Temperatura**: se aclara que es una variante de escalado de los scores, no la temperatura de muestreo (Cap. 5.4); se retira «control de aleatoriedad en la decodificación».
- **FlashAttention, GQA optimizado e híbridas (2025-2026)**: se eliminan «memoria cuántica», «máximos históricos», «evolución definitiva», «expresividad perfecta» y «en todos los clústeres»; las ganancias se atribuyen a los autores y dependen del hardware.
- Versión v132 → v133. Comprobado el `<script>` del visor con `node --check` y que siguen siendo 47 entradas.

## v132 — 23 octubre 2026 · Segunda pasada, tanda 2: porcentajes sin medición (Cap. 1, 5, 6) y marca de agua (Cap. 4)

- **Cap. 1**: «determinan el 80 % de la calidad», «honesta para el 90 %» y «cubre el 95 % de las decisiones» pasan a regla práctica o juicio del autor, sin cifra.
- **Cap. 5**: «basta para el 90 % de los lectores» → «la mayoría»; la reducción del sesgo posicional en Gemini 2.0 y Claude 3.7 se fecha en 2025 y se declara no reverificada en 2026.
- **Cap. 6**: «HNSW por defecto… excelentes en el 95 % de los casos» → regla práctica sin cifra; «en la mayoría de los casos el problema está en el retrieval» → «con frecuencia».
- **Cap. 4**: el estado del marcado de agua de Anthropic se fecha a 20/08/2026 (no reverificado; ya hay modelos 5.5).
- Versión v131 → v132.

## v131 — 23 octubre 2026 · Segunda pasada, tanda 1: Web Semántica (Cap. 2), cifras sin fuente (Cap. 17–19) y Cap. 10

Origen: segunda pasada por capítulo de la auditoría externa (matriz de cobertura).

- **§2.5 (Web Semántica)**: «mejor diseñadas» → «más ambiciosas»; las cuatro razones del fracaso se declaran interpretación del autor, con otras lecturas posibles; el caso de `schema.org` se presenta como ejemplo que encaja, no como prueba; «obsoleta es peor que ninguna» → «puede ser peor».
- **Cap. 17–19**: «más del 60 % de las competencias» y «para el 80 % de las empresas» pasan a estimaciones o previsiones del autor; «perfiles más demandados» se declara observación sin datos de mercado; el crédito gratuito de las APIs ya no se cifra.
- **Cap. 10**: el caso de los cinco agentes (95 % → 92 % → 70-75 %) se rotula escenario ilustrativo con cifras supuestas; «evidencia directa» → «indicio» en consensus_decay_rate; las cifras de las encuestas de gobernanza (9 % / 90 %) se declaran no verificadas.
- Versión v130 → v131.

## v130 — 23 octubre 2026 · «Trendslop» (F-14) y alucinaciones/temperatura 0 (Cap. 0)

Origen: cruce completo de la auditoría externa (F-01 a F-18) con lo corregido; F-14 era el único hallazgo numerado sin atender.

- **§20.1 (conservadurismo estadístico)**: «produce el argumento estadísticamente más probable» y «subrepresentadas en cualquier modelo» pasan a tendencia (con el ajuste posterior y el muestreo como factores); la causa (máxima verosimilitud) se declara hipótesis del autor; la página de HBR, comprobada el 23/10/2026, se describe como cualitativa, sin cifras ni limitaciones; el cuadro «Concepto del autor» se suaviza igual.
- **Cap. 0 (alucinaciones)**: «consecuencia estructural inevitable… no un bug que pueda eliminarse» → ninguna técnica conocida las elimina por completo, pero se pueden reducir y detectar. Corrección del feedback del quiz del Cap. 5: temperatura 0 es «casi determinista», no determinista.
- Versión v129 → v130.

## v129 — 23 octubre 2026 · Cap. 22: modelos de imagen, vídeo, VLM abiertos y audio al día

Origen: pendientes del Cap. 22 (registro v126→v127).

- **§22.4.2 (imagen)**: se añaden FLUX.2 [dev] y [klein] 4B, Qwen-Image-2512 y Z-Image Turbo con licencias y fechas; aviso de que muchas licencias son no comerciales o con umbral de ingresos; SD 3.5 Large sigue siendo la última versión abierta de Stable Diffusion y FLUX 3 Image es solo API (fuente secundaria).
- **§22.6 (vídeo)**: lista reescrita (Sora 2, Veo 3.1, Kling 3.0, Seedance 2.0, Runway Gen-3 Alpha Turbo); se corrige que Kling no es «open»; precios y duraciones con fuente secundaria de febrero de 2026; la valoración de 2025 queda como tal.
- **§22.7 (VLM abiertos)**: filas Qwen3-VL y Gemma 4; nota sobre generaciones, VRAM aproximada, licencias a verificar y fallo de Llama 3.2 Vision en Ollama ≥ 0.30 (fuente secundaria).
- **Audio**: precios de TTS y Whisper API contrastados con una comparativa de 20/10/2026 (gpt-transcribe, ElevenLabs, Deepgram); WER de la tabla Whisper declarados órdenes de magnitud heredados; latencia de ElevenLabs marcada no verificada.
- Patrón 3 de §22.5: nombres de modelos actualizados. Cabecera del capítulo: fecha y alcance de la revisión.
- Versión v128 → v129 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v128 — 23 octubre 2026 · Búsqueda híbrida «recomendada» y garantía «cero desconocidos» del BPE a nivel de byte

Origen: hallazgos F-16 y F-17 de la auditoría externa, pendientes desde la v123.

- **Búsqueda híbrida (Cap. 4/búsqueda y §16784)**: «la arquitectura recomendada en producción» pasa a «un patrón muy extendido»; se añade que no es obligatorio y que se decide con evaluación sobre el golden dataset. La introducción del capítulo se matiza igual.
- **BPE a nivel de byte (§0.2.3b y cuadro comparativo)**: se aclara que «cero `<unk>`» significa que todo es representable, no que se represente bien o barato; se menciona que no todos los tokenizadores lo hacen. Se retira el «30-50 % más tokens» del español (sin fuente) y se corrige la causa: los 2 bytes de ñ/á cuentan poco porque los acentos comunes suelen fusionarse; el factor principal es el vocabulario sesgado al inglés.
- Versión v127 → v128 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v127 — 23 octubre 2026 · Apéndice A (costes) con precios de lista fechados y fuentes; Cap. 22 marcado como histórico

Origen: pendientes del registro v125→v126 (auditoría externa; repaso del Cap. 22 y del Apéndice A con fuentes primarias).

- **A.2**: tabla rehecha en **USD/M tokens** (antes decía «€» sobre precios en dólares), con modelos vigentes en octubre de 2026 de Anthropic, OpenAI, Google y DeepSeek, fecha de consulta (23/10/2026) y enlaces a las páginas oficiales. Las filas sin fuente verificada (embeddings, Llama alojado) se declaran «no verificado». Se advierte de los tramos y cambios de precio anunciados.
- **Aviso «Lo que esta tabla no captura»**: caché (2,5–10 % del input en lectura), batch (−50 %), recargos de residencia de datos y tokenizador (≈ +30 % de tokens desde Claude 4.7); los descuentos por volumen pasan a «según contrato, sin cifra».
- **A.1**: fórmula con precios de input y output distintos; ejemplo recalculado con Sonnet 5.5 (150 USD/mes; 225 con Sonnet 4.6); precio de embeddings declarado ilustrativo.
- **Calculadora**: precios separados de input y output (antes output = 4× input), modelos actualizados y retirada de una rama muerta (`arc==='razon'`); aviso de caché reformulado.
- **A.2b y A.3**: las cifras sin fuente (latencias, costes de GraphRAG/reranker/tool loop, «mejora recall 10–25 %», porcentajes neurosimbólicos de Escudero 2026) se declaran estimaciones del autor o no verificadas; nombres de modelos obsoletos sustituidos por familias.
- **Cap. 22**: avisos «sección histórica» en GPT-4V/4o y Gemini 1.x–2.0; la arquitectura de GPT-4V/4o y de Gemini deja de describirse como hecho; precio de $5/M y tokens por imagen declarados ilustrativos; precios de TTS y Whisper API fechados; sección de vídeo marcada como sin actualizar (mayo 2025).
- Versión v126 → v127 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v126 — 23 octubre 2026 · Experimento de convergencia como observación exploratoria (§20.1) y «70 %» del Cap. 15

Origen: pendientes del registro v124→v125 (auditoría externa, contrastada con el texto).

- **§20.1, «Convergencia multi-sistema»** (antes «Evidencia de segundo orden»; renombrado también en el índice de conceptos del autor): aviso de estatus (observación exploratoria, prueba informal de tres a cinco sistemas sobre un único objeto, sin anotación ciega ni protocolo publicado, con las explicaciones alternativas sin descartar y lo que haría falta para convertirla en evidencia); «reproducible» → «puede repetirse»; la ausencia de datos compartidos se matiza (las empresas comparten buena parte de las fuentes públicas); «evidencia de segundo orden» → hipótesis del autor; el caso narrativo pasa de «demostración directa» a «ilustración anecdótica».
- **Checkpoint del Cap. 20**: la pregunta 1 pasa de «explicación más precisa» a «lectura más prudente»; ya no afirma que los modelos no comparten datos de preentrenamiento.
- **Cap. 15**: el «70 %» deja de ser una cifra («en buena parte» / «en gran parte») y la nota lo declara regla práctica del autor, sin métrica definida ni estudio.
- Versión v125 → v126 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v125 — 23 octubre 2026 · Atención causal y cross-attention (Cap. 0 y §5.2b)

Origen: pendientes del registro v123→v124 (hallazgos de la auditoría externa contrastados con el texto).

- **Definición de atención** (glosario emergente, 3 apariciones), §0.1.5 y §5.2: «cada token mira a todos los demás» → cada posición pondera las que puede ver (todas, en un modelo bidireccional; solo las anteriores y la propia, en un decoder causal). Fila Self-Attention de la tabla de variantes con la misma precisión.
- **Demo interactiva de §0.1.5**: nuevo botón de modo «bidireccional (encoder) ⇄ causal (decoder)». En modo causal los tokens futuros se enmascaran y los pesos se renormalizan sobre los visibles («gato» solo ve «El» y a sí mismo). El texto de la demo ya no presenta la atención bidireccional como la de un LLM generativo.
- **§5.2b.2**: se retira «la cross-attention es el fundamento de… CLIP, GPT-4V y RAFT». Ahora: la base de la traducción encoder-decoder (T5, BART), de Whisper y de la condición por texto en difusión; entre los modelos de visión-lenguaje, Flamingo. CLIP no usa cross-attention (dos codificadores y pérdida contrastiva), LLaVA proyecta y concatena, la arquitectura de GPT-4V no es pública, y RAFT es una receta de fine-tuning, no un mecanismo de atención. Misma corrección en la tabla de la enciclopedia (fila «Fine-tuning / RAFT») y en el Cap. 22 (LLaVA ya no figura entre los que usan cross-attention).
- Versión v124 → v125 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v124 — 23 octubre 2026 · Proveedor y deployer en el AI Act (Cap. 16 y referencias)

Origen: punto pendiente del registro v122→v123. El manual decía que quien construye una aplicación sobre una API de LLM es «el deployer» y que los labs son «proveedores de la capa base». Contrastado con el texto del Reglamento (UE) 2024/1689 (arts. 2, 3.3, 3.4, 3.11, 25, 26, 53): quien desarrolla el sistema y lo pone en servicio con su nombre —también para uso propio— es proveedor de ese sistema; deployer es quien usa un sistema desarrollado por otro. Calificación dependiente de cada caso: el texto lo dice y recomienda revisión jurídica.

- **§16.2** reescrita: roles por sistema concreto (proveedor del sistema, deployer, proveedor del modelo GPAI, cambio de rol del art. 25, persona afectada), recuadro de implicación y test rápido de tres preguntas.
- **Clasificador de §16.1**: cuatro roles (proveedor del sistema, deployer, proveedor de modelo, cambio de rol); por defecto, «proveedor del sistema»; textos de cada rol corregidos (la «política de uso aceptable» no es una obligación del AI Act y se retira).
- **§4 (introducción)**, caso de RRHH de §16, **§16.3** (reparto de obligaciones de diseño/conformidad y de uso; «antes de agosto de 2026» sustituido por el calendario del Omnibus), **§16.4** (obligaciones del proveedor de modelo; información y contrato con el proveedor, art. 25.4), apartado de sesgo (arts. 10 y 26.4), tabla de roles del glosario de referencia («Co-proveedor» → «Cambio de rol»), entrada «Deployer» del glosario, quiz F3.2, resúmenes de §4 y §16 y mención en DocLang.
- **Alcance territorial** (apertura del Cap. 16 y tabla de marcos): «opera en la UE o procesa datos de ciudadanos europeos» (criterio del RGPD) → criterios del art. 2 del AI Act, con aviso de que el RGPD es otro régimen.
- Versión v123 → v124 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v123 — 23 octubre 2026 · Sobreafirmaciones, OWASP 2026 y enlaces de plantilla

Origen: pre-mortem y auditoría factual hechos por un asistente externo sobre la v122, contrastados punto por punto con el texto del manual (varios hallazgos eran ciertos, otros ya estaban corregidos o estaban exagerados; ver `taller/Registro_manual_v122_a_v123.md`). Esta versión corrige los siete puntos aceptados; el resto del informe queda como pendiente en el registro.

- **§21.1 y §21.10 (protocolo de 5 pasos) y quiz del Cap. 9**: la regla «delta ASR > 40 puntos = alineamiento superficial, no apto para criticidad 2+» pasa a «señal de alerta (heurística del autor)»; ya no se atribuye a Shida et al. La prueba de 10 prompts se llama «screening exploratorio» y se explica por qué no basta (IC 95 % de ±30 puntos; 1/10 → 5/10 da p ≈ 0,14, Fisher). Los objetivos ASR < 20 % / < 5 % se marcan como heurística del autor.
- **§11.3**: nuevo recuadro «Matiz (2026-10)»: la tabla de precisión mínima es el marco operativo del autor, no un umbral legal; «Obligatorio» significa «lo exige este marco». Mapa del Cap. 3: mismo aviso y el golden dataset de ≥20 pares se presenta como mínimo para arrancar.
- **Cap. 16 (cabecera)**: se retira «el AI Act no inventa los niveles, los codifica»; los niveles 1–4 son del autor y la correspondencia con las categorías legales es orientativa.
- **Cap. 10 (aviso inicial)**: «es la causa principal del fracaso silencioso» → «un riesgo central —y fácil de pasar por alto—».
- **§9.1 y §20.1 (ARC-AGI-3)**: resultados fechados (marzo de 2026); la causa estructural y la diferencia «de tipo» pasan a hipótesis del autor; «demuestra» → indicio. El título del recuadro de §20.1 cambia de «evidencia» a «indicio» (índice de conceptos incluido).
- **Cap. 22**: la frase «la mayoría de aplicaciones…» se sustituye por una formulación sin cuantificador; los modelos nombrados se declaran ejemplos de 2023–2024. **Pendiente**: repaso completo del capítulo con fuentes primarias.
- **§21.8**: mapa OWASP actualizado a la edición 2026 (anuncio del 1/09/2026). IDs fijados solo para LLM01–03; Hidden Context Exposure sustituye a System Prompt Leakage; Excessive Agency sube al puesto 3; recuadro con lo verificado y lo no verificado. Referencia del Cap. 21 actualizada.
- **Enlaces**: 3 enlaces al CHANGELOG apuntan a `github.com/wontolla00/Comprender_la_IA`; los 4 botones a notebooks inexistentes (`your-repo`) se sustituyen por una nota (el código está en el bloque siguiente).
- Versión v122 → v123 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`. `README.md`: tamaño corregido (~2,9 MB) y Cap. 22 situado en el Módulo 6, como en el HTML.

## v122 — 16 octubre 2026 · Cómputo en inferencia: generar y elegir (§9.7b) y tres matices

Origen: pendientes del triaje CI-IT-1 (docx de Chawla, `2026-10-12 (d)`), CI-DM-1 (Letourmy, `2026-10-12 (c)`), CI-MC-1 (Fernandes et al.,
`2026-10-12 (f)`) y CI-FO-1 (guía «Agents, Loops, Graphs», `2026-10-12 (e)`). Los primarios se leyeron el 16/10/2026 antes de citar; las
cifras del docx de Chawla y de los resúmenes divulgativos no entran. Detalle en `taller/Registro_manual_v121_a_v122.md`.

- **§9.7b** (nuevo, `id="s97b"`, con entrada de índice, nivel «profundidad»), tras §9.7: marco generación paralela/secuencial y quién elige;
  tabla de cinco técnicas con la evidencia y sus límites (Wang, Loo, Gao, Huang, Yao, Snell, DeepSeek, Gema); matiz del «14×» de Snell
  (vale con éxito no trivial del modelo pequeño); Sprague (la cadena de pensamiento ayuda sobre todo en matemáticas y lógica); recuadro
  «Regla de diseño: primero la señal de verificación» (presentada como regla del manual, no como resultado de un estudio) y recuadro de límites.
- **§13.2** y **§13.7**, al final: recuadros «Matiz (2026-10)» con dos casos fechados: OpenAI (29/01/2026, evaluaciones que comparan el resultado
  de la SQL y no el texto) y Anthropic (03/06/2026, la precisión offline derivó de ~95 % a ~65 % en un mes por documentación sin mantener), con salvedades.
- **§14.2b**: recuadro «Matiz (2026-10) · Rendir más no es calibrar mejor» (Fernandes et al., preprint exploratorio, sin lenguaje causal).
- **§8.8b** y **§10.4b** (CI-FO-1): el verificador recibe el output y el criterio, no el historial de razonamiento (contexto fresco); la salida 1
  exige un evaluador distinto del agente; nuevo párrafo sobre la tasa de aprovechamiento (salidas conservadas entre generadas). La comprobación de
  «aristas falsas» ya estaba en §8.8b bloque 1, sin cambio.
- Versión v121 → v122 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`; índice 442 → 443 entradas.

## v121 — 16 octubre 2026 · Medir también tiene que ser reproducible (§4.3)

Origen: artículo «Faites-vous trop confiance à ChatGPT ?» (veille del 16/10) y, a través de él, el preprint «Invisible to the Machine»
(Pitenin, arXiv:2608.07069), leído completo. Veredicto del triaje (`2026-10-16 (a)`): **Integrar, en pequeño**; las cifras de
visibilidad de locales y el relato de la «flauta de Hamelín» del artículo no entran. CI-AV-1 cerrado. Detalle en
`taller/Registro_manual_v120_a_v121.md`.

- **§4.3**, al final: recuadro «Matiz (2026-10)» sobre la reproducibilidad de la *medición* (repetir, reformular, comparar entre
  sistemas, validar el instrumento de extracción), con el caso del preprint y sus límites explícitos (sin revisión por pares, de un
  proveedor del sector, observacional, una región, API con búsqueda).
- Versión v120 → v121 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v120 — 15 octubre 2026 · La inyección que se copia (§21.5.1)

Origen: infografía y post «L'injection de prompt devient un ver» (veille del 14/10), contrastados con el informe primario de
OpenAI («Self-replicating prompt injections exist», 25/09/2026). Veredicto del triaje (`2026-10-14 (c)`): **Integrar, en pequeño**;
la infografía y sus cifras no entran como contenido. CI-WM-1 cerrado. Detalle en `taller/Registro_manual_v119_a_v120.md`.

- **§21.5.1**, tabla de canales de salida: una fila más, «La salida del agente, leída por otro agente» (la autorreplicación: lo
  que un agente escribe es la entrada de otro), con su mitigación.
- **§21.5**, tras el Caso 4: recuadro «Matiz (2026-10)» con el hallazgo de OpenAI (laboratorio, puntos de control internos, sin
  incidente ni tasas), el antecedente Morris II (arXiv:2403.02817, 2024) y por qué la regla de §21.4 no cambia. Dos entradas
  más en la bibliografía del capítulo.
- Versión v119 → v120 en `<title>`, barra superior, `README.md`, `CHANGELOG.md` y `CLAUDE.md`.

## v119 — 14 octubre 2026 · «Una petición MCP, paso a paso» (§10.10.1b)

Origen: infografía y post «MCP in One Request» (veille del 14/10), contrastados con la especificación MCP en primario
(revisión 2026-07-28, y 2025-11-25 para el handshake anterior). El esquema se descartó como contenido (cliente que
«descubre servidores» y enruta, flujo con estado previo a 2026, servidor que «ejecuta de forma segura», resultado como
evidencia anclada, sin prompts, transportes ni autorización); la idea de una explicación de punta a punta se rehízo y se
incorporó. Detalle en `taller/Registro_manual_v118_a_v119.md`.

- **§10.10.1b** (nuevo, con entrada de índice; `id="s10101b"`) entre §10.10.1 y §10.10.2: actores (host, cliente 1:1,
  servidor, modelo, persona), la petición en ocho pasos, tabla de las tres primitivas (herramientas: modelo; recursos:
  aplicación; prompts: persona) con lo que exige el spec, recuadro de tres correcciones al esquema habitual, simulador
  de cuatro pestañas (recorrido con revisión/transporte/escenario, dos revisiones con matriz de compatibilidad, quién
  controla qué con test, capa de confianza con cinco controles) y recuadro de revisión con insignia «caduca rápido».
  Fuente editable: `taller/widget_mcp_peticion.html`. El marco ajusta su altura al contenido y sigue el modo oscuro del manual
  (`body.dark`); suelto, usa el del sistema y tiene un botón para cambiarlo.
- **§10.9.4**, «Matiz (2026-09)»: una línea más con el segundo caso de la puerta verificable (Zhang et al.,
  arXiv:2609.35738), sin cifras y con salvedades (CI-HL-1; el método se describe según la extracción del PDF).

## v118 — 12 octubre 2026 · Simulador de caché KV y de prefill/decode (§5.7d)

Origen: tres piezas de veille del 12/10 (infografía «How LLMs Actually Generate Text», docx «How LLM Inference Works, Clearly
Explained» y un simulador HTML sobre KV cache y prefill/decode). Las dos primeras se descartaron como contenido; el simulador
se rehízo y se incorporó. Detalle en `taller/Registro_manual_v117_a_v118.md`.

- **§5.7d** gana, tras el apartado «El techo cuantitativo» y antes del recuadro de overhead-bound, un párrafo de enlace y un
  simulador con dos pestañas: caché KV (por token, total, frente a la memoria libre tras los pesos, con cabezas K/V para ver el
  efecto de GQA) y prefill frente a decode (TTFT, ITL, intensidad aritmética frente al punto de equilibrio, cuello de botella
  calculado, gráficos de TTFT e ITL, simulación). Presets con las arquitecturas publicadas de Llama-2-7B, Llama-3-8B y Llama-3-70B;
  hardware con las fichas de NVIDIA (H100 con los TFLOPS densos, coherente con el aviso de sparsity del propio apartado).
  Fuente editable: `taller/widget_kv_prefill_decode.html`. Sin `id` nuevo ni entrada de índice.

## v117 — 12 octubre 2026 · Ejemplo interactivo de retropropagación (§0.1.3)

Origen: infografía, post y versión HTML «How Backpropagation Works» (Tech with Mak), recibidos el 12/10/2026;
el autor decidió incluirlo como referencia visual. Después (mismo día) pidió cifras propias: el ejemplo del manual usa
x=1, y=2, w=(1, 3), v=(−2, 1) y no cita a Tech with Mak (sin cambio de versión). Detalle en `taller/Registro_manual_v116_a_v117.md`.

- **§0.1.3** gana, tras el simulador de la neurona y antes de §0.1.4, un párrafo de enlace (retropropagación y
  descenso del gradiente, ambos con glosario emergente) y un simulador de cuatro pasos sobre una red de una
  entrada, dos unidades ReLU y una salida lineal: pasada hacia delante, gradientes con la regla de la cadena,
  actualización con tasa de aprendizaje η ajustable y nueva predicción. Todo se recalcula desde η, de modo que
  con η = 0,15 o 0,5 la pérdida sube y el simulador lo dice. Fuente editable: `taller/widget_retropropagacion.html`.
- El ejemplo numérico es el de la infografía original (adaptado, con la fuente en el pie del simulador); la
  versión HTML original se rehízo: corregida la notación, dibujada la red y calculados con η los pasos 3 y 4.
  Sin `id` nuevo ni entrada de índice.

## v116 — 30 septiembre 2026 · Quién describe la arquitectura de un asistente comercial (§10.4)

Origen: un post de LinkedIn del 30/09 con el esquema de arquitectura de Muse (Meta), obtenido
preguntándole al propio asistente. Detalle en `taller/Registro_manual_v115_a_v116.md`.

- **§10.4** gana, al final de la sección y antes de §10.4b, un recuadro que trata los esquemas de
  arquitectura extraídos de la autodescripción de un asistente como hipótesis y no como documentación:
  separar lo confirmado por el proveedor de lo declarado por el asistente, y diseñar la gobernanza contra
  lo observable (llamadas, permisos, registros; §10.6 y §12.6). Enlaza con LLM07 (§21.8) y §10.5c. El caso de
  Muse se cita con su fecha: el comunicado de Meta (abril de 2026) solo confirma subagentes en paralelo.

## v115 — 30 septiembre 2026 · Trendslop (§20.1) e IMD sobre confianza y previsión (§20.3b)

Origen: dos piezas de veille del 30/09 (un post sobre Asimov y los problemas de la IA, y un artículo en
francés sobre prospectiva y literatura). Detalle en `taller/Registro_manual_v114_a_v115.md`.

- **§20.1** gana un párrafo con la medición reciente del *trendslop* (Romasanta, Thomas y Levina, HBR,
  marzo 2026): siete modelos convergen en las mismas estrategias de moda incluso al reformular o pedir
  pros y contras. El detalle procede de la cobertura de Fortune; el texto declara que no se contrastó
  con el artículo completo.
- **§20.3b** gana un párrafo con el experimento de IMD (Parra-Moyano, Reinmoeller y Schmedders, HBR,
  julio 2025): cerca de 300 directivos, previsión del precio de Nvidia; quien consultó a ChatGPT quedó más
  confiado y acertó menos que quien discutió con colegas. Contrastado con el artículo de HBR.

## v114 — 30 septiembre 2026 · Contrato de embedding (§2.4) y corrección de memoria MoE (§5.7b)

Origen: veille del 30/09 (handbook de embeddings de techNmak y guía de MoE en inferencia). Las otras
piezas del lote (LoRA, KV cache, 15 conceptos, Jev 10 pasos, U-Net) ya estaban cubiertas o triadas.
Detalle en `taller/Registro_manual_v113_a_v114.md`. v113 (nota de matiz en §10.9.4) está en
`taller/Registro_manual_v112_a_v113.md`.

- **§2.4** gana un recuadro "Un vector solo significa algo junto con quien lo produjo": prefijos de
  consulta/documento (E5, Nomic; BGE-M3 no los necesita), pooling, normalización y métrica (coseno =
  producto punto solo con norma unitaria) y preprocesado. Prefijos y pooling verificados contra las
  fichas de Hugging Face de `multilingual-e5-large` y `nomic-embed-text-v1.5`.
- **§5.7b**: corregida una contradicción interna. El recuadro "La trampa del titular" decía que
  DeepSeek-V3 (671B) "cabe en hardware accesible" a 4 bits; son ≈335 GB solo en pesos. Ahora
  distingue cómputo (activos) de memoria (residentes) y remite a §5.7g, coherente con la viñeta
  "Memoria total elevada" de la propia sección.

## v112 — 28 septiembre 2026 · Cardinalidad variable en clasificación (§12.4b)

Origen: nota técnica académica ("Les modèles de décision structurée, Jev", Julien Perez, EPITA,
26 sept. 2026) — no material de proveedor ni periodístico, a diferencia de dos fuentes anteriores
sobre el mismo producto ya registradas en `taller/Triaje_fuentes_externas_2026.md`. Detalle técnico
completo, incluida la verificación de balance de etiquetas, en `taller/Registro_manual_v111_a_v112.md`.

- Nueva subsección §12.4b "Cardinalidad variable: cuando el número de opciones no está fijado en
  el entrenamiento" — la fila que faltaba en la tabla existente entre "clasificador especializado"
  (categorías fijas) y "LLM generativo" (contexto abierto): puntuación de candidatos cuyo número
  varía por llamada, sin reentrenar (proyección d→1 por candidato en vez de d→n fijo).
- Cita Laya (`github.com/NandhaKishorM/laya`, ModernBERT-large, código abierto), verificado antes
  de citar, en vez de depender solo de las cifras de rendimiento de Jev/TypeSafe (sin verificación
  independiente, misma cautela que el resto del manual — §20.6).
- Grounding en el propio corpus: el reranker CrossEncoder de HyperRAG ya resuelve este problema en
  producción, sin haberlo nombrado así hasta ahora.
- Entrada nueva en el índice temático interactivo (categoría "arquitectura").
- Corrección incidental: `Fase_0_Onboarding.html` apuntaba a un nombre de archivo versionado
  (`Comprender_la_IA_2026_v108.html`) que no existe en este repositorio — corregido a `index.html`
  en los dos enlaces, consistente con la convención de este repo (el archivo vivo se llama
  `index.html`; solo `archivo/` usa nombres versionados).

## v110–v111 — septiembre 2026 · sin registro detallado

Estas dos versiones existieron en la copia de trabajo local antes de esta sesión de sincronización,
con snapshots conservados en `archivo/`, pero sin una entrada de changelog que documente qué
cambió en ninguna — hueco anterior a esta sesión, señalado aquí en vez de completado con
contenido inventado.

## v109 — septiembre 2026 · Revisión post-auditoría

Correcciones derivadas de la auditoría externa por dimensiones (rigor, coherencia pedagógica, aplicabilidad, lenguaje, navegabilidad, cobertura, adecuación al perfil).

**Limpieza de andamiaje editorial**
- Retirados del HTML los rótulos de maquetación en inglés del laboratorio de tokenización (`CRITICAL TECH NOTE SECTION`, `LEFT: SIMULATOR`, `RIGHT: THEORETICAL SUMMARY & EVOLUTION`, `BOTTOM: FULL PIPELINE`) y traducidos al español los botones y títulos visibles del widget (Carácter, Palabra, Subpalabra, Nivel de byte, Texto en bruto).
- Las notas de versión `vNN:` incrustadas en el código pasan a este changelog (sección final). Los marcadores estructurales de sección se conservan sin la referencia de versión.
- Retiradas del texto visible las etiquetas "NUEVO en v22/v53", "Frontera de investigación — v33/v36/v37", "Extensión v30" y la promesa caducada de migrar contenido "en v26".
- El banner del modo núcleo ya no afirma un número fijo de secciones plegadas (decía 33; el script pliega 39).

**Navegación e índice**
- Eliminada la entrada duplicada de §12.6 en el índice (aparecía dos veces con anclas distintas, una antes de 12.1).
- §10.9 (memoria persistente) y §10.10 (MCP/A2A) vuelven físicamente al Capítulo 10, antes del cierre del capítulo y del checkpoint del Módulo 2; antes aparecían tras la portada del Módulo 3.
- §9.6 marcada como 💡 Avanzado en índice y título; 5.7d, 5.7e y 5.7g marcadas como "Avanzado · Infraestructura" y 5.7g reclasificada de 📘 a 💡 en el índice.
- El mapa del Cap. 5 separa "Decidir qué modelo usar" (5.7b, 5.7c, 5.7f) de "Servir modelos propios" (5.7d, 5.7e, 5.7g), con indicación explícita de que quien integra vía API puede saltar el segundo bloque.
- Recuento del índice actualizado (442 entradas).

**Glosario**
- Reordenado alfabéticamente de verdad: ~20 entradas estaban en letras equivocadas (Zero-shot, GRPO, Phantom data bajo "C"; Artefacto operativo y Cuantización bajo "T-Z"; LightRAG bajo "H"; YaRN, MMR, Expansión de consulta bajo "R"…). Barra de letras ampliada con J, O, Y, Z.
- Fusionada la entrada duplicada de GRPO.
- Corregido un error de marcado: la entrada "Golden Dataset" no se cerraba y anidaba dentro "Indexación jerárquica" y "GQA".
- Normalizadas siete entradas en formato antiguo (ASR, FRR, JailbreakBench, OCR Poisoning, Sycophancy, LLM Salting, Deriva de identidad) y retirada su etiqueta "★ nuevo", que se confundía con la marca ★ de concepto del autor.
- La tabla de equivalencias autor ↔ estándar pasa al final del glosario (antes separaba la barra de letras de las entradas).
- Recuento real: 111 términos (antes "110+").

**Rigor y referencias cruzadas**
- §4.5: "Módulo 3 (Capítulos 16 y 17)" → Cap. 14 (gobernanza) y Cap. 16 (AI Act), con enlaces.
- Glosario "OCR Poisoning": remitía a Cap. 21.4; corregido a 21.3.
- JailbreakBench atribuido a Chao et al. (2024), no a Shen et al.; ImgTrojan a Tao et al. (2024), no a Chen et al.
- Cap. 21: retiradas dos cifras de ASR con referencias arXiv que no se pudieron localizar (2512.67890, 2511.34567) y la cifra de ">90% (estimado)"; la cifra de 85% atribuida a ImgTrojan (que mide envenenamiento de entrenamiento, no inyección tipográfica) se sustituye por FigStep como referencia del ataque tipográfico.
- Cap. 21, caso Bing/Sydney: el 82,1% de ASR no es una medición sobre Sydney; se aclara su origen y se documenta la respuesta real (límite de 5 turnos/sesión y 50/día).
- Cap. 21, tabla CNIL reescrita como "AI Act, RGPD y CNIL: qué obligación es de quién": no existe registro ante la CNIL desde 2018 (Art. 30 RGPD es un registro interno); el plazo de 72 h es del Art. 33 RGPD, no del Art. 73 AI Act; la sanción de 35 M€/7% se reserva a prácticas prohibidas (resto: 15 M€/3%; RGPD Arts. 30/33/35: 10 M€/2%); el "<2 minutos" de parada se identifica como criterio de diseño del manual, no plazo legal; los 6 meses de logs se anclan al Art. 26.6.

**Cobertura: Capítulo 21 ampliado**
- Nuevas secciones 21.4–21.8: inyección de prompt indirecta; exfiltración y "tríada letal" (con el caso EchoLeak, CVE-2025-32711); seguridad de agentes y MCP (tool poisoning, rug pull, shadowing, flujos tóxicos, confused deputy); seis patrones de diseño defensivo (Beurer-Kellner et al., 2025; Dual LLM; CaMeL); mapa OWASP Top 10 para LLM (2025) → secciones del manual.
- Secciones existentes renumeradas 21.9–21.12; protocolo de 5 pasos ampliado con el vector de inyección indirecta; referencias ampliadas.
- Cap. 21 pasa de 💡 Avanzado a 📘 Recomendado para sistemas que recuperan contenido externo o usan herramientas.

**Tiempos**
- Las tarjetas de ruta indican ahora "h de lectura" junto al calendario real (p. ej. "~30 h de lectura · 10–20 semanas a ritmo real"), coherente con la sección "Cuánto tiempo".

## Notas editoriales retiradas del HTML (anteriores a v109)

- v98: añadido un cuarto concepto transversal (Patrón sándwich / Capa 2) a este callout. Cierra el pendiente "tres conceptos transversales al glosario" del análisis externo de portada (post #18, 2026-09) — el texto original de ese análisis nunca se guardó y no era recuperable; el callout preexistente (ya presente en v88, anterior al propio análisis) no era la pieza pendiente. Candidato elegido por frecuencia real (84+ menciones de "patrón sándwich", 22 de "Capa 2") y por ser el único de los cuatro sin localizador en este Módulo 0 pese a ser el concepto más citado transversalmente del manual (seguridad, agentes, RAG, gobernanza).
- v93: "El mapa rápido" se movió al umbral del Módulo 3 (justo antes de "El mapa de complejidad"), donde el lector ya sabe qué es el Módulo 3 y puede usar el desglose fino que sigue. Aquí queda solo el puntero.
- v93: contenido movido aquí desde el Módulo 0 ("El mapa rápido"), con la frase de cierre reescrita porque ahora señala hacia abajo, no hacia un módulo futuro.
- RUTAS POR PROYECTO — movidas en v91 a la puerta de modo consulta, junto al índice por tarea (estaban antes del título del manual)
- HOOK TÉCNICO — subido a la portada en v91 (antes vivía dentro del Módulo 0, detrás del índice)
- v91: el índice completo (425 entradas) pasa a estar plegado por defecto. No se movió ni se perdió ninguna entrada — deja de ser un peaje de ~460 líneas entre la portada y el primer contenido, y sigue siendo un destino de un clic desde la barra superior. Sin JS: elemento details/summary nativo, los enlaces directos a #indice siguen funcionando.
- HOOK TÉCNICO — movido a la portada en v91 (era el mejor gancho del manual y estaba enterrado bajo el índice)
- v91: las tres vistas redundantes de ruta (por módulo, tabla de prerrequisitos, Ruta MVP detallada) pasan a estar plegadas bajo un solo desplegable. El propio texto reconocía dos veces que "las tres describen las mismas rutas a distinto nivel de zoom": ahora se leen así, en un solo sitio, en vez de como tres bloques consecutivos que el lector cree obligatorios. Ninguna entrada se movió ni se perdió; los anclajes #prerrequisitos-perfil y #ruta-mvp-detalle siguen funcionando.
- v91: la advertencia transversal de entropía acumulada se movió al umbral del Módulo 2, donde el lector ya tiene el vocabulario para usarla. Aquí queda la tesis en dos frases sin jerga: siembra la idea sin exigir saber qué es un agente.
- v91: nota terminológica duplicada retirada. Decía lo mismo que la advertencia transversal (ahora en el umbral del Módulo 2, donde su nota terminológica quedó integrada), y su frase "los dos siguientes párrafos son una vista anticipada" ya no correspondía a nada: los párrafos que describía estaban por encima, no por debajo.
- v91: advertencia transversal movida aquí desde el Módulo 0. Su contenido exige saber qué es un agente y un pipeline de razonamiento — conocimiento que el lector tiene al llegar aquí y no tenía en la página 1. En el Módulo 0 queda la misma tesis en dos frases sin jerga.
- v51: caso REAP/destilacion/MTP
- v51: regresion simbolica
- v51: Robodebt
- v51: escalera de verificadores
- v51: E0-E4 (MATOS IA)
- v51: arnes MMLU
- v51: mini arbol tests
- v51: verificacion vs descubrimiento
- v51: A0-A4 y regla de no compensacion
- v51: antipatron compliance promediado
- v51: fallback silencioso MTP
- SECCIÓN 5.5e — Erosión de contexto: la degradación longitudinal (v30) Insertar entre 5.5d y 5.6
- SECCIÓN 9.10 — IA NEUROSIMBÓLICA: EL PUENTE DE VUELTA (v29)
- SECCIÓN 13.14 — CRÍTICA MULTI-MODELO: INTERSECCIÓN VERIFICADA (v28)
- SECCIONES 13.11-13.13 — RAGAS EN PROFUNDIDAD + GROUND TRUTH + RED TEAMING (v27)
- CAP 22 — MULTIMODALIDAD (NUEVO EN v22)
- ÍNDICE TEMÁTICO (NUEVO v22)
- ENTREGABLE MÓDULO 2 — v5
- ENTREGABLE MÓDULO 3 — v5
- CUÁNTO TIEMPO — comprimido en v4
- CÓMO ESTÁ ESCRITO — comprimido en v4
