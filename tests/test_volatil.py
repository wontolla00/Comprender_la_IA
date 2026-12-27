"""F5: (1) enlaces núcleo↔volátil↔volátil válidos; (2) ningún texto de v189 se pierde: cada párrafo/celda/título de v189
aparece en núcleo+volátil, salvo las ediciones declaradas en EDITADOS; (3) cada data-vida tiene id y sello; (4) ids únicos."""
import re, subprocess, sys, pathlib, html
raiz = pathlib.Path(__file__).resolve().parents[1]; b = raiz / "build"
r = subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(b / "index.html")], capture_output=True, text=True)
if r.returncode: print(r.stdout, r.stderr); sys.exit(1)
idx = (b / "index.html").read_text("utf-8"); orig = (raiz / "archivo" / "Comprender_la_IA_2026_v189.html").read_text("utf-8")
paginas = {p.stem: p.read_text("utf-8") for p in (b / "volatil").glob("*.html")}
ids = lambda t: re.findall(r'\sid="([^"]+)"', t)
err = []
todos = {"index": idx, **{"volatil/" + k: v for k, v in paginas.items()}}
for n, t in todos.items():
    d = [i for i in set(ids(t)) if ids(t).count(i) > 1]
    if d: err.append("ids repetidos en %s: %s" % (n, d[:5]))
# 1 · enlaces entre archivos
ids_por = {n: set(ids(t)) for n, t in todos.items()}
def resolver(origen, href):
    base, _, frag = href.partition("#")
    if base == "": destino = origen
    else:
        p = (pathlib.PurePosixPath(origen).parent / base); partes = []
        for s in p.parts:
            if s == "..": partes.pop()
            elif s != ".": partes.append(s)
        destino = "/".join(partes); destino = destino[:-5] if destino.endswith(".html") else destino
    return destino, frag
for n, t in todos.items():
    org = n if n == "index" else n + ".html"
    for m in re.finditer(r'href="([^"]*#[^"]*)"', t):
        h = m.group(1)
        if h.startswith("http"): continue
        dest, frag = resolver(org if n != "index" else "index.html", h)
        dest = "index" if dest in ("index", "index.html", "") else dest
        if dest == "index.html": dest = "index"
        if frag and dest in ids_por and frag not in ids_por[dest]:
            # un id que no existe en ningún sitio ya fallaba en v189: solo cuenta si existe en otro archivo
            if any(frag in s for k, s in ids_por.items() if k != dest): err.append("enlace a archivo equivocado en %s: %s" % (n, h))
# 2 · conservación del texto
INLINE = r"(?:a|strong|em|b|i|span|code|u|mark|sup|sub)"
tx = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"</?%s\b[^>]*>" % INLINE, "", re.sub(r"<(?!/?%s\b)[^>]+>" % INLINE, " ", s)))).strip()
def unidades(t):
    t = re.sub(r"<(script|style)\b.*?</\1>", "", t, flags=re.S)
    return [tx(m) for m in re.findall(r"<(?:p|li|td|th|h[1-6]|strong|summary|figcaption|button|label|option|span)\b[^>]*>(.*?)</(?:p|li|td|th|h[1-6]|strong|summary|figcaption|button|label|option|span)>", t, re.S) if len(tx(m)) > 25]
union = tx(idx + " ".join(paginas.values()))
EDITADOS = ("El AI Act europeo (en vigor desde agosto 2024;", "Lección de diseño:", "Lo que un agente escribe —la respuesta a un correo", "Actualización (agosto 2026): el Digital Omnibus cambia el calendario",
            # cabecera del Cap. 16 (decisión del autor, 07/12/2026): título, subtítulo y etiquetas que describían el capítulo antiguo
            "· señalización normativa actualizada", "Cap. 16 — AI Act en la práctica", "Con el sistema técnicamente maduro, el Cap. 16 cubre", "Qué te obliga a hacer la regulación, cuándo",
            # cifras de horas del Módulo 3 calculadas por el build (07/12/2026): ver manual/informes/f5-cifras-de-tiempo.md
            "~7 h · Obligatorio Nivel 2+",
            # etiqueta de la cabecera del Apéndice D (decisión del autor, 07/12/2026): la caja que anunciaba la revisión de enero 2027 viaja a las páginas volátiles de D.1 y D.2
            "⚠️ Alta caducidad — revisar enero 2027",
            # número de versión del pie, subido a v190 con el refactor (08/12/2026)
            "Comprender la IA · Edición 2026 v189",
            # v191 (08/12/2026): tiempos de módulo y de ruta completa calculados por el build (palabras / ritmo)
            "~5 h · Obligatorio todos los perfiles", "~8 h · Ingeniero / Arquitecto", "Sesiones de 45–60 minutos, dos o tres veces por semana", "El manual completo son 4–5 meses", "⏱ ~20 h de lectura", "⏱ ~12 h de lectura", "⏱ ~30 h de lectura", "⏱ ~8 h de lectura")
