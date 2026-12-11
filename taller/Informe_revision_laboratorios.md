# Informe de revisión de los «Laboratorios de errores» — 11/12/2026

Estado: **solo lectura; el manual NO se ha tocado** (salvo la etiqueta «cifras ilustrativas» añadida al caso 1-3 en v216, que este informe propone revisar). Propuestas pendientes de decisión del autor.

## 1. Inventario (22 casos)

| Fragmento | Laboratorio | Casos |
|---|---|---|
| 0095 (Cap. 4) | Módulo 1: El puente datos→IA | 1-1 chunking · 1-2 corpus obsoleto · 1-3 embedding y dominio · 1-4 SQL como documentos |
| 0207 (§8.8) | Prompt engineering en producción | P-1 negativa sin alternativa · P-2 contradicción · P-3 sensibilidad · P-4 prompt frágil |
| 0258 (§10.x MCP) | Módulo 2: Fundamentos | 2-1 híbrida mal ponderada · 2-2 agente en bucle · 2-3 inyección desde el corpus · 2-4 VRAM |
| 0353 (Cap. 16.x) | Módulo 3: Construir en producción | 3-1 degradación silenciosa · 3-2 sándwich roto · 3-3 versionado de embedding · 3-4 presión para eliminar el HITL |
| 0377 (checkpoint Mód. 4) | Módulos 4 y 5 | 4-1 portfolio · 4-2 transición anunciada · 5-1 coherencia ≠ corrección · 5-2 benchmark · 5-3 deriva de identidad (DeepSeek) |
| 0175 (§6.11) | Caso 6.11-A | la wiki que aprende mal |

## 2. Problema transversal: promesa de la guía de lectura frente a lo que hay

La guía de lectura (fragmento 0010) define los laboratorios como «**casos reales de sistemas que fallan**, con diagnosis detallada». Nada en el repositorio respalda esa descripción: ningún caso cita sistema, organización, fecha, estudio ni registro; no hay datos en `taller/` ni en `datos_evaluacion/` que contengan las cifras; el historial solo muestra que los casos entran con la subida inicial del 12/07/2026. Tres casos llevan etiquetas propias, y se contradicen entre sí:
- 3-2: «caso real auditado» (sin fuente).
- 4-1: «feedback de entrevistadores (**real, compuesto**)» (contradictorio).
- 5-3: «★ nuevo» con un incidente de un producto de tercero (DeepSeek), sin fecha, versión ni transcripción.
- 1-3: «las cifras de este caso son ilustrativas», añadido por mí en v216 sin conocer el origen; es la única etiqueta de ese tipo y deja a los demás sin ella.
**Propuesta (taxonomía de tres etiquetas, aplicada a los 22):** *Caso real* (con fuente o «anonimizado, con fecha»), *Caso compuesto* (construido a partir de patrones de fallo documentados), *Caso ilustrativo* (cifras inventadas para el ejemplo). Y reescribir la frase de 0010 para que describa lo que son. La clasificación caso por caso solo la puede hacer el autor.

## 3. Errores verificados (afectan a la verdad técnica del caso)

**E1 · Caso 3-4: dirección de la cifra al revés.** «El tiempo de respuesta ha **bajado** de 24 h a 72 h»: 72 h es más que 24 h; el cuello de botella lo subió. Corrección: «ha subido de 24 h a 72 h».

**E2 · Caso 3-3: el síntoma descrito no ocurre con dimensiones distintas.** El caso migra de ada-002 (1536) a text-embedding-3-large (3072) sin reindexar y afirma que «el sistema no da error», con similitud coseno de 0,12–0,28. Con dimensiones distintas, las bases vectoriales rechazan la consulta: Pinecone devuelve «Vector dimension 1536 does not match the dimension of the index…», Chroma lanza `InvalidDimensionException` («Embedding dimension 1536 does not match collection dimensionality 1024») y una consulta de 3072 sobre un índice de 1536 da error de dimensión; con arrays de NumPy, «shapes not aligned». No puede haber coseno entre vectores de longitud distinta. El fallo silencioso de verdad ocurre con **la misma dimensión y modelos distintos**: por ejemplo cambiar de ada-002 (1536) a text-embedding-3-small (1536), o usar text-embedding-3-large con el parámetro `dimensions` fijado a 1536 (OpenAI documenta que los modelos 3 admiten acortar embeddings). Propuesta: reescribir el caso con ese escenario; la corrección (reindexar siempre, el modelo como parte de la definición del índice) sigue valiendo. El umbral de «coseno del top-1 > 0,75» como prueba de sanidad no tiene fuente y depende del modelo: rebajarlo a «comparar con la línea base medida antes de la migración».
Fuentes consultadas el 11/12/2026: foros y documentación de Pinecone (comunidad de Pinecone y markaicode), Chroma, anuncio de OpenAI de enero de 2024.

**E3 · Caso 2-4: cuentas y comportamiento de llama.cpp no cuadran.**
- Llama 3.1 8B tiene 32 capas, 8 cabezas KV y dimensión de cabeza 128: 128 KB de KV por token en FP16, es decir ~0,5 GB a 4K y ~16 GB a 128K **por secuencia** (arXiv 2604.07526; 2608.28048 da 17,2 GB). Diez secuencias a 128K serían ~160 GB, no «20–30 GB»; 20–30 GB equivaldrían a contextos medios de unos 16–24K tokens por petición.
- En llama.cpp el KV total se reserva al arrancar (`-c`) y se reparte entre los *slots* de `--parallel`; con 40 GB, 5 GB del modelo y 16 GB de KV (un solo contexto de 128K) caben. Un OOM «a la undécima petición concurrente, dos horas después» no encaja con ese servidor: o falla al arrancar o encola. El escenario sí tendría sentido con otro servidor o con contextos largos y varias secuencias a la vez, pero hay que reescribirlo.
- «Es el error de planificación de capacidad más frecuente en despliegues locales de LLM»: superlativo sin fuente; retirarlo.
- La corrección (calcular KV por secuencia × concurrencia; `--parallel`; `--max-model-len` y `--max-num-seqs` en vLLM) es correcta en lo esencial y los nombres de los parámetros existen.
Propuesta: reescribir con la fórmula explícita (2 × capas × cabezas KV × dim × bytes × tokens × secuencias) y un escenario consistente. Lo no comprobado: el comportamiento exacto de la versión de llama.cpp del equipo del caso.

**E4 · Caso 3-2: sobreafirmación jurídica y etiqueta de «caso real auditado».** «Violan el AI Act para sistemas de scoring crediticio (alto riesgo)»: el Anexo III 5(b) clasifica como alto riesgo la evaluación de solvencia de personas físicas (excepto la detección de fraude); eso activa requisitos (supervisión humana, registro, exactitud…), no prohíbe que un LLM extraiga datos. Propuesta: «dificulta cumplir los requisitos de alto riesgo (Anexo III, 5(b))». Y resolver la etiqueta «caso real auditado» (ver §2).

**E5 · Caso 4-1: «real, compuesto».** Contradicción en la propia etiqueta (§2).

## 4. Afirmaciones sin fuente que conviene suavizar o fechar

| Caso | Afirmación | Propuesta |
|---|---|---|
| 5-3 | El incidente de DeepSeek (turnos 41–44) y la explicación mecanicista («attractor estadístico», «RLHF entrenado para no confrontar») se presentan como hechos | Añadir fecha, versión y transcripción en `taller/` (o declararlo «observación del autor, no reproducida»); la explicación, como hipótesis. Afirma algo de un producto de tercero |
| 5-2 | «MMLU … estadísticamente irrelevante» para otro dominio; «benchmark parcialmente saturado» | «no está validado para tu dominio»; citar si se mantiene lo de saturación |
| 6.11-A | «≥14B» como umbral del compilador; atribución de la causa al 7B | Presentarlo como hipótesis o medirlo; no hay respaldo |
| 2-1 | pesos 0,8 / 0,75 / 0,4–0,6 | ilustrativos; no recomendar valores concretos sin medición |
| 2-2 | «timeout a los 90 s», «iteración 4-11» | escenario; etiquetar |
| P-3 | «umbral coseno > 0,85» | sugerencia sin fuente; marcar como punto de partida |
| 3-1 | 74 % → 51 %, p95 1,2 s, uptime 99,8 % | etiquetar (caso/ilustrativo) |
| 1-1, 1-2, 1-3, 1-4 | 0,91; 0,88; 0,72 → 0,05; «80 tablas» | etiquetar (ilustrativo); en 1-3 ya se citó MIRACL y la medición propia de §2.4b |
| 3-4 | 94 %, 80/20, 6 % | etiquetar; corregir E1 |
| 6.11-A | 300 contratos, 6 h, 3 semanas | etiquetar |

## 5. Lo que está bien
Las correcciones son coherentes con el resto del manual (golden dataset, patrón sándwich, re-evaluación al cambiar de modelo, text-to-SQL, delimitación del contenido recuperado). Los casos P-1, P-2, P-4, 1-1, 1-2, 1-4, 2-3 y 4-2 no tienen errores técnicos detectados; su único problema es el etiquetado de procedencia.

## 6. Plan propuesto (v217), con decisión del autor
1. **Taxonomía y etiquetado:** frase de 0010 + etiqueta por caso (22). Requiere que el autor clasifique cada caso (¿real, compuesto o ilustrativo?).
2. **Correcciones técnicas E1–E4** (sin necesidad de clasificar): 3-4, 3-3, 2-4, 3-2.
3. **Procedencia de 5-3** y suavizado de la tabla §4.
4. Sin cambio de fondo: lo demás.
Alternativa si el autor no puede clasificar los casos: etiquetar todos como «caso compuesto/ilustrativo» y corregir la frase de 0010, que es lo que mejor se ajusta a lo que el repositorio puede respaldar.