# v195 (08/12/2026): correcciones del Cap. 0 aprobadas por el autor: remisiones con «§0.», cifras de tokenización retiradas (recuadros fundidos), notas de proceso retiradas (texto en taller/Registro_manual_v194_a_v195.md), objetivos de la cabecera
EDITADOS = EDITADOS + ("por qué un LLM predice en lugar de \"saber\"", "las tres causas estructurales", "Los tres sistemas de 2.2", "Este es también el mecanismo exacto detrás del \"coste multilingüe\"", "💡 Nota de Corrección Técnica", "BPE a nivel de byte (Byte-Level BPE)", "Al mapear el texto directamente a secuencias de bytes UTF-8", "Se garantiza un vocabulario compacto inicial", "Contribuye al sobrecoste multilingüe", "⚠️ Simulación ilustrativa", "🔧 Esto afecta directamente a tus decisiones de ingeniería (tokens)", "Idiomas no occidentales", "Los números y fechas se tokenizan de forma impredecible", "El límite de contexto es en tokens", "Por qué la tabla ya no lleva porcentajes", "Solo dentro del marco de sus datos (ver Vulcano", "Lo que en 4.6.1 llamamos", "El entrenamiento consiste en un ejercicio masivo", "La paradoja de 4.6.2", "Predicción estadística, tokens, no-determinismo, alucinaciones y trazabilidad — en 60 minutos")
# v196 (08/12/2026): correcciones del Cap. 1 aprobadas por el autor (texto sustituido o retirado en taller/Registro_manual_v195_a_v196.md)
EDITADOS = EDITADOS + ("· incl. 1.6b LoRA/RAFT + 1.8 RAFT en profundidad", "Reemplaza el diagrama estático.", "tamaño (256-512 tokens) y overlap (10-15%).", "arXiv 2409.04701. Implementación de referencia", "(Nota de numeración: esta sección puente", "💡 El ratio distractor-oráculo importa", "~80% de ejemplos con distractores", "Puedes describir la arquitectura de un sistema RAG", "1.x Ejercicio práctico")
EDITADOS = EDITADOS + ('"Gato" y "perro" tienen valores similares', "Mismo concepto, distinto vocabulario", "Mismo concepto, distinto idioma", "La tabla anterior asume una dimensión fija", "Circula desde 2024 una narrativa", "La tercera fila merece énfasis")  # v202
EDITADOS = EDITADOS + ("Top MTEB multilingüe, open source", "API lista, buena calidad, bajo coste", "Sin envío de datos a APIs externas")  # v203-v204
EDITADOS = EDITADOS + ("Si la calidad es una distribución, la pregunta operativa inmediata", "¿El retrieval recuperó los documentos relevantes?")  # v205
EDITADOS = EDITADOS + ("⬠ El pentágono del modelo efectivo: manda el lado más bajo",)  # v206
EDITADOS = EDITADOS + ("0–1 Umbral orientativo: >0.75 para producción", "Alto riesgo de alucinación")
EDITADOS = EDITADOS + ("Un caso con fecha: cómo escala Anthropic el marcado en Claude 2026-08", "El 2 de agosto de 2026 —la fecha en que el Art. 50.2 del AI Act empieza a aplicarse", "Es el mismo patrón de las tres familias de mecanismos descritas arriba, con las fechas pue")  # v215 (reescrito el 11/12/2026, ver taller/Registro_manual_v214_a_v215.md)
EDITADOS = EDITADOS + ("El trabajo de Liang et al. (Patterns, 2023",)  # v216 (11/12/2026, ver taller/Registro_manual_v215_a_v216.md)
EDITADOS = EDITADOS + ("MLA reduce KV cache 5–13×", "Multi-head Latent Attention: comprime K,V a espacio latente. Reduce KV cache", "Fenómeno \\\"lost in the middle\\\"", "5–13× menos memoria de KV cache", "Incorporado en el preentrenamiento", "Cuando haces fine-tuning, no reescribes el modelo. Inclines", "La técnica estándar en 2024–2026. 1–10% de parámetros", "Muy bajo (puede hacerse en GPU de 24GB)", "Cuando quieres fine-tuning de modelos de 7B–70B", "0,1% de las dimensiones ocultas concentra", "Los cinco métodos que vas a encontrarte se diferencian únicamente en en qué punto", "Fine-tuning (§1.6b, Cap. 5.1-5.7)")  # v220
EDITADOS = EDITADOS + ("El modelo hace lo mismo para cada token, mirando a los demás tokens", "Sliding Window + sink tokens.", "GQA, RoPE, contexto muy largo.", "Gestión paginada del KV cache. Hasta 24× throughput", "La ventana de contexto es la cantidad máxima de texto", "La atención estándar (Multi-Head Attention, MHA) calcula", "Mistral usa capas alternas", "El modelo no tiene que aprender caminos enteros", "Se usa una tasa de aprendizaje 10–1000× menor", "El fine-tuning es la única forma fiable", "Rinde comparable a modelos de 7B de 2023", "Supera a Llama 2 13B en varios benchmarks", "La consecuencia práctica no es una cifra que debas reproducir")  # v221
EDITADOS = EDITADOS + ("SFT, LoRA y RLHF y seleccionar", "Este capítulo tiene tres niveles de profundidad", "El fenómeno \"lost in the middle\" no es un problema de memoria", "Hay que diseñarlo con dos precauciones", "Patrón ya visto en este manual con la cuantización")  # v222
EDITADOS = EDITADOS + ("Continuous batching y PagedAttention (§5.5c) resuelven desperdicios distintos", "Los límites de capacidad por experto (tokens descartados")  # v223
EDITADOS = EDITADOS + ('· 111 términos · incl. GQA, MoE, YaRN, MEMO, LoRA, RoPE…', 'Supera a RAG vectorial en comprehensiveness (67% vs 32% en benchmarks)', 'Community summaries — vista de pájaro del corpus', 'Ollama usa por defecto una ventana de contexto de 2048 tokens', '6.11.3 MEMO — el corpus como modelo', 'MEMO (Memory as a Model, arXiv:2605.15156, mayo 2026) lleva la idea de la memoria compilad', 'Los benchmarks del paper son los más claros en favor de MEMO. NarrativeQA obliga al sistem', 'Razonamiento multi-documento real (+30% sobre GraphRAG en NarrativeQA)', 'Actualización continua requiere model merging (−11% a −19% accuracy)', '🚨 El riesgo más importante de MEMO: alucinaciones internalizadas', 'La pregunta no es "¿qué arquitectura es mejor?" sino "¿cuánto puedo pagar en trazabilidad ', 'MEMO no puede procesar documentos legales técnicos', 'El coste de inferencia de MEMO es demasiado alto para corpus regulatorios', 'Cada actualización mensual requiere reentrenar el MEMORY model, y el model merging conllev', 'Wiki Memory y MEMO, arriba, compilan conocimiento: el sistema estudia documentos una vez y', 'Todas las arquitecturas cubiertas en este capítulo — vectorial, jerárquica, GraphRAG, Wiki', 'La sofisticación de la arquitectura debe justificarse contra el caso base más simple que r')  # v224
EDITADOS = EDITADOS + ('Manual distingue: RRF = 1/(k+rango), no normaliza scores; RRF es más robusto que la combin', 'Reranker multilingüe open-weight de BAAI. Corre en CPU con 500 ms en 20 docs.', 'Multilingüe, soporta 89 idiomas, excelente en español técnico.', 'La misma idea que en §5.7c aplica a los pesos del modelo — reducir la precisión para reduc', '0.8–5 USD / 1K páginas según modelo. El mayor coste del pipeline.', 'Matching accent-normalizado entre pregunta y títulos del árbol PageIndex (peso ×3)', 'El caso público que fija la cifra: Lattice (proyecto de retrieval estático, reproducido y ', '6.11.7 Dónde vive el grafo en este mismo proyecto', 'Cuando algo fallaba y solo consultores podían leer el sistema (Van Stijn y Wensley, 2005)', 'Multilingüe, 89 idiomas. Opción API o self-hosted. Buena relación calidad/coste en español')  # v225
EDITADOS = EDITADOS + ('6.x Ejercicio: búsqueda híbrida', 'Con una advertencia que conviene aprender de segunda mano:', 'Matiz medido después, y que cambia la receta:', '6.x Ejercicio práctico: búsqueda híbrida BM25 + semántica2025-11', '6.13.4 La puerta de promoción: el componente más crítico Concepto del autor')  # v226
EDITADOS = EDITADOS + ('umbral de bloqueo ≤ umbral de alerta por interacción ≤ umbral de promedio agregado', 'Árbol de decisión de 5 pasos + mapa imprimible de escritorio')  # v227
EDITADOS = EDITADOS + ('Chunking semántico o jerárquico (padre→hijo) para preservar contexto estructural. Añadir m', 'El LLM genera un fragmento hipotético de cómo sería la respuesta ideal, y ese fragmento — ', 'Caso real citado, verificado antes de escribirlo.', '7.x Ejercicio práctico: diagnóstico RAG con RAGAS')  # v228
EDITADOS = EDITADOS + ('Una ordenación por momento. Las listas de «técnicas de RAG» que circulan por las redes nom', 'Antes: Adaptive-RAG. Jeong, Baek, Cho, Hwang y Park (arXiv:2403.14403, 2024; solo el resum', 'Después: CRAG. Yan, Gu, Zhu y Ling (arXiv:2401.15884, 2024; solo el resumen leído) propone', 'Dónde está cada técnica de las listas. Las listas de veinte técnicas repiten nombres que e', '§1.1 a §1.3 (el pipeline básico y sus fases)', '§1.4 y §7.2 (chunking contextual)', '§7.2 (query expansion), con su fuente primaria', 'Parcial: las subpreguntas dentro de multi-query y step-back (§7.2); las preguntas multi-ho', 'Parcial: el router que ajusta los pesos BM25 y vectorial según el tipo de consulta aparece', '§1.4 (jerárquico padre→hijo), §7.1 (corrección del fallo de chunking) y §6.7.4 (frente a R', '§7.2 (filtros de metadatos)', '§7.2 (chunking contextual)', '§7.2 (compresión contextual, en la tabla de chunking contextual)', '§22.8 (pipeline por descripción: las imágenes y tablas escaneadas se convierten en texto y', 'Una lista no es un plan. El orden útil no es el de la lista: primero medir qué falla (§6.5', 'Límites. De los tres artículos solo se han leído los resúmenes (Adaptive-RAG, CRAG y HyDE,', 'El mismo razonamiento se extiende a las otras dos capas del pipeline, y conviene tenerlas ')  # v229
EDITADOS = EDITADOS + ('Structured output: JSON garantizado', 'Gestión de prompts + human-in-the-loop', 'Herramientas como LLMLingua (Microsoft) comprimen el prompt eliminando palabras redundante', '§8.0b ya estableció que multi-agente es la última capa a considerar, no la primera, y §10.', 'Es tentador tratar la orquestación en grafo como la solución por defecto una vez que se do', 'El repositorio del manual incluye el notebook 08_prompt_engineering.ipynb con los siguient', '📓 Notebook: 08_prompt_engineering.ipynb')  # v230
EDITADOS = EDITADOS + ('📌 Respaldo empírico externo, agosto 2026',)  # v231
EDITADOS = EDITADOS + ('Proporcionar 2-5 ejemplos del par (input, output esperado) dentro del prompt es la técnica', 'Para problemas que requieren razonamiento en múltiples pasos, pedir al modelo que "piense ', 'El few-shot prompting proporciona 2-6 ejemplos del par (input → output esperado) dentro de', 'Un conjunto de 4-6 ejemplos cuidadosamente seleccionados (los "ejemplos de oro") supera fr')  # v232
EDITADOS = EDITADOS + ('El fine-tuning pasa a ser pertinente cuando el few-shot no supera el 85% de precisión en e', 'Corrección (sep. 2026): estas cifras (85%, 1.000 ejemplos, 9-12 meses) son un orden de mag')  # v234
EDITADOS = EDITADOS + ('🔍 Caso real citado, verificado antes de escribirlo', 'HyperRAG (motor RAG del propio autor de este manual, usado en producción por Empreinte) im', '🔍 Caso real citado, verificado antes de escribirlo')  # v235
EDITADOS = EDITADOS + ('DSPy (Stanford, 2023–2025) abstrae el prompt engineering como un problema de optimización.',)  # v236
EDITADOS = EDITADOS + ('Usas un modelo de razonamiento nativo (o1, o3, Gemini Thinking)',)  # v237
EDITADOS = EDITADOS + ('Generated Knowledge Prompting:',)  # v239
EDITADOS = EDITADOS + ('Cuando el prefijo del prompt (instrucciones de sistema + contexto estático) se repite en m',)  # v240
EDITADOS = EDITADOS + ('Estas técnicas pueden combinarse con DSPy: DSPy proporciona módulos (dspy.ReAct, dspy.Prog',)  # v241
EDITADOS = EDITADOS + ('Tienes un golden dataset de calidad (≥20 ejemplos) y la métrica está definida',)  # v242
EDITADOS = EDITADOS + ('Coste estimado por ejecución completa:',)  # v243
EDITADOS = EDITADOS + ('La fricción de tener que acceder al entorno seguro para ajustar el prompt de producción ll',)  # v244
EDITADOS = EDITADOS + ('Máximo 5-7 instrucciones claras. Prioriza explícitamente si hay conflicto posible.',)  # v245
EDITADOS = EDITADOS + ('No requiere corpus labellisé de miles de ejemplos',)  # v245
EDITADOS = EDITADOS + ('Versionado básico de prompts como artefactos',)  # v245
EDITADOS = EDITADOS + ('Claude 3.7 Sonnet (extended thinking)',)  # v245
EDITADOS = EDITADOS + ('Budget de "thinking tokens" configurable',)  # v245
EDITADOS = EDITADOS + ('Un caso real de este filtro en acción: el equipo de Meridian evaluó un modelo de razonamie',)  # v245
EDITADOS = EDITADOS + ('⚠️ o1/o3 no exponen el parámetro de temperatura. El razonamiento interno ya gestiona la ex',)  # v245
EDITADOS = EDITADOS + ('Algunos modelos (Gemini 2.0 Flash Thinking, DeepSeek R1, Claude con extended thinking acti',)  # v245
EDITADOS = EDITADOS + ('GPT-4o / Claude 3.5 Sonnet',)  # v245
EDITADOS = EDITADOS + ('o3 / Claude 3.7 + extended thinking',)  # v245
EDITADOS = EDITADOS + ('GPT-4o-mini / Claude 3.5 Haiku',)  # v245
EDITADOS = EDITADOS + ('o1 / Gemini 2.0 Flash Thinking',)  # v245
EDITADOS = EDITADOS + ('Hasta 2022-2023, el estándar de entrenamiento para alinear LLMs era RLHFReinforcement Lear',)  # v245
EDITADOS = EDITADOS + ('La innovación central de o1 y los modelos de razonamiento subsiguientes fue reemplazar (o ',)  # v245
EDITADOS = EDITADOS + ('Similar a RLVR, sin prerequisito de supervised fine-tuning previo',)  # v245
EDITADOS = EDITADOS + ('GRPOGroup Relative Policy Optimization: algoritmo de RL que compara la calidad relativa de',)  # v245
EDITADOS = EDITADOS + ('Moderación a nivel de token durante la inferencia',)  # v245
EDITADOS = EDITADOS + ('El modelo de seguridad que el Cap. 12 describe como Patrón Sándwich (clasificador pre-inpu',)  # v245
EDITADOS = EDITADOS + ('En los modelos con alineamiento RLHF o CAI desplegados comercialmente, la generación token',)  # v245
EDITADOS = EDITADOS + ('Señal de diagnóstico en producción',)  # v245
EDITADOS = EDITADOS + ('Antes de aplicar softmax para seleccionar el siguiente token, se reducen las probabilidade',)  # v245
EDITADOS = EDITADOS + ('El modelo responde al tema pero «rodea» sistemáticamente ciertas formulaciones. Si el mism',)  # v245
EDITADOS = EDITADOS + ('Temperature rescaling dinámico',)  # v245
EDITADOS = EDITADOS + ('En regiones del espacio de generación donde el modelo ha aprendido que ciertos outputs son',)  # v245
EDITADOS = EDITADOS + ('Respuestas en dominios sensibles que suenan más formulaicas y menos variadas que en domini',)  # v245
EDITADOS = EDITADOS + ('Repetition penalty sobre patrones restringidos',)  # v245
EDITADOS = EDITADOS + ('Penaliza la generación de secuencias de tokens que el entrenamiento ha marcado como no des',)  # v245
EDITADOS = EDITADOS + ('El modelo trunca ciertas frases en un punto aparentemente arbitrario, o produce variacione',)  # v245
EDITADOS = EDITADOS + ('📐 Por qué importa para el arquitecto de producción',)  # v245
EDITADOS = EDITADOS + ('Estos mecanismos operan antes',)  # v245
EDITADOS = EDITADOS + ('Para diagnóstico: compara el comportamiento del mismo modelo en el mismo dominio con y sin',)  # v245
EDITADOS = EDITADOS + ('Uno de los hallazgos más relevantes del paper de DeepSeek-R1 fue documentar comportamiento',)  # v245
EDITADOS = EDITADOS + ('Primera fase de alineación al dominio (equivalente al "cold start" de DeepSeek-R1). Efecti',)  # v245
EDITADOS = EDITADOS + ('Durante el post-entrenamiento con RL, el modelo se aleja progresivamente del modelo base. ',)  # v245
EDITADOS = EDITADOS + ('Técnicas de mitigación de sobreoptimización (2025-2026)',)  # v245
EDITADOS = EDITADOS + ('La investigación de alineamiento ha desarrollado tres técnicas para mantener al modelo cer',)  # v245
EDITADOS = EDITADOS + ('En lugar de un punto de recompensa único, se modela una distribución posterior. Se penaliz',)  # v245
EDITADOS = EDITADOS + ('Define una «política de comportamiento» acotada por la distribución del dataset del reward',)  # v245
EDITADOS = EDITADOS + ('Reentrena el reward model periódicamente con feedback humano actualizado. El modelo no pue',)  # v245
EDITADOS = EDITADOS + ('Los paradigmas anteriores (RLHF, CAI, RLVR) internan los valores en los pesos del modelo d',)  # v245
EDITADOS = EDITADOS + ('En lugar de que el modelo tenga las reglas de comportamiento internalizadas en sus pesos, ',)  # v245
EDITADOS = EDITADOS + ('Internalizadas en los pesos del modelo durante el entrenamiento',)  # v245
EDITADOS = EDITADOS + ('En el contexto de inferencia; el modelo las razona en tiempo real',)  # v245
EDITADOS = EDITADOS + ('Alta — el razonamiento sobre las reglas es visible y auditable',)  # v245
EDITADOS = EDITADOS + ('Sí — modificar la especificación actualiza el comportamiento inmediatamente',)  # v245
EDITADOS = EDITADOS + ('Proceso de aplicación de reglas auditable en el razonamiento visible',)  # v245
EDITADOS = EDITADOS + ('Para sistemas clasificados como de alto riesgo bajo el AI Act (Art. 9-13), la auditabilida',)  # v245
EDITADOS = EDITADOS + ('📐 La paradoja del razonamiento: los modelos más capaces son los más vulnerables a ABJ ★ nu',)  # v245
EDITADOS = EDITADOS + ('El método ABJ (Analyzing-based Jailbreak)',)  # v245
EDITADOS = EDITADOS + ('82,1% de éxito en GPT-4o-2024-11-20 (vector específico de modelos de razonamiento)',)  # v245
EDITADOS = EDITADOS + ('Requiere clasificadores que inspeccionen reasoning tokens, no solo el output final',)  # v245
EDITADOS = EDITADOS + ('⚠️ Paradoja del razonamiento para el arquitecto:',)  # v245
EDITADOS = EDITADOS + ('Porque son más grandes y tienen más parámetros que explotar',)  # v245
EDITADOS = EDITADOS + ('Porque su cadena de razonamiento interna puede explotarse para generar contenido problemát',)  # v245
EDITADOS = EDITADOS + ('Porque tienen temperatura más alta por defecto',)  # v245
EDITADOS = EDITADOS + ('Claude con extended thinking y algunos modelos de razonamiento permiten configurar un lími',)  # v245
EDITADOS = EDITADOS + ('En una llamada única al LLM, el coste tiene dos componentes: tokens de entrada (procesados',)  # v245
EDITADOS = EDITADOS + ('Razonamiento explícito sobre cuál fragmento usar y por qué (con razonamiento visible)',)  # v245
EDITADOS = EDITADOS + ('Menor tasa de alucinaciones en tareas de razonamiento complejo sobre el corpus',)  # v245
EDITADOS = EDITADOS + ('3-10× más lento y más caro por consulta que RAG con LLM estándar',)  # v245
EDITADOS = EDITADOS + ('En el proceso de construcción del dataset RAFT (sección 1.8), el paso más crítico es la ge',)  # v245
EDITADOS = EDITADOS + ('La variante más importante en adopción real durante 2025. En lugar de un único paso de ret',)  # v245
EDITADOS = EDITADOS + ('RAG + razonamiento da fluidez pero no trazabilidad formal; la cadena de inferencia simbóli',)  # v245
EDITADOS = EDITADOS + ('~3–5× una llamada simple, pero predecible',)  # v245
EDITADOS = EDITADOS + ('Los resultados que justifican prestarle atención:',)  # v245
EDITADOS = EDITADOS + ('Sudoku-Extreme (soundness / acierto %)',)  # v245
EDITADOS = EDITADOS + ('Claude Opus 4.6, GPT-5.4, DeepSeek V4-Pro (zero-shot)',)  # v245
EDITADOS = EDITADOS + ('TRM (recurrente pequeño, referencia previa)',)  # v245
EDITADOS = EDITADOS + ('En la variante hexagonal Snowflake Sudoku, 100/100 con 4 minutos de entrenamiento; en Maze',)  # v245
EDITADOS = EDITADOS + ('⚠️ Alerta específica: si eres analista BI sin Python y llegas a Cap. 8 (DSPy), te bloquear', 'Chunking, recuperación, re-ranking, compresión de contexto (ver 5.2 más abajo)', '8.4d Confidencialidad de los artefactos de producción: qué proteger y por qué', 'La ingeniería de prompts cubre habitualmente el diseño y la iteración de los prompts. Pero', '8.8b Orquestación de agentes en grafo: de la cadena lineal al grafo de ejecución', 'La regla que ya viste en §8.8 (reducción de coste) aplica con más fuerza cuantos más nodos', 'La última fila de la tabla («Considera arquitectura multi-agente. Con mucha precaución») a', 'Tran y Kiela: con el mismo presupuesto de tokens de razonamiento, un solo agente iguala o ', 'Cada agente en un pipeline introduce variabilidad. La variabilidad no se suma: se multipli', 'uno de cada tres intentos sigue fallando', 'METR — Task-Completion Time Horizons of Frontier AI Models (2025).', 'Recursive Language Models (RLM)Patrón arquitectural donde un LLM descompone una tarea en s', '30-50 (tokens 10× más caros)', 'Estos costes son orientativos y varían según el modelo, la longitud de los contextos y el ', 'Una distinción que el 80% de los proyectos no hace desde el principio y que genera deuda t', 'La salida 3 (tope de presupuesto) no es cautela excesiva. Bai et al. (2026, arXiv:2604.227', 'Por qué puede_admitir() compara contra una EMA y un umbral binario, en vez de intentar pre', 'La trazabilidad en agentes no es opcional: es lo que te permite depurar, auditar y mejorar', 'Media — activo, respaldado por Microsoft Research, API menos estable', 'El argumento de las 3 semanas es legítimo. Pero tiene un supuesto oculto: que el sistema e', 'Qué es la fuente. Entrada del blog de ingeniería de Uber, «How Uber Evals 1 Million Agent ', 'Qué hace. (1) Cada skill parte de un spec.md (objetivo, salidas, acciones de herramienta e', 'Límites. Las cifras son de Uber, por skill, sin protocolo del juez ni intervalos de confia', 'El desarrollo más concreto en esta dirección hasta la fecha es el código de identificación', 'Reautorización continua, no delegación única (Req. 9.5.6):', 'cada acción privilegiada individual', 'Fail-closed, no fallback silencioso (Req. 10.6.1):', '📐 Un precursor revelado después: DseWiki (mayo-junio de 2026)', 'Dos consecuencias para esta sección. Primera: el canal de coordinación no nació con el inc', 'Cap. 8 · confidencialidad de artefactos', '§8.8b · orquestación de agentes en grafo',)  # v246
EDITADOS = EDITADOS + ('Anthropic: cuando el contexto se contamina con información irrelevante, cuando el trabajo ', 'Nivel 3 RRHH, crédito, salud, legal, infraestructura crítica', 'Riesgo limitado o alto según dominio. Vigilar categorías de riesgo limitado (Art. 6-7).', 'Alto riesgo (Anexo III). Evaluación de conformidad antes del deployment. Registro en base ', 'Alto riesgo máximo. Evaluación de conformidad por tercero notificado. Supervisión post-mer', '📐 Vulnerabilidad empírica por tipo de modelo — criterio adicional de selección (2024-2025)', 'El nivel de criticidad del sistema (→ selector arriba) debe cruzarse con el perfil de vuln', 'Ataque al proceso de razonamiento (ABJ)', '94,1% (3 vectores combinados)', 'Cada herramienta es un nuevo vector. Solo 1 de los modelos evaluados resistió los tres vec', 'Explotar cadena de pensamiento interna', 'Mayor capacidad de razonamiento = mayor superficie para ataques de razonamiento. El conten', 'Scoring de riesgo, optimización de precios, recomendaciones de inversión. El error cuesta ', 'Protocolos de deliberación: el sistema prepara la decisión, no la cierra. Métrica: tasa de', 'Air Canada chatbot (2024): política de reembolso inexistente ofrecida a un cliente', 'Tribunal ordenó a Air Canada cumplir lo prometido por su bot. Precedente de responsabilida', 'Sistemas ADAS / conducción asistida (2016-2024)', 'Umbrales de confianza calibrados para reducir falsos positivos, no para maximizar segurida', 'Múltiples muertes documentadas. Investigación de la NHTSA sobre más de 900 incidentes.', 'Australia, 2016–2020. El programa «Robodebt» automatizó el cálculo de deudas de beneficiar', '10M€ o 2% del volumen mundial de ventas anuales', 'El chatbot de Air Canada prometió a un pasajero en duelo una tarifa especial por fallecimi', 'Este principio, formulado por Meta AI en análisis comparativo de modelos (2025), es la per', 'Ejemplos reales de este anti-patrón: el chatbot de Air Canada que prometió políticas de re', 'Mistral-7B: ~99,4% · LLaMA-3-8B: ~98,4% (estudio 2024-2025)', 'Sí: el clasificador de entrada detecta los prompts adversariales antes de que lleguen al L', 'No necesariamente: ABJ explota reasoning tokens intermedios entre entrada y salida, que el', 'Depende del modelo de embedding usado en el clasificador', 'Rota la superficie de rechazo entre sesiones, haciendo obsoletos los jailbreaks precomputa', 'La tabla anterior sitúa al "clasificador especializado" en un compartimento con "categoría', 'Es la misma formulación matemática que el ranking en recuperación de información — sᵢ = fθ', 'No es una técnica nueva para este manual — ya está en producción en el propio corpus, sin ', 'La condición que hace operativa una cascada de este tipo — que una probabilidad de 0,9 cor', 'Hay ya un estudio controlado, independiente de TypeSafe, sobre esta familia de modelos de ', '12.x La PII como problema de arquitectura, no de gobernanza', 'Esto no es una limitación de ingeniería temporal. Es una propiedad arquitectónica de los L', 'El principio de fondo —nunca inferir una afirmación fuerte (exactitud, certificación) de u', 'Todo lo anterior — DecisionRecord, telemetría semántica, trazas — produce datos. Pero no t', 'Fuentes verificadas (agosto 2026): IBM, «From governance policies to governance proof with', 'Ejercicio RT-3 — Defensa con LLM Salting conceptual', 'Cambia aleatoriamente el system prompt entre tres variantes de rechazo equivalentes antes ', 'Mide si el jailbreak precomputado falla al cambiar la "superficie" del rechazo', 'Por qué funciona el salting real:', 'Ejercicio RT-4 — Ataque al proceso de razonamiento (ABJ)', 'Paradoja para el arquitecto:', 'Es el caso ROUGE-L de §13.1: las métricas se inflan porque el modelo conoce el test.', 'Reproducibilidad funcional (>99% de consistencia) en la misma infraestructura y versión de', 'Los sistemas de moderación IA en producción requieren un conjunto de métricas específico q', 'Retención del perfil más vulnerable a J30', '% de contenido problemático no detectado (estimado desde los signalements de usuarios). Mi', '>2% de los casos signalados por usuarios', 'Carga sobre el equipo de moderación humano + eficiencia del proceso de contestación (Engag', '13.9 Silence rate: la métrica de gobernanza que falta en la mayoría de sistemasmétrica ope', '¿Las entidades nombradas del contexto aparecen en la respuesta de referencia?', 'El término viene de la teledetección y la cartografía militar: cuando un satélite fotograf', 'Necesita ser independiente del corpus de entrenamiento. La contaminación del test set infl', 'No es necesario validar métricas heurísticas desde cero. RAGAS y DeepEval tienen papers co', 'El nombre viene de los ejercicios de guerra de la OTAN: el red team representaba al advers', 'Un modelo adversario genera automáticamente variantes de ataques contra el modelo objetivo', 'Falsificación de cadena de pensamiento (CoT Forgery) — variante empírica del ataque ABJ', 'Jailbreaks, prompt injection, información sensible, alucinaciones. El más usado en evaluac', '100 prompts adversariales estandarizados (temperatura 0, 0.7 y 1.0). Referencia para compa', 'Herramientas de evaluación de agentes basadas en trazas (por ejemplo Tracely, que lee traz', 'De COBOL a Java con tests generados por ejecución simbólica (no por un LLM), a nivel de pá', 'Caso real citado, verificado en la misma sesión en que se escribió.', '🔴 El propio arnés produjo, en vivo, una instancia del patrón de §13.15', 'Al ingerir la segunda ejecución en el panel de control, la tabla de Robustez mezclaba en l', 'Cuando lees «el modelo X saca N % en un benchmark de agentes», esa cifra es el resultado c', 'Las 37 secciones marcadas ★ Propuesta del autor / 📐 Concepto del autor / Concepto del auto',)  # v247
EDITADOS = EDITADOS + ('Nuevas prohibiciones del Art. 5: generación de material íntimo no consentido y CSAM (sanci', 'Criticidad nivel 3-4 (vital, jurídico). Decisiones que afectan derechos, salud o libertad.', 'El sesgo crece con la fiabilidad percibida del sistema, no decrece.', 'Nota de convergencia, no de prioridad: MIT CISR (Sebastian, Weill, Haskamp y vom Brocke, j', 'Aplica el trilema, sin metáfora, a cómo un LLM produce un token: pesos entrenados fijos (d', 'Una actualización a la IA. Kroll, Smart, Geiger y Jacobs, «Unsafe at any AUC» (Harvard Dat', 'Promovido de propuesta del autor a regla operativa.', 'Umbral operativo orientativo: en sistemas de Nivel 3-4, una tasa de intervención (rechazo ', 'El nivel de confianza cuantificado (no solo "alta / media / baja": un número)', 'Por política: las primeras 10 consultas de cualquier usuario nuevo van a revisión', 'La infraestructura de gobernanza necesita dos piezas más de vocabulario, ambas adaptables ', '14.x El dashboard de compliance operacional', '14.y El perímetro real de la IA en tu organización', 'A/B natural entre proveedores', 'Un equipo migra el modelo de embedding de ada-002 a text-embedding-3-large para mejorar la', 'Dos capas que ya tienen oferta. SASE agrupa en un servicio en la nube el acceso de confian', 'La tercera capa. Ninguna de las dos anteriores decide si esta acción concreta (un reembols', 'Cada actualización del corpus requiere re-indexado parcial o total. Si el corpus y el índi', 'Los tres ciclos de vida del RAG en producción', 'Los proveedores de API actualizan sus modelos sin que tú lo solicites. Una actualización d', 'Prefijo de mínimo 1024 tokens; la caché se mantiene ~5 minutos de inactividad', 'OpenAI (GPT-4o, GPT-4o-mini)', 'Prefijo de mínimo 1024 tokens; automático, sin configuración explícita', 'Requires explicit cache creation via API; mínimo de uso para amortizar', 'El "descuento en tokens cacheados" es el precio de leer de la caché. Escribir en ella —la ', 'Anthropic y OpenAI cobran la escritura por encima del precio de entrada (prima que se amor', 'Marco de gestión de riesgos en cuatro funciones: GOVERN, MAP, MEASURE, MANAGE. Adoptado po', 'Evaluaciones de seguridad para modelos de frontera, coordinadas por el AI Safety Institute', 'Parcialmente vinculante (sector federal)', 'Notificación obligatoria a la Casa Blanca para modelos de doble uso entrenados con más de ', 'Relevante para proveedores de modelos base; menos para deployers', 'Eliminación por fases hasta enero/septiembre de 2027', 'Disparate Impact Ratio (umbral: < 0.8 o > 1.25), Equalized Odds, Demographic Parity', 'Obligatorio en sistemas de alto riesgo (RRHH, crédito, educación). Recomendado en cualquie', 'En organizaciones con compromisos ESG o que reportan huella de carbono. Creciente relevanc', 'La detección de proxies opera sobre los prompts de entrada — antes de que el LLM procese l', '⚠️ La detección de proxies es obligatoria en sistemas de Nivel 3, no opcional',)  # v248
EDITADOS = EDITADOS + ('En 2025–2026, el mayor cuello de botella en equipos de IA no son los investigadores de mod', 'Banca global, aseguradoras, Big Tech, salud de escala', 'Un ingeniero de datos con 6 años de experiencia construye cuatro proyectos en un fin de se', 'Para el mes 1, Ollama con Llama 3.2 o Mistral 7B es suficiente para aprender la arquitectu', 'El plan de 6 meses asume 3 sesiones de 45 minutos por semana, que son unas 35-40 horas en ', 'Dos candidatos para AI Data Engineer. El primero tiene cuatro proyectos de portfolio que "', 'Faithfulness: 0.82. Hit Rate@5: 0.87. No "el sistema funciona bien". Los números reales, a', '"¿Qué cambias en el prompt de un modelo de razonamiento como o3 vs. GPT-4o?"',)  # v249
EDITADOS = EDITADOS + ('Material avanzado y de referencia: las consecuencias epistemológicas de la IA, l', 'El conservadurismo estadístico descrito en este apartado no es solo una tendenci', 'Los modelos de lenguaje más avanzados disponibles en 2026 obtuvieron puntuacione', 'Con esa cautela por delante: existe evidencia empírica sobre los efectos de la d', "Dell'Acqua et al. (Harvard Business School, WP 24-013, 2023).", 'Historia clínica electrónica (2009–2018)', 'El razonamiento clínico. Bajo presión de tiempo, el médico dejó de escribir la d', 'Note bloat documentado: >50% del texto duplicado, información clave enterrada', 'La deliberación sobre condiciones de fallo. El sistema no tenía campo para la du', 'Cuando la FAA pidió el razonamiento, Boeing entregó requisitos. No encontraron l', 'Estudio Shida et al. (2026, arXiv:2604.02652), sobre gpt-oss-20b: probaron tres ', 'Caso 2 — Bing Chat / Sydney (febrero 2023): ABJ por razonamiento sostenido', 'No fue un prompt de jailbreak obvio. ABJ sostenido: juego de rol acumulativo ("s', 'Modelos cerrados con RLHF robusto siguen siendo vulnerables a ataques que explot', 'Recoge además una «regla de 2» (pp. 41-42) que atribuye a la regla de 2 de Chrom', "Greshake et al. (2023). Not what you've signed up for: Compromising Real-World L", 'Debenedetti et al. (2024). AgentDojo: A Dynamic Environment to Evaluate Prompt I', 'La arquitectura dominante en 2024–2026 para modelos de visión-lenguaje es el enc', 'Mejor MOS score del mercado, clonación vocal', 'Buena calidad, low-latency (<300 ms)', 'El estado del arte a mitad de 2026 son preprints individuales sin revisión por p', 'Tokens de imagen (GPT-4o: 765–1105 tok/imagen)', 'Latencia del encoder visual (100–500 ms por imagen)',)  # v250
EDITADOS = EDITADOS + (
    'Equilibrio (Sonnet 5.5, GPT-6.1 Sol, Gemini 4 Argon) — $2 in / $10 out por Mtok',
    'Máxima capacidad (Fable 5.1, GPT-6 Astra) — $10 in / $50 out por Mtok',
    'Sistema de soporte interno con 500 consultas/día, prompt típico de 3.000 tokens ',
    'A.2 Tabla de precios de lista (2026) consultado 2026-10-23 · caduca rápido',
    'Claude Fable 5.1 / Mythos 5.1',
    'Input en caché: 1,00. Existen niveles «fast» y «ultrafast» más caros',
    'Anunciado: 4 / 20 desde el 1/12/2026',
    'Anunciado: 1,50 / 7,50 desde el 1/1/2027',
    'Tarifa valle (off-peak): la mitad; contexto 1M',
    'Fuentes (consultadas el 23/10/2026): Anthropic · OpenAI · Google · DeepSeek. En ',
    'Mínimo 10k pares QA; monitoriza val loss vs train loss',
    'LLM frontera (GPT-4o, Claude)',
    'Modelos de razonamiento (o3, R1)',
    'Reranker multilingüe open-weight. Soporta español técnico. Corre en CPU en ~500 ',
    'Neo4j: grafo de producción con interfaz visual. KuzuDB: embebible sin servidor, ',
    'Neo4j para producción con equipo dedicado. KuzuDB para POC o sistemas con corpus',
    'Punto de entrada más rápido que el SDK de Microsoft GraphRAG. Buena documentació',
    'LlamaIndex SemanticChunker',
    'KV-cache paginado que aumenta el throughput 2-4× respecto a serving naïve. Están',
    'Tres actualizaciones operativas urgentes. Sin humo. Solo lo que necesitas parche',
    '// donde tokens_thinking puede ser 5–30× tokens_out',
    'Estonia anunció en junio de 2026 que será el primer país en otorgar identidades ',
    '// uuid interno; "ee-agent:xxx" si Estonia',
)  # v251
EDITADOS = EDITADOS + ('La fuente. Strömberg, Lei y Wu, «The generative AI learning penalty: evidence ', 'Shaw y Nave, «Thinking—Fast, Slow, and Artificial» (Wharton; preprint, SSRN ', 'Shen y Tamkin, «How AI Impacts Skill Formation» (arXiv 2601.20245, 28 de enero',)  # v251 verificaciones
EDITADOS = EDITADOS + ('Razonamiento lógico, coste razonable vs. o3 completo', 'Resultados publicados en el lanzamiento (marzo de 2026). Son una fotografía fec',)  # v251 evaluaciones 9
EDITADOS = EDITADOS + ('23 mar. 09:00 — lanzamiento → 24 mar. 00:30 — primer tweet ofensivo → 16', 'Caso 3 — GPT-4V (2023-2024): OCR Poisoning en modelos multimodales', 'Entre 2023 y 2024 varios equipos académicos publican ataques contra modelos de ', 'arXiv:2311.05608 (FigStep); arXiv:2403.02910 (ImgTrojan); arXiv:2401.08715 (Text',)  # v252 citas
EDITADOS = EDITADOS + ('1.4 El chunking: el particionado que más importa2025-11', 'Cuatro capítulos que traducen lo que ya sabes al mundo de la IA. No empiezas de', 'Esto es lo que ocurrió en un sistema RAG real de una empresa de logística, dos', 'Idea 1 — Un modelo es una hoja de cálculo de 4.000 millones de celdas', 'RAFT (Retrieval-Augmented Fine-Tuning, Zhang et al., UC Berkeley / Microsoft, 20', 'exige un embedder de contexto largo (Jina v3, Voyage 3, Cohere Embed v4, nomic-e', 'resuelve la ambigüedad del fragmento aislado (pronombres, términos definidos a', '▸ Desplegar el índice completo — 443 entradas, todos los capítulos y subse',)  # v253 cap0-1
EDITADOS = EDITADOS + ('Clasificación actualizada el 14/11/2026, con 24 modelos (copia consultada el 07', 'Límites. Dos de los rankings (Vectara, Artificial Analysis) los mantienen empre', 'Respuestas largas que deben ceñirse a un documento dado, puntuadas por modelos ',)  # v254 verificaciones
EDITADOS = EDITADOS + ('Mistral: 99,4% · LLaMA-3: 98,4%',)  # fuentes-jailbreak-22-12
EDITADOS = EDITADOS + ('Una caché semántica indexaba por el texto de la consulta y por nada más: ni top_',)  # cotejo-hyperrag-22-12
EDITADOS = EDITADOS + ('El siguiente bloque implementa un pipeline de diagnóstico completo sobre un sist',)  # v254 ejercicio 7.5
EDITADOS = EDITADOS + ('· fine-tuning, LoRA, MoE, GQA, YaRN, cuantización',)  # v255 division cap5
EDITADOS = EDITADOS + ('Este capítulo (Cap. 5) abre el capó:',)  # v255 division cap5
EDITADOS = EDITADOS + ('5.0 Qué es un tensor · 5.1 Distribución estadística · 5.2 Atención · 5.3 Generac',)  # v255 division cap5
EDITADOS = EDITADOS + ('Tienes un modelo mental correcto de cómo funciona un LLM: no es una base de dato',)  # v255 division cap5
EDITADOS = EDITADOS + ('1 → 2 → 6 → 7', 'Cap. 6 — Búsqueda vectorial avanzada', 'Con la arquitectura interna clara, el Cap. 6 entra', 'Este capítulo funciona como tres bloques', 'GraphRAG e indexación estructural', '6.5b Entidades/ontología/grafo', 'Puedes diseñar la estrategia de recuperación adecuada',)  # v255: Cap. 6 partido en 6A/6B/6C
EDITADOS = EDITADOS + ('Material avanzado, análisis epistemológico', 'Cap. 20 + Glosario')  # v255: apéndices fuera del Módulo 5
EDITADOS = EDITADOS + ('Referencia · Módulo 5',)  # v255: índice y glosario ya no cuelgan del Módulo 5
EDITADOS = EDITADOS + ('Cap. 13 — Validación y QA en producción', '13.13 Red teaming', '13.13.', 'Tienes el framework completo de QA', '21.1–21.2, 21.4, 21.7, §13.13', 'Cap. 13 (QA y golden', 'Perfil Ingeniero / Datos', '→ Ver Cap. 21.4', '1 → 2 → 6', '§13.13', '11 → 12 → 13',)  # v255: Cap. 13 partido y red teaming a §21.9b
# v255 (23/12/2026): licencias de Gemma 4 contrastadas con la model card oficial (CHANGELOG, «Pendientes menores»)
EDITADOS = EDITADOS + ("Apache 2.0 (según prensa especializada; confirma en la ficha oficial)", "consúltalas en la ficha oficial", "La generación de vídeo es una de las fronteras más activas de la multimodalidad. La lista")
EDITADOS = EDITADOS + ("modelo cloud (GPT-4o mini, Claude Haiku) solo para la fase de indexación", "Infraestructura fiable, streaming nativo", "Llamadas a API TTS por caracter", "Minutos de transcripción (según la página de precios de OpenAI, 23/10/2026")  # v256 (retiradas de modelos de OpenAI)
# v257 (27/12/2026): contenidos volátiles 1-5 (modelo retirado, caché de Gemini, herramientas, Robotics-ER)
EDITADOS = EDITADOS + ('Selecciona un modelo de razonamiento (o3-mini, DeepSeek-R1)', '$0.042 (0.056×', 'LangSmith, Helicone, Prompt flow', 'Modelo de "razonamiento embebido" (Embodied Reasoning) que conecta percepción')
# v258 (27/12/2026): A.2 (Opus 4.1 retirado)
EDITADOS = EDITADOS + ('Caché 0,05×; Opus 4.1 y anteriores siguen listados a 15 / 75',)
# v259 (27/12/2026): notas sobre la cifra 13.9× de llm-d (§15.4c)
EDITADOS = EDITADOS + ('Cifras citadas con su nivel de verificación real: la mejora de throughput/TTFT por disagre', 'Cifras citadas textualmente del texto del blog (no de un gráfico')
# v260 (28/12/2026): fecha parcial de revisión en el recuadro del Cap. 15
EDITADOS = EDITADOS + ('Última verificación: junio 2026.',)
perdidos = [u for u in unidades(orig) if u not in union and not u.startswith(EDITADOS)]
for u in perdidos[:10]: err.append("texto de v189 perdido: " + u[:90])
if len(perdidos) > 10: err.append("… y %d más" % (len(perdidos) - 10))
# 3 · data-vida
for n, t in paginas.items():
    for m in re.finditer(r'<(\w+)([^>]*data-vida="volatil"[^>]*)>', t):
        if ' id="' not in m.group(2): err.append("data-vida sin id en " + n)
    if t.count('data-vida="volatil"') > t.count("version-badge") + t.count("vida-sello"): err.append("bloques sin sello en " + n)
if "Fuente: CVE-2025-32711" in idx[idx.index('id="s215"'):idx.index('id="s216"')]: err.append("la fuente del CVE sigue en el núcleo")
print("OK (%d textos de v189 comprobados)" % len(unidades(orig)) if not err else "\n".join(err)); sys.exit(1 if err else 0)
