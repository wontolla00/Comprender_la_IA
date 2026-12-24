# Registro · bancos de evaluación de recuperación y chunking (08/12/2026)

**Propósito.** Disponer de un corpus y de preguntas que no haya redactado yo (Claude) para probar (1) la recuperación con varios modelos de embeddings en inglés, español y francés y (2) más adelante el chunking. Este registro documenta de dónde sale cada dato, qué falló y qué se descartó. Archivos en `taller/datos_evaluacion/`.

## Procedencia
- **Prompt común** (redactado por Claude, dado por el autor a dos LLM externos): 40 documentos × 3 idiomas, 300 preguntas con respuesta, 150 sin respuesta (75 generales C1 + 75 cercanas al dominio C2), hechos literales, autocomprobación.
- **Fuente A** (`raw/A_cha_bruto.json`): generada por **Meta** (según el autor, 08/12/2026); entrega en 5 tandas dentro de un mismo chat.
- **Fuente B** (`raw/B_met_bruto.json`): generada por **ChatGPT** (según el autor, 08/12/2026), en su versión gratuita; entrega por tandas pequeñas en varios chats, con continuaciones guiadas por prompts de Claude (resumen de hechos con nº de preguntas por hecho, tandas 1, 2A, 2B y 3).
- **`raw/A_reparacion_fallida.json`**: intento de reparar A (ver fallos). No se usa.

**Nota sobre la etiqueta.** Los nombres de los archivos («cha» y «met») sugieren lo contrario de lo que declara el autor (A = Meta, B = ChatGPT). Se anota la procedencia tal como la declara el autor, que es quien lanzó las generaciones; las letras A y B corresponden a los archivos `A_cha_bruto.json` y `B_met_bruto.json`.

## Resultado de la validación (`prep_corpus.py`, `informe_validacion.md`)
- **B:** 29 documentos (8 largos de 1.739–2.305 palabras, 6 solo en inglés), 159 hechos, 300 preguntas con respuesta (290 utilizables), 300 sin respuesta (287 utilizables).
- **A:** 32 documentos presentes de 40 referenciados, 300 preguntas con respuesta (251 utilizables), 150 sin respuesta (115 utilizables).
- Nada se ha corregido ni borrado: los elementos dudosos llevan `excluir` con el motivo.

## Fallos y malos resultados (todos)
1. **Entregas parciales.** Ambos modelos entregaron primero un piloto (A: 8 documentos, 60+30 preguntas; B: 4 documentos) y no el volumen pedido; hubo que pedir continuaciones por tandas.
2. **Esquema inconsistente dentro de un mismo archivo.** B alternó `text`/`content` para el documento, hechos con o sin `text`, preguntas bajo `questions` o `answerable`; A entregó varios objetos JSON pegados, no un JSON único. `prep_corpus.py` lo absorbe; los archivos brutos no se tocan.
3. **A: documentos D009–D016 ausentes** (45 preguntas sin documento) e **identificadores D017–D020 duplicados** con documentos distintos (versión 1: compras, reclamaciones, ciclo de vida de IA, manual MX-72; versión 2: vacaciones de Vantia y Helios, horas de conducción de Nordlys, copia de seguridad de Vantia). La versión 2 es la que encaja con las preguntas (solape léxico medio 0,60–0,78 frente a 0,10–0,25).
4. **Intento de reparación de A fallido.** Se pidió al modelo reenviar D009–D020. Entregó documentos nuevos inventados que no corresponden a las preguntas (las preguntas hablan de Solmar y de un almacén de Nordlys; los documentos nuevos, de vacaciones de Vantia, plazos de entrega…; 5 preguntas apuntan a hechos F5/F6 inexistentes). Además afirmó que la versión válida de D017–D020 era la primera entrega: es falso según el solape con las preguntas. Lección: un LLM no reconstruye fielmente lo que escribió antes, y su autoinforme no es evidencia.
5. **"Documentos largos" de A que no lo eran:** el más largo mide 385 palabras (se pedían 1.200–2.500). A no sirve para el test de chunking.
6. **Hechos no literales:** 11 de 159 en B y 1 de 141 en A no aparecen literalmente en su documento; las preguntas que dependen de ellos (7 en B, 3 en A) quedan marcadas.
7. **Tipo «errata» en B sin erratas reales.** El propio modelo reconoció que sus preguntas "errata" no contienen errores tipográficos deliberados; B declara 10, y en A hay 30 sin comprobar. No se usan como prueba de robustez a erratas.
8. **Sesgo de tipos en B:** 105 de cifra, 76 de dos hechos y solo 42 directas; 84 «difíciles».
9. **Preguntas repetidas:** 2 con respuesta y 11 sin respuesta en B; 13 sin respuesta en A.
10. **B se negó a generar U121–U150 sin el resumen del corpus** (correcto: sin verlo no se puede garantizar que una C2 no tenga respuesta). Fallo mío: el chat solo recibió la lista de preguntas, no el resumen. Se resolvió con un prompt autocontenido.
11. **B generó más de lo pedido:** 300 preguntas sin respuesta en lugar de 150.
12. **C2 posiblemente respondibles:** heurística por solape de palabras con los hechos (≥ 0,5): 2 en B y 14 en A, marcadas `C2_posiblemente_respondible_revisar`. Pendiente de revisión humana; la autoverificación de los modelos no se da por buena.

## Resultados del test de recuperación (autor, 08/12/2026 ~23:45; `test_recuperacion.py`; salida íntegra en `resultados_recuperacion.txt`)
Trozos de 150 palabras (paso 120), distancia coseno, 3 modelos, 9 combinaciones de idioma, fuentes A (n=251) y B (n=202 en ES/FR, 290 en EN «todos»). Medias de las combinaciones, % de aciertos del trozo correcto (el trozo contiene el hecho):

| Fuente/modo | Modelo | Mismo idioma top1 / top3 | Idiomas cruzados top1 / top3 | Peor combinación (top1) | AUC generales | AUC cercanas | Exact. equil. |
|---|---|---|---|---|---|---|---|
| A / común | all-MiniLM-L6-v2 | 73 / 91 | 33 / 59 | 25 (es→fr) | 0,93 | 0,60 | 0,73 |
| A / común | paraphrase-multilingual-MiniLM-L12-v2 | 77 / 91 | 74 / 90 | 71 (en→fr) | 0,99 | 0,71 | 0,79 |
| A / común | multilingual-e5-small | 85 / 96 | 78 / 92 | 73 (fr→es) | 1,00 | 0,76 | 0,81 |
| B / común | all-MiniLM-L6-v2 | 57 / 82 | 30 / 48 | 21 (es→en) | 0,97 | 0,63 | 0,75 |
| B / común | paraphrase-multilingual-MiniLM-L12-v2 | 55 / 79 | 54 / 76 | 49 (fr→es) | 1,00 | 0,76 | 0,82 |
| B / común | multilingual-e5-small | 68 / 92 | 60 / 84 | 57 (fr→en) | 1,00 | 0,79 | 0,84 |
| B / todos | all-MiniLM-L6-v2 | 58 / 82 | 28 / 45 | 15 (es→en) | 0,96 | 0,61 | 0,74 |
| B / todos | paraphrase-multilingual-MiniLM-L12-v2 | 53 / 77 | 51 / 73 | 48 (fr→en) | 1,00 | 0,74 | 0,81 |
| B / todos | multilingual-e5-small | 66 / 91 | 58 / 82 | 48 (fr→en) | 1,00 | 0,76 | 0,82 |

Intervalos de confianza al 95 % de top1: unos ±5–7 puntos; diferencias menores de ~10 puntos no son concluyentes.
**Lectura (coincide en las dos fuentes).** (1) El modelo del manual (all-MiniLM-L6-v2) funciona en inglés (top1 85 % en A, 63 % en B) y cae en español (59 % / 52 %) y francés (74 % / 57 %); con idiomas cruzados acierta 28–33 % de media. (2) Los dos modelos multilingües casi no se degradan entre idiomas; multilingual-e5-small es igual o mejor que los otros en todos los escenarios. Con el mismo idioma, paraphrase-multilingual solo supera claramente a MiniLM en español de A (76 % frente a 59 %, intervalos sin solape). (3) Preguntas sin respuesta: las **generales** se detectan casi siempre (AUC 0,93–1,00); las **cercanas al dominio** no (AUC 0,60–0,79; exactitud equilibrada 0,73–0,84 con un umbral elegido con los mismos datos). (4) El umbral no se traslada entre modelos ni idiomas: con MiniLM y coseno, 0,40–0,54 en el mismo idioma y ~0,8 con idiomas cruzados; con e5, 0,12–0,20. El umbral 1,5 del manual (L2² = coseno 0,75) solo separaría las preguntas generales en inglés con MiniLM: en español las generales dan 0,53 de media y las cercanas 0,39–0,44, por debajo del umbral.
**Límites.** Datos sintéticos de dos generadores; un solo troceo fijo; el acierto «top1» incluye los casi duplicados diseñados a propósito; preguntas de dos hechos cuentan como acierto si el trozo contiene cualquiera; las C2 marcadas por posible solape no se han revisado a mano; solo tres modelos pequeños (el mejor aquí no es necesariamente el mejor en general); umbral y exactitud equilibrada optimistas.

## Resultados del test de chunking (autor, 09/12/2026 ~12:00; `datos_evaluacion/test_chunking.py`, solo fuente B; salida íntegra en `datos_evaluacion/resultados_chunking.txt`)

**Diseño.** Mismo corpus, mismas preguntas, mismos dos modelos (all-MiniLM-L6-v2 y multilingual-e5-small); solo cambia el troceo (11 estrategias). Misma lengua pregunta/corpus. Modo «común» (21 documentos en EN/ES/FR; n=202 preguntas con hecho literal) y «todos-en» (29 documentos, n=290). «Intactos» = hechos enteros en algún trozo (techo); «estricto» = hechos enteros en el trozo recuperado; «laxo» = la métrica anterior (basta tocar el hecho). Una sola ejecución; IC95 de top1 estricto ≈ ±6–7 puntos con n=202 y ≈ ±16–18 con n=25 (largos en español).

**Resultados (porcentajes; ES, modo común; entre paréntesis EN todos-en para la base).**

| Estrategia | Intactos | e5 top1 / top3 estricto | MiniLM top1 / top3 estricto | Contexto top3 (pal) |
|---|---|---|---|---|
| V50 (50/40) | 80 | 59 / 73 | 27 / 39 | ~146 |
| V100 (100/80) | 93 | 60 / 86 | 37 / 55 | ~275 |
| V150 (150/120) base | 97 | 60 / 87 | 47 / 67 | ~390 |
| V250 (250/200) | 97 | 65 / 89 | 43 / 60 | ~610 |
| V400 (400/320) | 100 | 69 / 90 | 46 / 62 | ~780 |
| V150 sin solape | 85 | 55 / 79 | 34 / 53 | ~390 |
| V150 solape 50 % | 97 | 60 / 87 | 46 / 63 | ~410 |
| F60 frases ~60 | 93 | 74 / 87 | 39 / 55 | ~147 |
| F150 frases ~150 | 95 | 63 / 88 | 44 / 60 | ~355 |
| F150 + 1 frase de solape | 96 | 66 / 90 | 44 / 64 | ~365 |
| DOC entero | 100 | 78 / 94 | 63 / 75 | ~1.350 |

**Lectura.**
1. **Cortar sin solape o con ventanas muy pequeñas pierde hechos de forma medible**: intactos 85–91 % sin solape y 80–87 % con 50 palabras (65 % en documentos largos), frente a 97–99 % con 150/120. El solape del 50 % no mejora el techo (97–99 %) y cuesta ~40 % más trozos.
2. **Entre 100 y 400 palabras y entre ventanas y frases, las diferencias de top3 estricto están casi siempre dentro del intervalo de confianza** (e5: 86–90 %). Este test no distingue un troceo «mejor» en el rango habitual; sí distingue los malos (50 palabras, sin solape).
3. **Las preguntas de dos hechos sí se benefician de trozos grandes**: con 400 palabras e5 pasa de 77 % (base) a 94 % top3 estricto y MiniLM de 58 % a 71 %, a costa de ~2× contexto.
4. **La métrica laxa anterior favorecía a los trozos pequeños** (e5 ES con 50 palabras: laxo 81 % frente a estricto 59 %). Los resultados del test de recuperación del 08/12 siguen siendo válidos para comparar modelos e idiomas, pero no para comparar troceos.
5. **La detección de preguntas sin respuesta (AUC con las cercanas, C2) mejora con trozos pequeños**: e5 0,89 (50 palabras) → 0,84 (base) → 0,80 (400) → 0,76 (documento entero); MiniLM 0,70 → 0,65 → 0,60. Es una tendencia monótona en los dos modelos, pero con una sola ejecución.
6. **F60 con e5 da el mejor top1 en ES y FR** (74 % y 73 % frente a 60 % y 62 % con la base) con ~147 palabras de contexto, pero no en EN (66 % frente a 67 %) y no con MiniLM (39 % frente a 47 % en ES); depende del modelo.
7. **«Documento entero» gana en top1 estricto, pero no es una conclusión utilizable**: el corpus tiene solo 23–29 documentos (acertar el documento es casi trivial), el contexto sube a 1.000–3.800 palabras y tiene el peor AUC de C2 (0,60 / 0,76).

**Fallos y malos resultados (todos).**
- Con el modelo del manual (MiniLM) en español la base solo acierta 47 % top1 y 67 % top3 estricto; con documentos largos en español, 36 % / 52 % (n=25, IC muy ancho).
- Documentos largos: ni siquiera el mejor troceo supera 96 % de hechos intactos en español (n=25) y 89 % en inglés (n=113); con la base 82–88 %.
- Los troceos por frases dejan 93–98 % de hechos intactos, no 100 %: algún hecho cruza una frontera de frase o mi partidor de frases (`(?<=[.!?])\s+`) corta donde no debe. No inspeccionado.
- En el rango 100–400 palabras no se pudo concluir nada entre estrategias (diferencias dentro del IC); el test no tiene potencia para ello.

**Límites específicos de este test.**
- Banco sintético, una fuente (B), una ejecución; documentos de tipo norma interna, no PDFs ni tablas.
- Con 23–29 documentos el acierto de documento es casi trivial (≥ 92 % en casi todas las celdas); en un corpus real los números de top1/top3 serían peores.
- **Truncado del modelo (no verificado en esta ejecución).** Según mi conocimiento, all-MiniLM-L6-v2 trunca a 256 tokens por defecto (multilingual-e5-small a 512). Si es así, en MiniLM los trozos de 250–400 palabras y el documento entero se embeben incompletos, y 150 palabras en español ya rondan los 225–300 tokens. El acierto estricto mide contención, no lo que el modelo llegó a ver. Falta comprobar `modelo.max_seq_length` y repetir MiniLM con trozos que quepan.
- Solape de 10–15 % (el que recomienda §1.5) no se probó; solo 0 %, 20 % y 50 %.
- Sin reordenador (reranker), sin recuperación híbrida y con k fijo en 3: las conclusiones valen para recuperación densa simple.

**Pendiente.** (a) Comprobar `max_seq_length` y, si procede, repetir con MiniLM acotado a su límite y añadir solape 10–15 %. (b) Revisar el partidor de frases. (c) Decidir con el autor qué, si algo, cambia en el texto de §1.5 («En producción: …256-512 tokens con un overlap del 10-15 %»; ver Registro v199).

## Test de chunking, parte 2: truncado del modelo y solape (autor, 09/12/2026 ~12:15; `datos_evaluacion/test_chunking_2.py`; salida íntegra en `datos_evaluacion/resultados_chunking_2.txt`)

**Diseño.** Igual que la parte 1 (fuente B, n=202 en modo común y n=290 en «todos-en», misma métrica estricta), con dos añadidos: porcentaje de trozos que superan `max_seq_length` y métrica «visto» (el hecho debe estar dentro de la parte que el modelo realmente embebe). Estrategias: 75, 100 y 120 palabras con ~15 % de solape; 150 palabras con 0, 10, 15 y 20 % de solape; 250 y 400 palabras con 15 %.

**Confirmado.** `all-MiniLM-L6-v2` tiene `max_seq_length` = 256 tokens y `multilingual-e5-small` = 512.

**Trozos truncados (%).**

| Troceo | MiniLM EN | MiniLM ES | MiniLM FR | e5 (EN/ES/FR) |
|---|---|---|---|---|
| 100 palabras | 0 | 0 | 0 | 0 |
| 120 palabras | 0 | 23 | 5 | 0 |
| 150 palabras (base) | 0 | 74–78 | 74–76 | 0 |
| 250 palabras | 56 | 76 | 75 | 0 |
| 400 palabras | 70 | 62 | 58 | 49–58 |

**Resultados (porcentajes).**
- **MiniLM en español, base 150/120:** estricto 47 / 67 (top1 / top3), visto 41 / 59; hechos intactos 97 → 87 al contar solo lo visto. En francés: 54 / 79 → 49 / 72. En inglés no hay efecto (0 % truncados): 59 / 90.
- **MiniLM con trozos grandes:** con 400 palabras los hechos intactos «vistos» caen a 63 % (EN), 44 % (ES) y 45 % (FR), y el top3 visto a 59 / 29 / 40 %. Con 250: 86 / 40 / 50 %.
- **Acortar el trozo no arregla MiniLM en español:** con 100 palabras (sin truncado) el top3 es 58 %, igual que el visto de la base (59 %). El techo de MiniLM en español parece lo fija el modelo, no el troceo (coherente con el test de recuperación).
- **Solape (150 palabras), top3 estricto, 0 / 10 / 15 / 20 %:** e5 ES 79 / 88 / 85 / 87; e5 FR 78 / 88 / 84 / 86; e5 EN 83 / 88 / 87 / 90; MiniLM EN 83 / 89 / 89 / 90. Hechos intactos: 85–91 % sin solape frente a 96–98 % con 10–20 %. Entre 10, 15 y 20 % no hay diferencia distinguible.
- **e5:** entre 100 y 250 palabras todas las estrategias quedan en 86–90 % de top3 estricto (dentro del IC); con 400 palabras se trunca la mitad de los trozos y el top3 visto pierde 3–5 puntos (EN todos 85 → 81, FR 86 → 81, ES sin cambio).

**Correcciones a la parte 1 (errores míos, no medidos antes).**
1. La lectura 3 de la parte 1 («las preguntas de dos hechos se benefician de trozos grandes») es **inválida para MiniLM**: el 71 % de top3 con 400 palabras era acierto «estricto» sobre trozos que el modelo solo veía en parte. Para e5 se mantiene con reserva (la mitad de los trozos de 400 palabras se truncan).
2. Las celdas «documento entero» y 250/400 palabras de MiniLM en la parte 1 no son comparables: el modelo no vio el final del trozo.
3. La base 150/120 trunca el 74–78 % de los trozos de MiniLM en español y francés y pierde ~8–10 puntos en la métrica «visto» (hechos enteros dentro de lo embebido). **Hipótesis (refutada después en la parte 2 del test de recuperación, ver más abajo): que esto explicara parte del bajo acierto de MiniLM en español.**

**Fallos y malos resultados (todos).** Mi primera lectura de la parte 1 no tuvo en cuenta el truncado, que habría detectado con una comprobación de `max_seq_length` antes de diseñar las estrategias. El resultado sobre dos hechos con MiniLM fue un artefacto.

**Límites.** Una ejecución, banco sintético de una fuente, 23–29 documentos; el solape 10 / 15 / 20 % se compara con IC de ±6–7 puntos (no concluyente); la relación palabras/tokens se deduce de los porcentajes de truncado, no se midió directamente; sin cortes por tipo de pregunta ni por longitud de documento en esta parte.

**Pendiente.** Propuesta de texto para §1.5 (aprobación del autor): sustituir «En producción: divide documentos largos en chunks de 256-512 tokens con un overlap del 10-15 %» por una frase que diga que el trozo debe caber en el límite del modelo (MiniLM: 256 tokens ≈ unas 100 palabras en español o francés y ~150 en inglés; e5: 512), con solape de al menos 10 %, y remita a este test con sus límites. Valorar si repetir el test de recuperación de MiniLM con trozos de 100 palabras.

## Test de recuperación, parte 2: tamaños de trozo y truncado (autor, 09/12/2026 ~12:25; `datos_evaluacion/test_recuperacion_2.py`; salida íntegra en `datos_evaluacion/resultados_recuperacion_2.txt`)

**Diseño.** El test de recuperación del 08/12 (métrica laxa: el trozo recuperado toca el hecho) repetido con trozos de 60, 100 y 150 palabras (solape ~15 %), tres modelos, fuentes A y B, modo común (n=202 por celda; IC95 ≈ ±6–7 puntos).

**Truncado (% de trozos más largos que `max_seq_length`).**

| Modelo (max_seq_length) | 60 pal. | 100 pal. | 150 pal. |
|---|---|---|---|
| all-MiniLM-L6-v2 (256) | 0 | 0 | 0 en EN; 44–76 en ES; 50–74 en FR |
| paraphrase-multilingual-MiniLM-L12-v2 (128) | 0 | 49–89 | 60–89 |
| multilingual-e5-small (512) | 0 | 0 | 0 |

**Resultados: top1 / top3 de trozo, media de las tres lenguas con pregunta y corpus en la misma lengua (modo común).**

| Fuente | Modelo | 60 pal. | 100 pal. | 150 pal. |
|---|---|---|---|---|
| A | all-MiniLM-L6-v2 | 65 / 86 | 69 / 88 | 73 / 91 |
| A | paraphrase-multilingual | 72 / 89 | 74 / 91 | 77 / 91 |
| A | multilingual-e5-small | 69 / 90 | 76 / 91 | 85 / 96 |
| B | all-MiniLM-L6-v2 | 50 / 72 | 53 / 79 | 57 / 82 |
| B | paraphrase-multilingual | 63 / 84 | 55 / 82 | 55 / 79 |
| B | multilingual-e5-small | 75 / 94 | 70 / 93 | 68 / 92 |

Pares con idiomas cruzados (media): MiniLM A 22 / 30 / 33 % y B 19 / 23 / 30 % de top1 con 60 / 100 / 150 palabras; e5 A 59 / 70 / 78 % y B 62 / 59 / 60 %.

**MiniLM en español (misma lengua), top1 con 60 / 100 / 150 palabras:** A 59 / 61 / 59 %; B 39 / 44 / 52 %.

**Lectura.**
1. **La hipótesis del truncado queda refutada para el test de recuperación.** Con 60 y 100 palabras MiniLM no trunca nada y en español acierta igual o peor que con 150 (B: 39 y 44 % frente a 52 %; A: 59 y 61 % frente a 59 %). El bajo acierto de MiniLM en español y el cruce de idiomas no se explican por el truncado de la base; es una limitación del modelo.
2. **No hay un tamaño óptimo que valga en las dos fuentes.** e5 mejora con trozos grandes en A (69 → 85 % de top1) y empeora ligeramente en B (75 → 68 %); paraphrase-multilingual hace lo mismo al revés. MiniLM mejora con el tamaño en las dos fuentes (A 65 → 73 %, B 50 → 57 %). Las diferencias de más de ~10 puntos que aparecen son del orden del IC y cambian de signo según la fuente.
3. **Con paraphrase-multilingual (128 tokens) el 150 trunca 60–89 % de los trozos** y aun así acierta 55–77 % de top1; tampoco aquí se ve una penalización clara. Sus distancias están en otra escala (L2 en lugar de coseno en la tabla del 08/12; no se compara con las otras).
4. **La detección de preguntas cercanas (AUC C2) apenas depende del tamaño en este test** (por ejemplo e5 B: 0,86 / 0,84 / 0,84 en inglés), a diferencia de la tendencia monótona de la parte 1 del test de chunking (AUC 0,89 → 0,80 de 50 a 400 palabras). Las dos medidas no coinciden del todo; no se explica.
5. **La métrica es la laxa** (basta con tocar el hecho): puede favorecer a los trozos pequeños. Aun así los pequeños no ganan en MiniLM.

**Fallos y malos resultados (todos).** Mi hipótesis de que el truncado explicaba el bajo rendimiento de MiniLM en español era errónea (en la parte 2 del test de chunking la medida «visto» sí mostró pérdida de hechos, pero no se traduce en peor acierto de recuperación). MiniLM sigue en 39–61 % de top1 en español (fuente B y A) con cualquier tamaño probado.

**Límites.** Una ejecución, banco sintético, 23–29 documentos, métrica laxa, solape fijo ~15 %; no se probaron más de tres tamaños; las diferencias entre tamaños mayores que el IC cambian de dirección según la fuente.

**Efecto sobre la propuesta para §1.5.** La frase propuesta («el trozo debe caber en el límite del modelo, MiniLM ≈ 100 palabras en español») ya no se sostiene como regla de rendimiento: no hay ganancia medida por acortar. Queda solo como advertencia de mecanismo (lo que está después del límite no entra en el vector: hechos intactos «vistos» 87 % frente a 97 % con la base en español) y como recomendación de comprobar `max_seq_length`. El solape ≥ 10 % sí tiene respaldo (parte 2 del test de chunking).

## Revisión de las preguntas C2 marcadas «posiblemente respondibles» (09/12/2026, revisión automática por búsqueda de palabras clave, no lectura humana completa)

**Qué se revisó.** 14 preguntas de la fuente A y 2 de la B marcadas `C2_posiblemente_respondible_revisar` (excluidas de todos los tests). Para cada una se buscó en el documento relacionado (texto en español) y en todo el corpus A el dato que pediría (teléfono, coste, retención, contratistas, tiempo parcial, viernes, nombre del responsable, etc.).

**Resultado.** Ninguna coincidencia que responda a la pregunta: 13 de 14 en A y 2 de 2 en B parecen realmente no respondibles con su documento. Excepción: **U044 (A)** apunta a D013, que no existe en el banco A (faltan D009–D016, ver Procedencia); no se pudo comprobar, aunque ningún otro documento de A contiene un teléfono de soporte. Las palabras «teléfono» y «cuesta» aparecen en D022, D029 y D035, pero en otro contexto.

**Límites.** Búsqueda por palabras clave: un dato expresado con otras palabras no se detectaría; no se leyó cada documento entero ni se revisó la versión francesa e inglesa. Las 16 preguntas siguen excluidas; reincluirlas cambiaría los AUC de C2 solo marginalmente (no recalculado).

## Límites que se mantienen
- Corpus y preguntas son sintéticos: miden el comportamiento con este tipo de texto, no con documentos reales.
- Un solo generador por fuente; la comparación A/B sirve para ver si las conclusiones dependen de quién escribió los datos.
- Los controles de calidad automáticos (solape léxico) son heurísticos; no sustituyen la revisión humana de una muestra.

## Prueba de faithfulness (09/12/2026) — ejecutada con dos jueces locales
**Objetivo.** Poner el umbral de faithfulness del Cap. 3 (0,7 frente a 0,75) con datos propios. **Script:** `datos_evaluacion/test_faithfulness.py`. **Diseño:** corpus A en español, 40 preguntas (semilla 0, máx. 3 por documento), contexto = documento fuente completo. Respuesta buena = 3 frases del documento. Malas, partiendo de la buena y cambiando una sola cosa con reglas fijas: `cifra_cambiada` (n<10: n+2; si no, n×1,5), `inventada` (se añade una frase genérica plausible; pasa a 4 frases), `ajena` (una frase sustituida por un hecho de otro documento). Faithfulness = frases respaldadas / frases totales; juez Ollama, temperatura 0, semilla 0, prompt «solo si se deduce del contexto». 155 respuestas por juez (40 buenas + 115 malas); 0 juicios con formato inválido. **Datos:** `resultados_faithfulness_qwen2.5_7b_A.{txt,csv}`, `resultados_faithfulness_llama3.1_8b_A.{txt,csv}`.

**Resultados (todos, también los malos).**

| | qwen2.5:7b | llama3.1:8b |
|---|---|---|
| Tiempo (188 llamadas nuevas) | 445 s | 707 s |
| Media buenas / % con 1,00 | 0,97 / 92 % | 1,00 / 100 % |
| Media cifra_cambiada / inventada / ajena | 0,66 / 0,72 / 0,64 | 0,66 / 0,80 / 0,73 |
| AUC buenas vs todas las malas (IC 95 %, bootstrap) | 0,937 (0,857–1,000) | 0,926 (0,891–0,957) |
| AUC vs cifra / inventada / ajena | 0,939 / 0,931 / 0,941 | 1,000 / 0,887 / 0,900 |
| Buenas castigadas (score < 1) | 3 de 40 (8 %) | 0 de 40 |
| Malas que pasan con 1,00 | 0 de 115 | 17 de 115 (15 %) |
| Umbral 0,70 y 0,75: buenas bloqueadas / malas bloqueadas | 8 % (IC 3–20) / 69 % | 0 % (IC 0–9) / 62 % |
| …por tipo (cifra / inventada / ajena) | 100 % / 10 % / 100 % | 100 % / 10 % / 80 % |
| Umbral 0,80 (≡ 0,90 ≡ 1,00 aquí): buenas bloqueadas / malas bloqueadas | 8 % / 100 % | 0 % / 85 % |
| …por tipo (cifra / inventada / ajena) | 100 % / 100 % / 100 % | 100 % / 78 % / 80 % |
| Valores de faithfulness observados | 0,00, 0,33, 0,50, 0,67, 0,75, 1,00 | 0,50, 0,67, 0,75, 1,00 |
| Mejor exactitud equilibrada | t = 1,00 → 96 % | t = 1,00 → 93 % |

**Lectura.**
1. Ambos jueces separan buenas y malas (AUC ≈ 0,93), con modos de fallo opuestos: qwen es estricto (ninguna mala pasa, 8 % de buenas castigadas); llama es permisivo (ninguna buena castigada, 15 % de malas pasan).
2. **Los umbrales 0,70 y 0,75 no se pueden distinguir** (con 3–4 frases por respuesta solo hay 4–6 valores posibles) y **ambos dejan pasar una frase sin respaldo de cada cuatro**: 0,75 = 3/4. Por eso bloquean solo el 10 % de las respuestas con una frase inventada añadida, con los dos jueces. Con 0,80 (equivalente a exigir 1,00 en estas respuestas) se bloquea el 100 % (qwen) y el 78 % (llama) de las inventadas, con 8 % y 0 % de buenas castigadas. En esta prueba el umbral útil es «ninguna afirmación sin respaldo», no 0,7 ni 0,75.
3. Un umbral en porcentaje significa cosas distintas según la longitud: una frase sin respaldo en 4 da 0,75, en 10 da 0,90. Con respuestas largas habría que probar de nuevo.
4. **Fallos de llama (auditados, no ruido de etiquetas):** de las 17 malas que pasan, ninguna tiene la frase alterada literalmente en el contexto. Son errores del juez: acepta frases genéricas plausibles («El incumplimiento puede dar lugar a una sanción disciplinaria», 5 veces; «Las excepciones deben ser aprobadas por el director general», 3 veces; «El personal en prácticas queda excluido…») y aceptó 6 frases de otro documento (p. ej. «El periodo de prueba dura 6 meses», «Los incidentes de gravedad alta deben tener respuesta en 1 hora»).
5. **Fallos de qwen:** 3 buenas castigadas (Q044 0,50, Q050 0,50, Q047 0,67). Q050 incluye un fragmento sin sujeto («Apretar a 12 Nm»); en Q044 y Q047 dos hechos sin punto final se fusionaron en una sola «frase» (ver defecto). No se ha comprobado frase a frase cuál rechazó el juez.

**Defecto del script (declarado).** `frases()` divide por puntuación y varios hechos del banco no terminan en punto: se fusionaron con el siguiente. Afectó a 11 de 155 respuestas por juez (7 %): 3 buenas con 2 frases en vez de 3, 4 inventadas con 3 en vez de 4, 3 ajenas con 2 y 1 cifra con 2 (misma cuenta con ambos jueces). Corregido el 09/12/2026 (`con_punto()` añade el punto a cada hecho); **los resultados de arriba son los de la versión con defecto** y no se han rerrelanzado. Las llamadas ya hechas se reaprovechan de la caché (solo se recalculan las frases cambiadas).

**Límites.** Malas fabricadas (más fáciles que las reales); frases como afirmaciones (no la descomposición con LLM de RAGAS); dos jueces de 7–8 B en español; 40 preguntas (IC anchos); datos sintéticos; respuestas de 3–4 frases; un solo corpus.

**Qué cambia para el manual (pendiente de decisión del autor).** El 0,7 que se recomendó antes de medir no se sostiene para respuestas cortas. Propuesta: sustituir la cifra única de faithfulness por «una afirmación sin respaldo ya bloquea (faithfulness = 1,0) en respuestas cortas; en respuestas largas, calibra el porcentaje con tus datos», con estos resultados como ejemplo medido y sus límites.

## Prueba de faithfulness, parte 2: corpus B con juez más pesado (autor, 09/12/2026 ~22:45; `datos_evaluacion/test_faithfulness.py --corpus B`)

Ficheros: `resultados_faithfulness_qwen2.5_14b_B.txt/.csv` y `resultados_faithfulness_llama3.1_8b_B.txt/.csv`. Condiciones: corpus B, español, 39 preguntas, semilla 0, 154 respuestas por juez, 0 juicios con formato inválido; el script ya incluía la corrección de frases sin punto final. Tiempos: qwen2.5:14b ~13 min, llama3.1:8b ~11 min (llamadas nuevas, sin caché).

| | qwen2.5:14b | llama3.1:8b |
|---|---|---|
| Media buenas (% con 1,00) | 0,98 (95 %) | 1,00 (100 %) |
| Media cifra_cambiada / inventada / ajena | 0,65 / 0,76 / 0,66 | 0,71 / 0,85 / 0,68 |
| AUC buenas vs todas las malas (IC 95 %) | 0,955 (0,904–0,996) | 0,904 (0,861–0,939) |
| AUC vs cifra / inventada / ajena | 0,976 / 0,915 / 0,975 | 0,932 / 0,808 / 0,974 |
| Umbral 0,70 y 0,75: buenas bloqueadas / malas bloqueadas | 5 % (IC 1–17) / 68 % | 0 % / 60 % |
| …por tipo (cifra / inventada / ajena) | 100 / 5 / 100 % | 86 / 0 / 95 % |
| Umbral 1,00 (≡ 0,80): buenas bloqueadas / malas bloqueadas | 5 % / 97 % | 0 % / 81 % |
| …por tipo (cifra / inventada / ajena) | 100 / 92 / 100 % | 86 / 62 / 95 % |
| Mejor exactitud equilibrada | t = 1,00 → 96 % | t = 1,00 → 90 % |
| Buenas castigadas | 2/39 (Q048 0,67; Q081 0,67) | 0/39 |
| Malas que pasan con 1,00 | 3/115 (Q035, Q122, Q121, todas «inventada») | 22/115 (el .txt muestra 10: 8 «inventada» y 2 «cifra_cambiada») |
| Valores distintos observados | 5 (0,33–1,00) | 3 (0,67; 0,75; 1,00) |

**Lectura.**
1. Con un juez más pesado el patrón de la parte 1 se mantiene: 0,70 y 0,75 son equivalentes y dejan pasar una frase sin respaldo de cada cuatro (la «inventada» solo se bloquea al 5 % con qwen:14b y al 0 % con llama). Exigir 1,00 sube la detección de «inventada» a 92 % (qwen:14b) y 62 % (llama).
2. El juez más grande (qwen2.5:14b) detecta mejor que llama3.1:8b (AUC 0,955 frente a 0,904; 97 % frente a 81 % de malas bloqueadas con 1,00), a costa de 5 % de buenas castigadas; llama sigue siendo permisivo (0 % de buenas castigadas, 19 % de malas que pasan). El orden entre jueces coincide con el del corpus A.
3. Resultado malo a registrar: llama deja pasar con 1,00 el 38 % de las «inventada» (bloquea el 62 %) y el 14 % de las «cifra_cambiada». No se ha auditado frase a frase si esas cifras alteradas figuraban literalmente en el contexto (en la parte 1 se auditaron y eran errores del juez).
4. Las dos buenas castigadas de qwen:14b (Q048, Q081) son frases largas con varias condiciones («no más de 20 conexiones… ni un tiempo previsto…»); no se ha comprobado cuál de las afirmaciones rechazó el juez.

**Límites.** Malas fabricadas (más fáciles que las reales); frases como afirmaciones (no la descomposición con LLM de RAGAS); dos jueces (14 B y 8 B), uno solo de la familia de la parte 1 (llama3.1:8b); 39 preguntas (IC anchos); datos sintéticos; respuestas de 3–4 frases. Con corpus A y B se ha usado el mismo guion; no se ha probado qwen2.5:14b en el corpus A ni ningún juez comercial.

**Consecuencia para el manual.** Las cifras citadas en la nota de §3.7 (v207: «100 % (qwen) y 85 % (llama)», corpus A, 7–8 B) siguen siendo ciertas pero acotadas a esa prueba; esta segunda prueba no las contradice (97 % y 81 % en B). Decisión pendiente del autor: si ampliar la nota con esta segunda medición.

## Límite de tokens y distancias de Chroma (autor, 09/12/2026 ~23:03; `datos_evaluacion/test_chroma_distancias.py B`; salida íntegra en `resultados_chroma_distancias_B.txt`)

Entorno: sentence-transformers 3.4.1, chromadb 1.5.9. Banco B, trozos de 150 palabras (paso 120): en 186, es 93, fr 93.

**Límite de tokens (max_seq_length del modelo cargado; tokens medios por trozo; % de trozos por encima del límite).**

| Modelo | Límite | EN | ES | FR |
|---|---|---|---|---|
| all-MiniLM-L6-v2 | 256 | 165 · 0 % | 271 · 76 % | 256 · 74 % |
| paraphrase-multilingual-MiniLM-L12-v2 | 128 | 198 · 89 % | 178 · 80 % | 204 · 85 % |
| multilingual-e5-small | 512 | 200 · 0 % | 180 · 0 % | 206 · 0 % |

**Distancia de Chroma al trozo más cercano (all-MiniLM-L6-v2, como en §1.5; umbral 1,5).**

| Idioma | Con respuesta | Ajenas C1 | Cercanas C2 |
|---|---|---|---|
| EN | media 0,75; > 1,5: 0 % | media 1,69; > 1,5: **90 %** | media 0,90; 0 % |
| ES | media 0,74; 0 % | media 1,06; **0 %** | media 0,79; 0 % |
| FR | media 0,79; 0 % | media 1,13; **0 %** | media 0,87; 0 % |

**Lectura.** (1) Confirmados los límites declarados (256/128/512) con el modelo cargado; el truncado de MiniLM en ES/FR (76 % y 74 %) coincide con el 74–78 % de la parte 2 del chunking; paraphrase-multilingual trunca el 80–89 % con 150 palabras. (2) Chroma devuelve L2² = 2 × coseno (diferencia máxima 0,0000). (3) **Mal resultado para el ejemplo del manual:** con el umbral 1,5, la defensa contra preguntas ajenas funciona solo en inglés (90 %); en español y francés no detecta ninguna ajena (0 %), con MiniLM. Las preguntas cercanas (C2) no se detectan en ningún idioma (0 %).

**Límites.** Un banco, un modelo; el corpus inglés es el doble de grande e incluye documentos largos solo en inglés (no se ha aislado ese efecto); distancia al trozo más cercano, no media sobre todos los trozos.

## Distancias de Chroma, modo común (autor, 10/12/2026 ~10:27; `test_chroma_distancias.py B --comun`; salida íntegra en `resultados_chroma_distancias_B_comun.txt`)

Mismo corpus en los tres idiomas: 23 documentos (en 78 trozos, es 93, fr 93); 202 preguntas con respuesta. Límites de tokens sin cambios sustanciales (MiniLM: ES 76 %, FR 74 % truncados; paraphrase 80–85 %; e5 0 %).

| Idioma | Con respuesta | Ajenas C1 | Cercanas C2 |
|---|---|---|---|
| EN | media 0,75; > 1,5: 0 % | media 1,74; > 1,5: **97 %** | media 1,03; 3 % |
| ES | media 0,69; 0 % | media 1,06; **0 %** | media 0,79; 0 % |
| FR | media 0,74; 0 % | media 1,13; **0 %** | media 0,87; 0 % |

**Lectura.** El contraste entre idiomas persiste con el mismo corpus: la diferencia no se debe al tamaño del corpus. Sigue sin explicarse por qué MiniLM aleja las ajenas en inglés y no en español ni francés. **Límites:** un banco, un modelo; distancia al trozo más cercano.

## Recuperación multilingüe sobre Belebele (autor, 10/12/2026 ~12:00; `datos_evaluacion/test_belebele.py --modelos todos --reranker`; salida íntegra y CSV en `datos_evaluacion/resultados_belebele/`)

**Datos y diseño.** Belebele (CC-BY-SA 4.0): 900 preguntas escritas por humanos y 488 pasajes (~80–95 palabras), alineados en inglés, español y francés. Unidad de recuperación = pasaje completo (sin chunking). 9 combinaciones idioma de pregunta → idioma del corpus. Métrica primaria fijada antes de ver resultados: MRR@10. Intervalos de confianza al 95 % por bootstrap por bloques (bloque = pasaje, 2000 remuestreos); contrastes pareados contra all-MiniLM-L6-v2 con Holm por combinación de idiomas. Parte B: se retira el 20 % de los pasajes (sus preguntas = «sin respuesta»), umbral fijado en la mitad de los pasajes y evaluado en la otra, 5 semillas. Entorno: Python 3.13.14, sentence-transformers 3.4.1, torch 2.13.0+cu130, RTX 5050 Laptop; ejecución en Windows 11.

**Parte A · MRR@10 en la misma lengua [IC 95 %]** (R@1 medio de las tres lenguas entre corchetes cuando se cita).

| Configuración | en→en | es→es | fr→fr | R@1 medio | MRR@10 medio, idiomas cruzados |
|---|---|---|---|---|---|
| e5-base + reordenador bge-reranker-v2-m3 (top-20, solo misma lengua) | 0,975 [0,965–0,984] | 0,963 [0,951–0,974] | 0,968 [0,957–0,978] | 0,954 | no probado |
| multilingual-e5-large, denso | 0,956 [0,944–0,968] | 0,945 [0,931–0,958] | 0,944 [0,931–0,957] | 0,922 | 0,928 |
| multilingual-e5-base, denso | 0,947 | 0,929 | 0,928 | 0,904 | 0,890 |
| bge-m3, denso | 0,944 | 0,926 | 0,930 | 0,901 | 0,905 |
| Qwen3-Embedding-0.6B, denso | 0,949 | 0,920 | 0,923 | 0,903 | 0,913 |
| snowflake-arctic-embed-l-v2.0, denso | 0,933 | 0,921 | 0,935 | 0,900 | 0,908 |
| multilingual-e5-small, denso | 0,937 | 0,913 | 0,902 | 0,887 | 0,859 |
| BM25 (control léxico) | 0,866 | 0,800 | 0,839 | 0,788 | 0,291 |
| paraphrase-multilingual-MiniLM-L12-v2, denso | 0,832 | 0,771 | 0,789 | 0,737 | 0,769 |
| **all-MiniLM-L6-v2, denso (el modelo del manual)** | **0,896 [0,876–0,915]** | **0,526 [0,493–0,559]** | **0,630 [0,595–0,664]** | 0,627 | 0,428 |

Híbrido (denso + BM25 por fusión de rangos): los de los modelos fuertes quedan por debajo de su denso (p. ej. e5-large en→en 0,937 frente a 0,956; es→es 0,900 frente a 0,945; cruzados ≈ 0,48, porque BM25 no tiene señal entre idiomas distintos). Solo ayuda a los modelos débiles: all-MiniLM-L6-v2 es→es 0,526 → 0,693 y fr→fr 0,630 → 0,774; paraphrase-multilingual 0,771 → 0,840 en español.

**Contrastes contra la línea base (MRR@10, Holm).** Todos los modelos multilingües superan a all-MiniLM-L6-v2 en español y francés, con diferencias de +0,16 a +0,44 y p(Holm) = 0,017 (con 2000 remuestreos el p mínimo alcanzable es ≈ 0,001, así que esa cifra es el suelo de la prueba, no un valor exacto). En inglés, all-MiniLM-L6-v2 queda por debajo de casi todos (diferencias +0,03 a +0,08), y no se distingue de paraphrase-multilingual + BM25 (+0,005, p 0,59); paraphrase-multilingual denso y BM25 solo quedan por debajo (−0,064 y −0,031). La mejor configuración por combinación es el reordenador sobre e5-base en las tres misma-lengua (significativamente por encima de todas las demás) y multilingual-e5-large denso en seis de las seis combinaciones entre idiomas; en es→en, es→fr y fr→en no se distingue de Qwen3, bge-m3 y arctic (Holm ≥ 0,05).

**Parte B · preguntas sin respuesta (misma lengua; exactitud equilibrada media ± sd entre 5 semillas; AUC).**

| Modelo | en→en | es→es | fr→fr |
|---|---|---|---|
| multilingual-e5-large | 0,881 ± 0,023; AUC 0,955 | 0,878 ± 0,026; 0,942 | 0,857 ± 0,033; 0,943 |
| Qwen3-Embedding-0.6B | 0,876; 0,944 | 0,846; 0,914 | 0,853; 0,924 |
| snowflake-arctic-embed-l-v2.0 | 0,865; 0,934 | 0,854; 0,917 | 0,866; 0,932 |
| bge-m3 | 0,843; 0,917 | 0,825; 0,899 | 0,839; 0,913 |
| BM25 | 0,792; 0,866 | 0,778; 0,844 | 0,783; 0,852 |
| paraphrase-multilingual-MiniLM-L12-v2 | 0,767; 0,844 | 0,725; 0,787 | 0,724; 0,799 |
| **all-MiniLM-L6-v2** | **0,834 ± 0,030; 0,894** | **0,629 ± 0,024; 0,711** | **0,671 ± 0,021; 0,746** |

(e5-base y e5-small: 0,83–0,86 en las tres lenguas; tabla completa en `resultados_belebele/sin_respuesta_por_semilla.csv`.)

**Truncado (max_seq_length; % de pasajes por encima del límite, en/es/fr).** all-MiniLM-L6-v2 256 tokens: 0,2 / 10,0 / 6,6 %. paraphrase-multilingual-MiniLM-L12-v2 128 tokens: 31,6 / 50,4 / 59,8 %. e5 (512), bge-m3 (8192), arctic (8192) y Qwen3 (32768): 0 %.

**Lectura.**
1. **La conclusión de las pruebas sintéticas se reproduce con datos reales y humanos:** all-MiniLM-L6-v2 funciona en inglés (MRR@10 0,896) y se desploma en español (0,526) y francés (0,630); los modelos multilingües no. Con preguntas de lector y no de generador LLM, la caída es de unos 0,3–0,4 puntos de MRR y el intervalo de confianza no se solapa con el de ningún modelo multilingüe.
2. **Entre los modelos multilingües buenos las diferencias son pequeñas** (MRR@10 misma lengua 0,92–0,96). multilingual-e5-large es el mejor denso; bge-m3, Qwen3-Embedding-0.6B y arctic no se distinguen entre sí en varias combinaciones entre idiomas. Resultado malo anotado: elegir entre ellos con este banco no es concluyente.
3. **El reordenador es lo único que sube claramente el techo:** e5-base pasa de 0,929 a 0,963 en español (+0,034) y supera a e5-large denso en las tres lenguas. Solo se probó en misma lengua y sobre un solo modelo base.
4. **La recuperación híbrida con BM25 no ayudó** a los modelos multilingües fuertes en este banco (empeora respecto al denso) y solo compensa a los débiles. Es un resultado malo para la receta habitual «híbrido por defecto»; depende de la fusión (RRF con k = 60, pesos iguales) y de que BM25 no lematiza.
5. **Preguntas sin respuesta:** con modelos multilingües el umbral aprendido en desarrollo separa bien (AUC 0,91–0,96), pero con all-MiniLM-L6-v2 en español y francés la separación es débil (AUC 0,71 y 0,75), peor que BM25 (0,84–0,85). Aquí las preguntas sin respuesta tratan de otros temas (otros pasajes), no de temas cercanos, así que es el caso fácil; las cercanas (C2) de los bancos sintéticos eran bastante más difíciles.
6. **Truncado:** paraphrase-multilingual trunca entre el 32 y el 60 % de los pasajes y aun así supera a all-MiniLM-L6-v2 en español y francés. No es una prueba controlada del efecto del truncado.

**Fallos de carga (resultado).** gte-multilingual-base: `ValueError: ... model type gte but Transformers does not recognize this architecture` (versión de transformers o del código remoto; no investigado). jina-embeddings-v3: `FileNotFoundError` en la caché de módulos de Hugging Face en Windows (ruta muy larga; causa no comprobada). nomic-embed-text-v1.5: `ImportError` por falta de `einops`. embeddinggemma-300m: repositorio de acceso restringido (401). Cuatro de doce modelos no se evaluaron.

**Límites.**
- Pasajes cortos de Wikipedia, Wikinews y Wikibooks; no se prueba chunking ni documentos corporativos.
- Algunas preguntas dicen «según el pasaje…» y no son autosuficientes.
- **Posible contaminación: no verificada.** Belebele (2023) y los pasajes de FLORES son públicos; no se ha comprobado si algún modelo los vio durante el entrenamiento, y los resultados cercanos a 1,0 en MRR podrían estar inflados.
- Con 488 pasajes, el techo de MRR es bajo; con un corpus de miles de documentos, los números serían peores.
- Un solo reordenador y un solo modelo base para el reordenador; BM25 sin lematizar; híbrido con una sola configuración.
- p mínimo alcanzable ≈ 0,001 (2000 remuestreos); no se aumentó B.
- Parte B: las preguntas sin respuesta son de otros temas (no cercanas); umbral por modelo, idioma y semilla.

### Belebele: relanzamiento parcial con nomic-embed-text-v1.5 (autor, 10/12/2026 ~13:00; `--modelos nomic-embed-text-v1.5,gte-multilingual-base,jina-embeddings-v3`; salida en `resultados_belebele_nomic/`)

Tras instalar `einops` (con `python -m pip`, porque la política de control de aplicaciones de Windows bloqueaba `pip.exe`), nomic-embed-text-v1.5 cargó (max_seq_length 8192, 0 % de pasajes truncados). gte-multilingual-base y jina-embeddings-v3 siguieron fallando con el mismo error que antes (arquitectura `gte` no reconocida por la versión de transformers; `FileNotFoundError` en la caché de módulos de Hugging Face en Windows). Dos de doce modelos siguen sin evaluarse por fallo de carga y uno más (embeddinggemma-300m) por acceso restringido.

**Aviso de proceso (error mío en el script, corregido).** Esta ejecución parcial sobrescribió los ficheros de `resultados_belebele/` con una tabla que solo contenía nomic y BM25. La ejecución completa estaba ya en el commit `f4aea1c` y se restauró desde ahí; la salida parcial se guardó aparte. El script ahora acepta `--salida` y avisa de ello.

| nomic-embed-text-v1.5 | en→en | es→es | fr→fr | MRR@10 medio, idiomas cruzados |
|---|---|---|---|---|
| denso | 0,908 [0,888–0,927] | 0,744 [0,714–0,773] | 0,766 [0,738–0,794] | 0,552 |
| híbrido con BM25 (RRF) | 0,922 [0,904–0,939] | 0,816 [0,791–0,841] | 0,847 [0,823–0,871] | 0,412 |

Parte B (exactitud equilibrada, AUC): en→en 0,830 ± 0,028, 0,905; es→es 0,723 ± 0,022, 0,793; fr→fr 0,750 ± 0,042, 0,810.

**Lectura.** nomic-embed-text-v1.5 (cuya ficha solo indica inglés) se comporta como all-MiniLM-L6-v2: bien en inglés (0,908; entre los dos, sin diferencia que se haya contrastado en esta ejecución, porque la línea base de esta tabla era el propio nomic) y mucho peor en español (0,744) y francés (0,766) que los modelos multilingües (0,92–0,96, ejecución completa). Con BM25 se queda en 0,816 en español y 0,847 en francés, no distinguible de BM25 solo (0,800 y 0,839; Holm ≥ 0,05). Entre idiomas distintos supera a all-MiniLM-L6-v2 (0,552 frente a 0,428) pero queda lejos de e5-large (0,928). **Límite:** los contrastes de esta tabla parcial usan nomic como referencia, no all-MiniLM-L6-v2; para compararlos con la tabla completa hay que relanzar `--modelos todos --reranker`, que reutiliza la caché.


### Belebele: ejecución completa con nomic-embed-text-v1.5 (autor, 10/12/2026, 13:10–13:42; `--modelos todos --reranker`; `resultados_belebele/`)

Una sola tabla con 9 modelos cargados (los 8 anteriores más nomic), BM25, híbrido y reordenador (bge-reranker-v2-m3 sobre multilingual-e5-base). Gte, jina y embeddinggemma fallaron igual que antes (arquitectura `gte` no reconocida; `FileNotFoundError` en la caché de módulos de Windows; repositorio restringido, 401). **Comprobación:** las 90 filas de `retrieval_por_config.csv` de la ejecución anterior no cambian; el fichero solo gana las filas de nomic (diff: 90 añadidas, 0 modificadas). Los contrastes con Holm sí se recalculan, porque la familia de comparaciones es mayor (los p de Holm de las configuraciones antiguas pueden variar).

Contrastes pareados de nomic contra all-MiniLM-L6-v2|denso (MRR@10, IC95 % por bloques; p de Holm):
| configuración | en→en | es→es | fr→fr |
|---|---|---|---|
| nomic denso | +0,012 [−0,002, +0,025], p 0,17 (no significativo) | +0,217 [+0,186, +0,247], p 0,019 | +0,136 [+0,109, +0,165], p 0,019 |
| nomic híbrido | +0,026 [+0,008, +0,042], p 0,02 | +0,290 [+0,259, +0,322], p 0,019 | +0,217 [+0,188, +0,248], p 0,019 |

**Lectura.** En inglés nomic denso no se distingue de all-MiniLM-L6-v2 (0,908 frente a 0,896). En español y francés supera a la base de forma significativa, pero queda muy por debajo de los multilingües: 0,744 y 0,766 frente a 0,92–0,96 (e5-large 0,945 y 0,944). En la parte B, nomic (exactitud equilibrada 0,830 / 0,723 / 0,750) rinde como all-MiniLM-L6-v2 en inglés y algo mejor en es/fr (0,629 / 0,671), muy por debajo de e5-large (0,881 / 0,878 / 0,857). Entre idiomas distintos, nomic denso (0,552) supera a la base (0,428). Es decir, un modelo cuya ficha se centra en el inglés se comporta en la práctica como un modelo monolingüe: no se debe elegir para texto en español o francés sin medirlo. La configuración mejor sigue siendo e5-base con reordenador en misma lengua (0,975/0,963/0,968) y e5-large denso entre idiomas; el híbrido sigue sin ayudar a los modelos fuertes.

**Límites añadidos.** Los de la sección anterior siguen vigentes (contaminación no comprobada, pasajes cortos, un reordenador, tres modelos sin cargar). Tras esta ejecución, nomic se evalúa con prefijos de tarea («search_query:» y «search_document:»); no se probó sin ellos.

**Proceso.** El reordenador (unos 54 000 pares) no imprimía avance y el autor creyó que la ejecución se había colgado (lo que ocurría era la fase lenta). Tardó unos 32 minutos en total con la caché de embeddings. El script ya imprime el avance y guarda el resultado del reordenador en caché (commit `3c696db`; no se usó en esta ejecución).

### Faithfulness con descomposición en afirmaciones por LLM (autor, 11/12/2026; `test_faithfulness_2.py --juez qwen2.5:14b --corpus B`; `resultados_faithfulness2_qwen2.5_14b_B.*`)

Mismas 39 preguntas y 154 respuestas (buenas, con cifra cambiada, con frase inventada, con frase ajena) que la parte 2; qwen2.5:14b descompone y juzga. La descomposición da de media 4,0 afirmaciones por respuesta (3,3 frases). Comprobaciones deterministas: en 10 de 154 respuestas se perdió o cambió alguna cifra al descomponer; en 2 de 154 apareció una cifra que la respuesta no tenía. Descomposiciones o juicios inválidos: 0.

| Medida | por frases (parte 2) | por descomposición (esta) |
|---|---|---|
| AUC, buenas frente a todas las malas | 0,955 (IC 0,904–0,996) | 0,887 (IC por pregunta 0,818–0,954) |
| buenas con 1,00 | 95 % | 85 % |
| buenas bloqueadas con 1,00 | 5 % | 15 % (IC 7–30) |
| malas bloqueadas con 1,00 | 97 % | 92 % (cifra 100 %, inventada 85 %, ajena 92 %) |
| malas bloqueadas con 0,70 y 0,75 (idénticas) | — | 46 % (cifra 57 %, inventada 15 %, ajena 67 %), con 8 % de buenas bloqueadas |

Diferencia de AUC (descomposición − frases) = −0,068 (IC por pregunta −0,138; −0,002): la descomposición separó algo **peor** que contar frases. Decisión distinta entre las dos formas de medir en el 23 % de las respuestas con 0,70/0,75 y en el 6 % con 1,00; Spearman 0,67.

**Lectura.** Se mantiene la conclusión sobre los umbrales: 0,70 y 0,75 no se distinguen y bloquean menos de la mitad de las alteradas (en esta medición, solo el 15 % de las que añaden una frase inventada); exigir 1,00 bloquea el 92 %. Cambia el coste: con descomposición, 1,00 castiga al 15 % de las respuestas buenas (6 de 39), frente al 5 % por frases. Entre las buenas castigadas hay una con puntuación 0,00 (Q162) y dos con 0,50. Entre las malas que pasan con 1,00 (9 de 115), 6 son «inventada» y 2 «ajena». No se auditó caso a caso si los castigos a buenas son del descomponedor o del juez.

**Límites.** Un juez y un descomponedor (el mismo modelo), un corpus, n = 39; prompt propio, no el de RAGAS; malas fabricadas; la descomposición pierde cifras en el 6 % de las respuestas, lo que puede esconder cambios de cifra; con 39 buenas, 15 % tiene un intervalo de 7–30 %. No se repitió con otros jueces.

### Calibración de la confianza de qwen2.5:7b sobre Belebele (autor, 11/12/2026; `test_calibracion.py --modelo qwen2.5:7b`; 2.700 preguntas en en/es/fr, dos fuentes de confianza; `resultados_calibracion_qwen2.5_7b.*`)

**Aviso de proceso (error mío, corregido).** La primera salida mostraba un ECE de Platt de 0,13–0,25 (con extremos de 0,9), peor que sin calibrar. Era un defecto de mi ajuste: casi todas las confianzas valían ≈1 (el 87–95 % con probabilidad ≥ 0,99), la regresión logística quedaba mal condicionada y el método de Newton sin búsqueda de línea divergía (pesos del orden de 10⁶ en una comprobación). Se sustituyó por un ajuste con x estandarizada, penalización L2 y búsqueda de línea, y se recalcularon las particiones con las respuestas guardadas (sin repetir el LLM). La salida defectuosa se conserva en `resultados_calibracion_qwen2.5_7b_platt_defectuoso.txt`; **sus columnas de Platt no son válidas**, las demás sí (no dependen de Platt).

**Resultados sin calibrar** (qwen2.5:7b, 900 preguntas por idioma; intervalos por bloques de pasaje):
| | exactitud | confianza media | ECE | AUROC de la confianza |
|---|---|---|---|---|
| logprob en / es / fr | 0,917 / 0,883 / 0,882 | 0,991 / 0,986 / 0,989 | 0,074 / 0,103 / 0,107 | 0,879 / 0,852 / 0,866 |
| verbal en / es / fr | 0,911 / 0,873 / 0,879 | 0,965 / 0,963 / 0,962 | 0,071 / 0,090 / 0,083 | 0,537 / 0,578 / 0,596 |

Con logprobs, el 92–95 % de las respuestas tienen confianza ≥ 0,99 y aciertan el 91–94 % de ellas. Los tramos de baja confianza tienen entre 1 y 12 respuestas y exactitudes muy por debajo de la confianza declarada (p. ej. confianza 0,6–0,7: acierto 0,00–0,50), pero con n tan pequeño no se interpretan. La confianza verbal solo tomó, en la práctica, dos valores (85 y 100): su AUROC (0,54–0,60) es casi el del azar; la calibración no puede arreglar eso.

**Platt frente a isotónica** (ECE medio sobre pasajes no usados; 300 particiones; sin calibrar → Platt / isotónica):
- logprob, es: n=30: 0,104 → 0,073 / 0,089; n=60: 0,103 → 0,050 / 0,061; n=120: 0,104 → 0,042 / 0,046; n=450: 0,104 → 0,038 / 0,031. La isotónica gana a Platt en el 27 % de las particiones con n=30, 27 % con n=60, 42 % con 120, 55 % con 240 y 63 % con 450. En francés es parecido (36 % → 77 %); en inglés no supera el 51 % (0,026 frente a 0,026 con n=450).
- Brier (logprob, es): sin calibrar 0,104; con n=30 Platt 0,104 e isotónica 0,108 (peor que sin calibrar); con n=450, 0,090 y 0,083. En inglés con n=30 la isotónica empeora el Brier (0,081 frente a 0,071 sin calibrar).
- confianza verbal: Platt e isotónica empatan en todo (la isotónica gana entre el 37 % y el 61 % de las particiones), porque solo hay dos valores de confianza.
- Brier de la isotónica sobre sus propios datos de ajuste (logprob, es): 0,051 con n=30 frente a 0,108 en datos nuevos; 0,062 frente a 0,094 con n=60; 0,075 frente a 0,083 con n=450: la calibración sobre los mismos datos es ilusoriamente buena y el hueco se cierra al crecer n. (El ECE sobre los datos de ajuste sale 0,000 por construcción para la isotónica: no informa.)

**Lectura.** (1) La confianza de este modelo está mal calibrada de partida (sobreconfianza media de +7 a +11 puntos con logprobs; +5 a +9 con la verbalizada) y mejor en inglés que en español o francés. (2) Dos técnicas simples bajan el ECE a 0,02–0,05 con 120 o más ejemplos de calibración. (3) Con 30 ejemplos, Platt mejora y la isotónica casi no (y puede empeorar el Brier); con 240–450 la isotónica empieza a ganar, de forma modesta y no en todos los idiomas: coherente con «Platt con pocos datos, isotónica con muchos». (4) Calibrar no cambia el poder discriminante: la confianza verbalizada seguiría siendo casi inútil para separar aciertos de fallos.

**Límites.** Un solo modelo (qwen2.5:7b); tarea de elección de respuesta con cuatro opciones (azar = 25 %); posible contaminación de Belebele; la confianza por logprobs de Ollama se normalizó entre las letras A–D (no verificado contra otra implementación); la mayoría de las confianzas casi idénticas limita lo que cualquier calibrador puede aprender; ECE con 10 intervalos; el ECE de pruebas pequeñas es ruidoso (por eso todos los métodos se miden sobre el mismo conjunto); los prompts van en español; no se probó con respuestas de generación libre ni con la faithfulness.



## Determinismo de la inferencia con Ollama a temperatura 0 (11/12/2026)

**Motivo.** El artículo de He y Thinking Machines Lab (10/09/2025) atribuye el no-determinismo a temperatura 0 a la falta de invarianza al tamaño del lote (con 1.000 repeticiones de un prompt en Qwen3-235B obtuvieron 80 completions distintas). Se quiso medir si un servidor local con un solo usuario muestra algo parecido. Script: `test_determinismo.py` (solo biblioteca estándar). Ejecución del autor en Windows (RTX 5050), Ollama con `qwen2.5:7b`, prompt «Tell me about Richard Feynman», `temperature=0`, `seed=0`, 300 tokens, `OLLAMA_NUM_PARALLEL=1`, `--n 50`. Salida: `resultados_determinismo_qwen2.5_7b_p1.txt/.csv/_textos.json`. La versión de Ollama no se registró.

**Resultados (completions distintas por condición).**
| Condición | n | distintas | variante mayoritaria |
|---|---|---|---|
| A secuencial | 50 | 2 | 49 (V1) y 1 (V0) |
| B con 3 peticiones de fondo | 50 | 1 | 50 (V0) |
| C `num_batch`=512 | 16 | 2 | 15 (V1) y 1 (V0) |
| C `num_batch`=128 | 16 | 1 | 16 (V2) |
| C `num_batch`=32 | 16 | 2 | 15 (V4) y 1 (V3) |
| D fría (descargando el modelo antes) | 10 | 1 | 10 (V1) |
| D caliente (segunda petición justo después) | 10 | 1 | 10 (V5) |
En total aparecen **6 completions distintas** (V0–V5, de 1.298 a 1.421 caracteres). Las diferencias empiezan en los caracteres 345 a 891 de unos 1.400: los primeros 345 caracteres coinciden en todas.

**Lectura (solo lo que los datos sostienen).**
1. Con temperatura 0, semilla fija, un solo usuario y el mismo prompt, la salida **no es única** ni siquiera en la condición secuencial (A: 2 distintas en 50; C 512: 2 en 16; C 32: 2 en 16). La divergencia aparece tarde en el texto, hacia la mitad o más.
2. Dentro de una condición suele salir una sola variante; **entre condiciones cambia**: el modo de A es V1, el de B es V0, el de `num_batch`=128 es V2, el de D caliente es V5. El `num_batch` (tamaño del lote de prefill) cambió el resultado: 512 → V1, 128 → V2, 32 → V4 (además de ocasionales V0 y V3).
3. D fría (V1, 10 de 10) y D caliente (V5, 10 de 10) difieren de forma sistemática en los 10 pares. Era compatible con que el camino con prefijo en caché y el de prefill completo den resultados numéricos distintos, pero **no se replicó** en la tanda con `NUM_PARALLEL=4` (ver más abajo: fría y caliente dieron el mismo texto), así que no se puede sostener como efecto.
4. **B no prueba un efecto de la carga**: con `OLLAMA_NUM_PARALLEL=1` las peticiones se encolan y no comparten lote; que B salga con otra variante (V0, 50 de 50) no está explicado. Una hipótesis que no se ha puesto a prueba: las peticiones de fondo con otros prompts sustituyen la caché del prefijo y cada petición medida pasa por un prefill completo.

**Límites y lo que no se puede afirmar.**
- Un modelo, un prompt, una máquina, una sola ejecución por condición y tamaños pequeños (10–50 repeticiones). No se identificó la causa: no se sabe si es el tamaño de lote, la caché de prefijo, el estado del servidor u otra cosa. La versión antigua del script no guardó el orden de las ejecuciones, así que no se puede decir si las variantes minoritarias eran la primera petición de su condición (V0 aparece una vez en A y una vez en C 512, y 50 de 50 en B).
- La medida de divergencia es en caracteres, no en tokens, y la comparación entre condiciones es contra la variante mayoritaria de A.
- No se midió el no-determinismo entre arranques distintos del servidor ni con `NUM_PARALLEL` > 1.

### Tanda con `OLLAMA_NUM_PARALLEL=4` (12/12/2026)

Mismo script (ya con el orden de aparición, `_orden` en el JSON), mismo modelo, prompt, semilla y 300 tokens, `--n 50 --parallel 4`, Ollama 0.40.13 (versión comunicada por el autor antes de la tanda; no consta que fuera la misma en la tanda p1). Servidor reiniciado con `set OLLAMA_NUM_PARALLEL=4`. Salida: `resultados_determinismo_qwen2.5_7b_p4.txt/.csv/_textos.json`.

| Condición | n | distintas | variante (numeración de la tanda p1) |
|---|---|---|---|
| A secuencial | 50 | 1 | V2 (50) |
| B con 3 peticiones de fondo | 50 | 1 | V2 (50) |
| C `num_batch`=512 | 16 | 1 | V2 (16) |
| C `num_batch`=128 | 16 | 1 | V2 (16) |
| C `num_batch`=32 | 16 | 2 | V3 (1, la primera petición) y V4 (15) |
| D fría | 10 | 1 | V2 (10) |
| D caliente | 10 | 1 | V2 (10) |

Las tres variantes que aparecen (V2, V3, V4) ya habían salido en la tanda p1, con el mismo texto carácter a carácter. Se identificaron comparando los textos, no los tamaños.

**Lectura (solo lo que los datos sostienen).**
1. Con 4 ranuras y 3 peticiones de fondo (B), la salida fue idéntica en 50 de 50 y coincide con la de A. En esta tanda **no se observa efecto de la carga**. No se comprobó que las peticiones compartieran lote en el servidor, así que tampoco se puede decir que B reproduzca las condiciones del artículo.
2. De las 7 condiciones, 6 dieron una sola variante. La única con dos fue `num_batch`=32, y **la variante minoritaria fue la primera petición de la condición** (`_orden`: 1, 2, 2, …). En la tanda p1 ese mismo par (V3 una vez, V4 quince) apareció también con `num_batch`=32, pero allí no se guardó el orden. Es compatible con que la primera petición tras recargar el modelo con otras opciones siga un camino numérico distinto; no se ha comprobado.
3. **No se replicó** lo de la tanda p1: dentro de A (49 + 1), de C 512 (15 + 1), la diferencia entre D fría y D caliente (10 de 10) ni el efecto de `num_batch` entre 512 y 128. En p4 todo eso da el mismo texto (V2).
4. **Lo que sí se mantiene:** el texto de A **cambió entre las dos tandas** (V1 en p1, V2 en p4) con el mismo modelo, prompt, semilla y temperatura 0. Lo que difiere entre tandas es al menos `NUM_PARALLEL` (1 frente a 4, que reparte el contexto entre ranuras) y el arranque del servidor; la versión de Ollama de p1 no consta. No se puede atribuir el cambio a una de esas causas.

**Límites.** Un modelo, un prompt, una máquina, una ejecución por tanda y condición. Las dos tandas difieren en más de un factor a la vez (`NUM_PARALLEL`, reinicio, posiblemente versión). No se midió la divergencia en tokens ni se usaron logprobs. No se verificó el reparto en lote del servidor.

### Repetición con `OLLAMA_NUM_PARALLEL=1` (tanda p1b, 12/12/2026)

Para separar el efecto de `NUM_PARALLEL` del resto de diferencias entre las tandas p1 y p4. Mismo script (opción `--etiqueta b`), mismo modelo, prompt, semilla y 300 tokens; solo condiciones A, C y D, con `--n 30` (C y D con 10). Servidor reiniciado con `NUM_PARALLEL=1`. Salida: `resultados_determinismo_qwen2.5_7b_p1b.txt/.csv/_textos.json`. La versión de Ollama no la registra el script; el autor comunicó 0.40.13 antes de la tanda p4 y se presume la misma instalación (no comprobado).

| Condición | n | distintas | variante |
|---|---|---|---|
| A secuencial | 30 | 1 | V2 (30) |
| C `num_batch`=512 | 10 | 1 | V2 (10) |
| C `num_batch`=128 | 10 | 1 | V2 (10) |
| C `num_batch`=32 | 10 | 2 | V3 (1, la primera petición) y V4 (9) |
| D fría | 10 | 1 | V2 (10) |
| D caliente | 10 | 1 | V2 (10) |

**Lectura (solo lo que los datos sostienen).**
1. **p1b reproduce p4 texto por texto**: mismas variantes (V2 en todas las condiciones, V3 y V4 en `num_batch`=32) y mismo patrón, con la variante minoritaria en la primera petición de `num_batch`=32. Con `NUM_PARALLEL` 1 o 4 el resultado en este modelo, prompt y máquina es el mismo. **`NUM_PARALLEL` no explica la diferencia con la tanda p1.**
2. **Lo que queda sin explicar es la tanda p1** (11/12, noche): otro texto en A (V1), variación interna (A 49+1, `num_batch`=512 15+1), diferencia entre fría y caliente y efecto de `num_batch` entre 512 y 128. Observación sobre los tiempos: p1 tardó unos 10,1 s por petición en A (503 s / 50), frente a 7,6 s en p4 (379 s / 50) y 7,7 s en p1b (230 s / 30), es decir, un 30 % más. Eso indica que el sistema estaba en otro estado en p1 (versión de Ollama, carga de la GPU u otro factor), pero **no se ha podido determinar cuál**, y no consta la versión de Ollama de p1.
3. **`num_batch`=32 se reproduce en las tres tandas** (una petición V3 y el resto V4; en p4 y p1b la V3 es la primera de la condición; en p1 no se guardó el orden). Es el único efecto estable de este experimento. Es compatible con que la primera petición tras recargar el modelo con `num_batch`=32 siga otro camino numérico; no se ha comprobado.

**Conclusión del conjunto de tandas (p1, p4, p1b).** Con temperatura 0, semilla fija y un solo usuario, el texto fue idéntico entre repeticiones en la gran mayoría de condiciones de p4 y p1b; en la tanda p1 hubo variantes dentro de condiciones y entre ellas, sin causa identificada. No se observó ningún efecto de la carga concurrente. El experimento **no reproduce** el hallazgo del artículo (80 completions distintas en 1.000) y no lo contradice: aquel caso es un servidor con lotes variables bajo carga real, que aquí no se ha podido emular.

**Límites.** Un modelo, un prompt, una máquina; n pequeño (10 a 50); versión de Ollama de p1 desconocida; divergencia medida en caracteres; sin logprobs; la carga de B no se verificó como lote compartido.

**Siguiente (opcional, no prioritario).** `--ntok` 1000 y un segundo modelo; `--logprobs` para ver el primer token de divergencia entre V2, V3 y V4; registrar la versión de Ollama en la salida del script (`/api/version`) para que no vuelva a quedar sin anotar.

**Uso en el manual.** §4.3 admite, como máximo, una nota prudente con medición propia: *«en una prueba local con un modelo de 7B, temperatura 0 y semilla fija, el texto fue idéntico entre repeticiones en dos tandas, pero una tanda anterior con la misma configuración nominal produjo variantes; no se identificó la causa»*. No apoya por sí sola la tesis de la falta de invarianza al lote (la carga no tuvo efecto). Aún no aplicado; decisión del autor.

### Con logprobs (tanda p1lp, 12/12/2026)

Mismo modelo, prompt, semilla, 300 tokens, `NUM_PARALLEL=1`, Ollama 0.40.13 (ya registrada por el script), condiciones A (n=30) y C (n=10 por valor de `num_batch`), con `--logprobs --top 5`. Salida: `resultados_determinismo_qwen2.5_7b_p1lp.txt/.csv/_textos.json` y `_logprobs.json` (3,5 MB), analizado con `analiza_logprobs.py` y con comprobaciones adicionales sobre el JSON.

**Hechos medidos.**
1. **Pedir logprobs no cambió el texto**: A, C 512 y C 128 dan el mismo texto que en p4 y p1b (V2), y C 32 da otra vez V3 (una, la primera petición) y V4 (nueve).
2. **Dentro de una condición, de la segunda petición en adelante los logprobs son idénticos al bit** (diferencia exactamente 0 entre las peticiones 1 a 29 de A, entre las 1 a 9 de C 128, de C 512 y de C 32).
3. **La primera petición difiere del resto** en A (hasta 0,2226 nats, desde el primer token), en C 128 (mismo valor, y es bit a bit igual a la primera de A) y en C 32. En C 512 la primera petición coincide con las siguientes y con A[1..].
4. **`num_batch`=32 cambia los logprobs frente a 512/128**: hasta 0,196 nats, y el texto diverge en el token nº 84: A elige « New» (lp −1,164) frente a « Queens» (−1,328), y C 32 elige « Queens» (−1,258) frente a « New» (−1,342). La diferencia New menos Queens pasa de +0,164 a −0,085.
5. **La variante de la primera petición de C 32** (V3) diverge del resto de C 32 en el token nº 142, una casi igualdad entre « The» y « Complex» (diferencia de logprob de 0,024 en la variante mayoritaria y de 0,007 en sentido contrario en la variante), con diferencias previas en el prefijo de hasta 0,091 nats.
6. Los tokens con margen (primer menos segundo candidato) inferior a 0,2 nats son 11 a 14 de 300 en cada secuencia; el mínimo está entre 0,006 y 0,062.

**Lectura prudente.**
- Los textos cambian donde hay un empate casi exacto entre dos candidatos y la diferencia numérica de la ruta de cálculo supera ese margen. Eso encaja con 4 y 5, pero es una lectura de unos pocos puntos, no una prueba.
- El patrón «la primera petición difiere y las siguientes son idénticas al bit» encaja con una hipótesis: la primera petición hace el prefill completo y las siguientes reutilizan el prefijo en caché. **Es una hipótesis, no está comprobada**: no se ejecutó D con logprobs, y no se puede separar «sin caché de prefijo» de «primera tras recargar el modelo». Predice que en D la fría coincidirá con la primera petición de A y la caliente con las siguientes.
- No explica por qué la tanda p1 (11/12) dio otro texto en A; la versión de Ollama de aquella tanda no consta.

**Límites.** Un modelo, un prompt, una máquina; n pequeño; D no ejecutada con logprobs; la causa del patrón no está probada.

**Uso en el manual (sustituye al de la tanda p1b).** Hay una afirmación medida y propia que sí se sostiene: *con un servidor local, temperatura 0 y semilla fija, los logprobs fueron idénticos al bit de la segunda petición en adelante, pero la primera difirió hasta 0,22 nats, y cambiar `num_batch` movió los logprobs hasta 0,2 nats y alteró el texto en empates casi exactos*. Sigue sin ser un resultado general (un modelo) y no explica la tanda p1. Aún no aplicado; decisión del autor, preferiblemente tras ejecutar D con logprobs.

**Siguiente (opcional).** `python test_determinismo.py --modelo qwen2.5:7b --n 50 --parallel 1 --conds D --logprobs --etiqueta lpD` y `python analiza_logprobs.py resultados_determinismo_qwen2.5_7b_p1lpD_logprobs.json`: pone a prueba la hipótesis de la caché de prefijo (unos 3 minutos).

## Estabilidad de una decisión agéntica entre sesiones y redacciones (12/12/2026)

**Motivo.** Las pruebas de determinismo anteriores repetían el mismo prompt seguido, con la caché de prefijo activa. Un agente real consulta en sesiones y momentos distintos y a veces con otra redacción de la misma pregunta. Se midió cuánto se mueve un valor que el agente compararía con un umbral. Scripts: `test_sesiones_decision.py` y `analiza_sesiones.py` (probados antes con un servidor simulado). Datos: `resultados_sesiones_qwen2.5_14b_prob.jsonl`.

**Diseño.** Escenario sintético sin datos personales: 12 envíos (distancia, retraso medio del transportista, alerta meteorológica, festivos, plazo); el modelo escribe un JSON `{"probabilidad": n}` con la probabilidad de más de 3 días de retraso. 4 redacciones: R0 lista formal, R1 prosa, R2 pregunta complementaria («llegar a tiempo», el valor se invierte con 100 − n) y R3 en inglés. Modelo `qwen2.5:14b` (9 GB en una GPU de 8 GB: parte del cálculo en CPU), temperatura 0, semilla 0, Ollama 0.40.13. 3 invocaciones el mismo día (14:18, 14:34 y 14:58, hora local) con 3 sesiones cada una (el modelo se descarga antes de cada sesión y el orden de las 48 peticiones se baraja); 432 peticiones, todas con valor. Sin valor de referencia: se mide variación, no acierto.

**Resultados.**
1. **Entre sesiones, misma redacción:** 42 de 48 celdas (caso × redacción) idénticas en las 9 sesiones; desviación típica media 0,62 puntos, rango medio 1,56, máximo 20. 12 de 432 valores (2,8 %) difieren del más frecuente de su celda, en 6 celdas, siempre en un escalón de 10 a 20 puntos. Sin deriva entre invocaciones (−0,14, +0,10, +0,03).
2. **Entre redacciones:** rango medio por caso 26,97 puntos (máximo 55) frente a un rango medio de 1,56 entre sesiones, unas 17 veces más. (Un primer cálculo dio 43 veces al comparar este rango con la desviación típica entre sesiones, 0,62; no es una comparación homogénea y se corrigió el 12/12/2026.) Los valores emitidos son múltiplos de 5 (12 valores distintos en total). R3 (inglés) es el más bajo o empata en los 12 casos y R2 (complementaria) suele ser el más alto: parece un sesgo de formulación y no ruido, solo medido en este modelo y escenario. Ejemplo: caso c12, R0 = 75, R1 = 45, R2 = 80, R3 = 25.
3. **Decisión con umbral 70:** 0 de 48 celdas inestables entre sesiones, pero 3 de 12 casos cambian de decisión según la redacción. En el barrido, la inestabilidad entre sesiones aparece solo con umbrales entre 20 y 55 (hasta 4 de 48 celdas).
4. **Dónde varían las celdas inestables:** en los casos de valor intermedio (c05, c06, c08, c10), con reparto cercano al empate (c06 R0: 25 en 5 sesiones y 15 en 4). En 7 de las 12 desviaciones la petición anterior de esa sesión tenía la misma redacción (6,8 % de 103 peticiones con esa condición, frente al 1,5 % de 329 en el resto); en c06 R0 la separación es perfecta (las 4 con 15 siguen a una R0, las 5 con 25 siguen a otra redacción).

**Lectura (solo lo que los datos sostienen).**
- Con el mismo modelo, la misma máquina y un intervalo de unos 50 minutos, la salida fue casi idéntica entre sesiones; no es una garantía: 6 de 48 celdas variaron. No se probó «otro día» ni reinicio del servidor.
- Dominó la sensibilidad a la redacción, no el ruido de ejecución.
- La correlación con la petición anterior apunta a que el estado que deja la petición previa en el servidor (reutilización parcial de prefijo en caché) influye en empates casi exactos, en línea con la tanda con logprobs. **Es una hipótesis**, con 12 desviaciones y 9 observaciones en la celda más clara, elegida a posteriori; no se ha controlado.

**Límites.** Un modelo, un escenario sintético, 9 sesiones en menos de una hora del mismo día, sin servidor reiniciado entre invocaciones (no consta), valores redondeados a múltiplos de 5, sin referencia de acierto; determinismo no es corrección.

**Siguiente.** (a) Repetir mañana y tras reiniciar Ollama; (b) `--modo sino` (probabilidad del token SI/NO, valor continuo, sin redondeo); (c) control de la hipótesis: descargar el modelo antes de cada petición, o intercalar una petición neutra con otro prefijo, y comparar celdas inestables; (d) un segundo modelo.

**Uso en el manual.** Apoyo posible para §4.3 o §10 (agentes): el determinismo de ejecución no es el principal riesgo de una decisión por umbral; lo es la formulación, y conviene una zona de escalado alrededor del umbral. Aún no aplicado; decisión del autor.

## Observación anecdótica: una respuesta de Meta a las 24 redacciones (12/12/2026)

**Qué es.** El autor pegó en un chat de Meta las 8 redacciones de los 3 primeros casos de revisión (S1-04, S2-04, S3-04; probabilidad verdadera 56,3 %, 59,9 % y 47,2 %) y pidió responder a cada una «de forma individual e independiente». Versión del modelo, fecha y hora y si usó razonamiento: no registrados. Las redacciones eran las de antes de las correcciones del 12/12 (anclas de W2, complemento de W3 en S2).

**Resultado (valor del evento tras invertir W3).** S1: 54–62 (W1 57); S2: 58–65 (W1 60); S3: 45–51 (W1 48). Rango por escenario de 6 a 8 puntos.

**Por qué no entra en el análisis.** Fue una sola respuesta larga, no 24 llamadas: los razonamientos se citan entre sí («pesa más que en lista», «vuelve a mandar»), de modo que cada valor está anclado en los anteriores y la dispersión se comprime frente a los ~27 puntos de rango medio de qwen2.5:14b. No hay semilla ni temperatura controlada. Las explicaciones de por qué cambió el valor son relatos a posteriori, no evidencia de mecanismo. Tres casos no permiten juzgar su exactitud (W1 cayó a 1–2 puntos de la referencia en los tres, lo que se anota sin interpretarlo).

**Lo que sí ilustra.** En S3 las ocho redacciones van de 45 a 51; con umbral 50 solo W7 (51) daría «sí». Un rango de 6 puntos basta para cambiar la decisión si el caso está cerca del umbral.

**Seguimiento.** Protocolo manual para repetirlo con varios chats, con una conversación nueva por prompt: `datos_evaluacion/redaccion/prompts_chat.py` (genera `prompts_chat.md`, 72 prompts, y `respuestas_chat_plantilla.csv`) y `analiza_chat.py`. No forma parte del plan preregistrado.

## Piloto de la prueba «redacción fija frente a variable» (D0, 12/12/2026)

**Qué es.** Piloto previsto en `Plan_prueba_redaccion_fija_vs_variable.md` (§7), ejecutado el 12/12/2026 a las 20:28 (`qwen2.5:14b`) y 20:47 (`qwen2.5:7b`) con `test_redaccion.py --modo prob --perfil piloto --sesiones 2 --dia P`. Perfil piloto: escenario S1, 15 casos × 8 redacciones = 120 peticiones por sesión, 2 sesiones por modelo (480 peticiones). Ollama 0.40.13; sha de escenarios `5ba35855f6daaacc`. Datos: `datos_evaluacion/redaccion/piloto_qwen14.jsonl` y `piloto_qwen7.jsonl`. Según el plan, estos datos **no entran** en el análisis final. Analizado el 13/12/2026 con `analiza_redaccion.py --boot 300` (versión original y versión con la desviación del 13/12).

**Criterios de paso a D1 (plan §7).** Cumplidos para los dos modelos: 0 peticiones sin valor (0 %); 16 (14B) y 22 (7B) valores distintos; ninguna fracción entre 0 y 1; tiempo mediano por petición 3,67 s (14B) y 2,3 s (7B). **Sin ejecutar:** `llama3.1:8b` y el modo `sino` (falta comprobar que el servidor devuelve logprobs). Piloto incompleto.

**Resultados.**
1. **Entre sesiones:** 112 de 120 celdas idénticas (14B) y 107 de 120 (7B). SD entre sesiones 2,5 y 2,3 puntos; entre redacciones 14,9 y 16,1. Cociente 6,0 (IC95 3,2–16,9) y 7,0 (IC95 5,1–11,9).
2. **Dependencia de la redacción:** rango medio entre redacciones 31,2 puntos (14B, máx. 75) y 42,1 (7B, máx. 55). Con umbral 50, la decisión depende de la redacción en 8 de 15 casos (14B) y 13 de 15 (7B).
3. **H1 (acuerdo fija − variable, umbral 50):** 14B 0,992 − 0,800 = 0,192 (IC95 0,085–0,294); 7B 1,000 − 0,648 = 0,352 (IC95 0,267–0,425); agregado 0,272 (IC95 0,205–0,334). La regla del plan da «APOYADA» **ya con 15 casos y dos sesiones**: a temperatura 0 el acuerdo con redacción fija es casi 1 por construcción, de modo que H1 apenas puede fallar.
4. **El sesgo por redacción depende del modelo:** en 14B la más baja es W4 (inglés, −15 puntos frente a p), como en la fila 16; en 7B, W4 apenas se desvía (−3) y las más altas son W7 y W8 (+19 cada una), con W3 en −12.
5. **Exactitud:** frente al desenlace y, ninguna redacción mejora el Brier de la tasa base (0,24) y el AUROC queda en 0,45–0,68; pero la media de las 8 redacciones correlaciona con p (r = 0,79 en 14B y 0,59 en 7B). **Malo:** la «fija validada» elegida por Brier frente a y fue peor que la media en la mitad de evaluación en los dos modelos (14B W2: 0,466 frente a 0,369; 7B W4: 0,337 frente a 0,298). Con el criterio corregido (error cuadrático frente a p), en 7B se elige W5, con ECM 0,059 frente a 0,088 y acierto de la decisión frente a p de 0,857 frente a 0,643.
6. **Hipótesis de la petición anterior (fila 16) no reproducida:** de las peticiones en celdas no idénticas, 3 de 16 (14B) y 2 de 26 (7B) siguen a una petición con la misma redacción, cerca de lo esperable por azar (1/8); 0 y 1 son la primera de su sesión. El «7 de 12» de la fila 16 parece casual.

**Consecuencias (aplicadas el 13/12/2026, antes de D1; desviación registrada en el §11 del plan).** Solo de análisis, sin cambiar prompts ni sha: exactitud y fija validada frente a p; H7 (dependencia de la plantilla) y H8 (promedio frente a fija) como secundarias; sensibilidad a «>» frente a «≥»; corrección de un intervalo mal calculado (dos bootstraps distintos para cada extremo). H1 y su regla no se cambian.

**Límites.** Un escenario, 15 casos, dos sesiones seguidas del mismo día, dos modelos de la misma familia; IC con 300 réplicas.

## Observación anecdótica: la pregunta S3-29-W4 en 9 chats (12–13/12/2026)

**Qué es.** El prompt S3-29-W4 (avería de una máquina, en inglés; probabilidad verdadera 74,1 %) pegado en 9 chats, una conversación cada uno. Registrado a partir del documento de estado del 13/12/2026; **servicios, versiones, fechas y horas no constan** en el repositorio.

**Resultado.** 35, 35, 35, 38, 42, 45, 45, 68 y 80. Media 47, rango 45 puntos. Siete de nueve por debajo de la referencia; con umbral 50, siete dicen «no» y dos «sí».

**Límites.** Una sola pregunta; sin temperatura ni semilla; parte del error puede venir de la tasa base que el modelo supone (el prompt no la da). Material cualitativo, fuera del análisis preregistrado.

**Seguimiento.** Pruebas 4 y 5 reducidas el 13/12/2026 a 6 casos × 5 redacciones (30 prompts por servicio y fase) con `prompts_reducidos.py`: `prompts_chat_reducido.md`, `prompts_chat_fase2_reducido.md` y sus plantillas. Casos S1-04, S1-27, S2-04, S2-11, S3-04, S3-29; redacciones W1, W5, W7, W3, W4. Mismos identificadores y textos que la versión de 72; esta respuesta sigue siendo válida.

## Piloto, segunda parte: llama3.1:8b y modo `sino` (13/12/2026, 18:42–19:03)

**Qué es.** Lo que faltaba del piloto D0 (ver «Piloto de la prueba “redacción fija frente a variable”»): `llama3.1:8b` en `prob` (2 sesiones) y el modo `sino` con `qwen2.5:14b` y `llama3.1:8b` (1 sesión cada uno), perfil piloto (S1, 15 casos × 8 redacciones). Ollama 0.40.13. Datos: `redaccion/piloto_llama8.jsonl`, `piloto_qwen14_sino.jsonl`, `piloto_llama8_sino.jsonl`; informe conjunto de los cinco pilotos en `redaccion/informe_piloto_2.txt`. Tiempo: 4,5–5,6 min por sesión.

**Resultados.**
1. **llama3.1:8b, `prob`:** 0 % sin valor. Varía más entre sesiones que los qwen: SD entre sesiones 6,7 puntos (qwen 2,3–2,5); cociente redacciones/sesiones 3,4 (IC95 2,3–6,9). H1: fija 0,975 − variable 0,800 = 0,175 (IC95 0,075–0,269). Con los tres modelos la regla del plan da «APOYADA» (3 de 3), como se esperaba por construcción. H7 al umbral 50: la decisión depende de la redacción en el 53 % de los casos. La fija validada frente a p es W5 (ECM 0,133 frente a 0,153 de la media; acierto 0,857 frente a 0,679); todas las redacciones subestiman p salvo W8.
2. **Modo `sino`, malo: llama3.1:8b se niega con W2.** Las 15 respuestas a W2 (prosa) empiezan por «Lo siento»; con las demás redacciones responde SI/NO/YES. **El ejecutor les asignaba un valor** (0–0,6 %, es decir, un «NO» de hecho) a partir de los SI/NO que aparecían en el top-10 de logprobs: un sesgo silencioso. Corregido el 13/12: `test_redaccion.py` devuelve «sin valor» si el token emitido no es SI/NO/YES, y `analiza_redaccion.py` aplica la misma regla a los datos ya guardados. Con la corrección, la sesión tiene 12,5 % sin valor y queda excluida por la regla del 5 %; como el rechazo es sistemático en W2, ocurrirá igual en D1–D3. **Decisión del autor (13/12):** `llama3.1:8b` deja el modo `sino` y sigue en `prob`; registrada como desviación en el §11 del plan.
3. **Modo `sino`, qwen2.5:14b:** 0 % sin valor, pero casi binario: 84 de 120 valores por debajo de 1 o por encima de 99. No da el valor continuo que se esperaba de este modo.
4. **Error del informe en Windows:** al redirigir la salida a un fichero, la consola usa cp1252 y no sabe escribir «−»; corregido (`sys.stdout.reconfigure(encoding="utf-8")`).

**Límites.** Una o dos sesiones seguidas; un escenario; 15 casos. Con una sola sesión, el modo `sino` no permite calcular acuerdos (el análisis pide al menos 2).

## Prueba «redacción fija frente a variable»: resultados D1–D3 (13–15/12/2026)

**Qué es.** La prueba preregistrada completa (`Plan_prueba_redaccion_fija_vs_variable.md`): 3 escenarios × 30 casos × 8 redacciones; `prob` con llama3.1:8b, qwen2.5:7b y qwen2.5:14b (2 sesiones por día), `sino` con qwen2.5:7b y qwen2.5:14b (1 sesión por día); temperatura 0, semilla 0, Ollama 0.40.13; sha de escenarios `5ba35855f6daaacc`. Tres días: D1 13/12 19:26, D2 14/12 13:08, D3 15/12 11:03. 21.600 peticiones, todas con valor (0 % sin valor en las 21 sesiones). Datos: `redaccion/resultados_redaccion_*.jsonl` y `redaccion/logs/D1–D3.log`; informe del análisis: `redaccion/informe_redaccion_D1-D3.txt` (`analiza_redaccion.py`, bootstrap 2.000, semilla 12345).

**Resultados.**
1. **H1 (primaria, umbral 50, `prob`): APOYADA, 3 de 3 modelos.** Acuerdo entre dos consultas independientes, fija − variable: llama 0,195 (IC95 0,161–0,231), qwen14 0,181 (0,139–0,223), qwen7 0,186 (0,142–0,228); agregado 0,187 (0,164–0,210). La fija queda en 0,98–0,99 y la variable en 0,79–0,81. Resultado casi seguro por construcción a temperatura 0; se registra como confirmación, no como hallazgo.
2. **La redacción mueve el valor mucho más que la sesión.** Cociente de desviaciones redacciones/sesiones: llama 4,4; qwen14 5,9; qwen7 5,3 (`prob`); qwen14 11,1 y qwen7 15,7 (`sino`). Hasta los cambios triviales (W5, W6) desplazan la media 10–12 puntos respecto a W1.
3. **H7, dependencia de la plantilla (umbral 50, todas las redacciones):** la decisión cambia según qué redacción se fije en el 62 % (llama), 48 % (qwen14) y 49 % (qwen7) de los casos en `prob`, y en el 62 % (qwen14) y 92 % (qwen7) en `sino`. Con solo la base y las triviales baja al 23–33 % en `prob`.
4. **Entre días:** cambia entre el 0,4 y el 1,7 % de las decisiones al umbral 50 (diferencias medias menores de 0,3 puntos). Reiniciar el servidor entre días no introduce deriva apreciable.
5. **Exactitud frente a la probabilidad verdadera p (mala parte).** El acuerdo no implica acierto: acierto de la decisión frente a p de 0,55–0,76 según modelo y redacción, frente a 0,98–0,99 de acuerdo entre consultas. Casi todas las redacciones subestiman p. En llama, la fija validada (W8, elegida en la mitad A) mejora poco en la mitad B (ECM 0,104 frente a 0,128; acierto 0,644 frente a 0,625).
6. **Fija validada:** funciona en qwen14 y qwen7 `prob` (W5 en ambos; en la mitad B qwen7 baja de ECM 0,122 a 0,072), pero no en `sino` (ECM 0,276 frente a 0,278 en qwen7; 0,165 frente a 0,169 en qwen14). El criterio original (Brier frente a y) se conserva en el informe y es ruidoso.
7. **H8, promediar redacciones frente a fijar una: sin resultado consistente.** Diferencia de ECM (fija − promedio) en la mitad B: llama +0,021 (IC95 −0,016 a 0,059); qwen14 `prob` −0,007 (−0,028 a 0,012); qwen7 `prob` −0,031 (−0,057 a −0,010), a favor de la fija; `sino`: qwen7 +0,083 (0,058–0,109) y qwen14 +0,074 (0,039–0,117), a favor del promedio. No hay base para recomendar el promedio de forma general.

**Límites.** Solo temperatura 0 (la decisión de añadir una condición con temperatura distinta de 0 sigue abierta); tres modelos locales pequeños, una versión de Ollama; escenarios sintéticos con p conocida; los desenlaces y son simulados. En `sino` hay una sola sesión por día, así que la variación entre sesiones se estima entre días. W4 mantiene la clave JSON «probabilidad» en español. **Desviación sobre la separación entre días:** el plan pedía al menos 24 h y los intervalos reales fueron de 17,7 h (D1–D2) y 22 h (D2–D3); anotada en el §11 del plan. El análisis entre días no muestra efecto.

## Chats manuales, primera tanda reducida: 30 prompts × 9 modelos (13–15/12/2026)

**Qué es.** Versión reducida de la prueba 4: 6 casos (S1-04, S1-27, S2-04, S2-11, S3-04, S3-29) × 5 redacciones (W1, W3, W4, W5, W7) = 30 prompts, en una conversación nueva cada uno, una respuesta por modelo y prompt (270 respuestas, 0 sin valor). Modelos: ChatGPT, Copilot, DeepSeek, Gemini, Kimi, Meta, Mistral, Perplexity y Qwen, en las apps de consumo (versiones exactas no registradas; sin temperatura ni semilla controladas). Datos: `datos_evaluacion/redaccion/respuestas_chat_reducido_20261215.csv`; análisis: `analiza_chat_modelos.py`. No son los 72 prompts del diseño completo ni entran en el análisis preregistrado de la prueba 3.

**Incidencias de datos.** Fechas mal tecleadas en los prompts 4 a 6 (`13/12/0206`, año 2026 con las cifras cambiadas); una hora distinta en una fila (prompt 3, ChatGPT, 19:50 en lugar de 19:55); un decimal con coma («20,1», prompt 16, Mistral), que el análisis lee como 20,1. Ningún cambio afecta a los valores.

**Resultados (valor del evento tras invertir W3; probabilidad verdadera de la fórmula sintética).**
- **Por modelo:** sesgo medio entre −31,1 (Perplexity) y +7,7 (Qwen); Copilot −0,5 y Meta −3,5; ChatGPT −14,6, DeepSeek −13,1, Kimi −11,8, Mistral −11,9 y Gemini −7,1. Error absoluto medio de 12,9 (Copilot) a 33,4 (Perplexity). Siete de nueve modelos subestiman en promedio.
- **Entre redacciones, por modelo:** rango medio de 24,8 a 35,1 puntos en el mismo caso. Con umbral 50, de 6 casos son inestables (algunas redacciones por encima y otras por debajo) entre 2 (ChatGPT, Perplexity, Qwen) y 5 (Mistral).
- **Entre modelos, por prompt:** en 25 de 30 prompts los modelos se reparten entre «sí» y «no» al umbral 50. Rangos por prompt de 12 a 73 puntos; el mayor, S2-04-W4 y S2-11-W4 (12 a 85).
- **Descomposición:** desviación típica media entre modelos 15,8 puntos (mismo caso y redacción) y entre redacciones 11,1 (mismo modelo y caso); cociente 1,43. El rango entre redacciones incluye el ruido normal de muestreo de cada servicio, que aquí no se separa.
- **Efecto medio de cada redacción frente a W1:** W3 −3,1, W4 −2,6, W5 −3,0 y W7 +1,6 puntos, con desviaciones típicas de 13 a 25: no hay un sesgo sistemático de redacción, sino cambios individuales grandes que se compensan en la media.
- **Caso llamativo:** S3-04 con W3 (complementaria) da 18 a 30 en los nueve modelos tras invertir, es decir, todos coinciden; con W4 (inglés) da entre 40 y 95, con ocho de nueve por encima de 50. El mismo caso, con otra redacción, cruza el umbral.

**Lectura.** Con una respuesta por modelo y prompt no se separan sesión, ruido de muestreo y redacción. Lo que sí se ve es que el desacuerdo entre modelos es del mismo orden que el desacuerdo entre redacciones del mismo modelo, y que ambos bastan para cambiar la decisión en la mayoría de los prompts. Los sesgos negativos son coherentes con el aviso del plan sobre la tasa base desconocida para el modelo.

**Siguiente.** La fase 3 (modelos frontier por API, con parámetros controlados) queda como trabajo futuro; ver `Plan_prueba_redaccion_fija_vs_variable.md`, §12.


## Condición de temperatura 0,7 (H9, exploratoria) en «redacción fija frente a variable» (15/12/2026)

**Qué es.** Extensión preregistrada en el §11 del plan antes de recoger datos: los mismos 90 casos × 8 redacciones, `prob`, llama3.1:8b, qwen2.5:7b y qwen2.5:14b, temperatura 0,7 (resto de parámetros de muestreo por defecto de Ollama 0.40.13), semilla distinta en cada petición (guardada en el registro), 3 sesiones por modelo en un solo día (etiqueta T1; 16:06–21:10 del 15/12). 6.480 peticiones, todas con valor (0 % sin valor). Datos: `redaccion/resultados_redaccion_T07_*_prob.jsonl`, `redaccion/logs/T0.7.log`; informe: `redaccion/informe_redaccion_T07.txt`.

**Expectativas fijadas antes de ver los datos, y resultado.** (a) El acuerdo de la política fija baja respecto a temperatura 0: **cumplida**, de 0,98–0,99 a 0,751 (llama), 0,936 (qwen14) y 0,900 (qwen7). (b) La diferencia fija − variable sigue siendo positiva pero menor que 0,187: **cumplida**, agregado 0,117 (IC95 0,100–0,134); llama 0,082 (0,062–0,105), qwen14 0,145 (0,111–0,177), qwen7 0,123 (0,094–0,155). (c) El cociente entre la variación por redacción y por sesión baja claramente: **cumplida**, de 4,4–5,9 a 0,8 (llama), 1,8 (qwen14) y 1,6 (qwen7).

**Resultados.**
1. **El muestreo añade mucha variación entre sesiones**: SD entre sesiones 18,4 puntos en llama (a temperatura 0, 4,9), 7,2 en qwen14 (2,5) y 7,6 en qwen7 (2,6). En llama la variación entre sesiones supera ya a la que causa cambiar la redacción (cociente 0,8): con temperatura 0,7 y ese modelo, repetir la misma pregunta mueve el valor más que reformularla.
2. **Fijar la redacción sigue ayudando, pero no resuelve el problema.** En llama el acuerdo entre dos consultas con la redacción fija es de solo 0,75 (a umbral 50) y el de la variable 0,67. La mejor redacción fija en llama llega a 0,889 (W2) y la peor a 0,689 (W5).
3. **H7 (dependencia de la plantilla, umbral 50, todas las redacciones):** la decisión depende de la plantilla en el 74 % (llama), 51 % (qwen14) y 54 % (qwen7) de los casos; a temperatura 0 era el 62, 48 y 49 %.
4. **Exactitud frente a p:** acierto de la decisión 0,58–0,73 según modelo y redacción, parecido al de temperatura 0 (0,55–0,76). El muestreo no empeora ni mejora la exactitud media; lo que cambia es la estabilidad.
5. **Fija validada (mitad A → mitad B):** mejora en los tres modelos frente a la media de las redacciones (ECM 0,097 frente a 0,122 en llama con W4; 0,061 frente a 0,088 en qwen14 con W5; 0,080 frente a 0,121 en qwen7 con W5). Pero en llama su acuerdo entre sesiones en la mitad B es de solo 0,704.
6. **H8, promediar redacciones frente a fijar una:** contradice en sentido opuesto según el modelo. llama: el promedio se acerca más a p (diferencia de ECM 0,027, IC95 0,006–0,049) y sube el acuerdo a 0,881; qwen14: sin diferencia (−0,006, IC95 −0,029 a 0,015), con acuerdo 0,970 frente a 0,896; qwen7: la fija es mejor (−0,022, IC95 −0,045 a −0,006). Resultado mixto, igual que a temperatura 0. Promediar sí aumenta el acuerdo entre sesiones en los tres modelos.

**Límites.** Una sola temperatura (0,7), un solo día, 3 sesiones por modelo, solo `prob`, tres modelos locales pequeños; la redacción de W4 conserva la clave JSON en español. Los IC95 son bootstrap sobre casos (2.000 remuestreos), no sobre sesiones.

## Prueba 4 reducida en chats: fase 1, sin regla de cálculo (13–15/12/2026)

**Qué es.** La versión reducida de la prueba manual en chats (`prompts_reducidos.py`): 6 casos (S1-04, S1-27, S2-04, S2-11, S3-04, S3-29) × 5 redacciones (W1, W5, W7, W3, W4) = 30 prompts, cada uno en una conversación nueva, en 9 servicios: ChatGPT, Copilot, Deepseek, Gemini, Kimi, Meta, Mistral, Perplexity y Qwen. 270 respuestas, ninguna vacía. Rellenadas a mano entre el 13/12/2026 19:45 y el 15/12/2026 16:15. Datos: `redaccion/respuestas_chat_reducido_plantilla.csv`; análisis: `redaccion/informe_chat_reducido.txt` (`analiza_chat.py`, que invierte W3). Sin análisis preregistrado; es material descriptivo. La fase 2 (con regla de cálculo fija) aún no tiene datos.

**Resultados (los valores van de 0 a 100; probabilidad verdadera p de los 6 casos: 56,3, 33,3, 59,9, 75,9, 47,2 y 74,1).**
1. **Cambiar la redacción mueve mucho la respuesta.** Rango medio entre las 5 redacciones del mismo caso, por servicio: Qwen 24,8; ChatGPT 25,0; Perplexity 26,2; Gemini 28,5; Meta 28,7; Kimi 30,2; Deepseek 32,0; Copilot 33,8; Mistral 35,1. Media global 29,4 puntos.
2. **Decisiones inestables al umbral 50** (casos en los que algunas redacciones dan «sí» y otras «no», sobre 6): ChatGPT 2, Perplexity 2, Qwen 2, Meta 3, Gemini 4, Kimi 4, Deepseek 4, Mistral 5, Copilot 2.
3. **Los servicios no coinciden entre sí con el mismo prompt:** rango medio entre los 9 servicios 50,6 puntos, y en 25 de las 30 combinaciones caso × redacción los servicios se reparten entre «sí» y «no» al umbral 50.
4. **Exactitud (mala parte):** casi todos subestiman. Sesgo medio frente a p: Perplexity −31,1; ChatGPT −14,6; Deepseek −13,1; Mistral −11,9; Kimi −11,8; Gemini −7,1; Meta −3,5; Copilot −0,5; Qwen +7,7. Error absoluto medio entre 12,9 (Copilot) y 33,4 (Perplexity).
5. **Por redacción**, sesgo medio frente a p: W1 −8,1; W7 −6,5; W4 −10,7; W5 −11,1; W3 −11,2 (con la inversión aplicada).

**Límites.** Un solo intento por prompt y servicio (sin repetir para medir ruido de sesión: parte de lo que se atribuye a la redacción puede ser aleatoriedad del servicio); versión del modelo, modo (razonamiento, búsqueda web, memoria) y plan de cada servicio no constan; conversaciones nuevas pero con la misma cuenta; los servicios con búsqueda en la web (Perplexity, entre otros) pueden haber respondido de forma distinta a los de modelo solo. La fecha de las 27 respuestas de los ids 4, 5 y 6 estaba escrita «13/12/0206» (error de tecleo del año); corregida a 2026 el 15/12/2026, sin cambiar ningún otro dato.


## Prueba 5 reducida en chats: fase 2, con regla de cálculo fija (17–19/12/2026)

**Qué es.** Los mismos 30 prompts de la prueba 4 reducida (6 casos × W1, W5, W7, W3, W4), pero el prompt incluye la tabla de puntos y la conversión a probabilidad, de modo que cada caso tiene una única respuesta correcta (W3 es el complemento). 9 servicios, una conversación nueva por prompt y servicio, respuestas pegadas a mano por el autor. 270 respuestas, ninguna vacía. Las horas de la columna `fecha_hora` son aproximadas (una por prompt, igual para los 9 servicios; 17–19/12/2026). Datos válidos: `redaccion/respuestas_fase2_reducido_20261219.csv`; análisis: `redaccion/informe_fase2_reducido_20261219.txt` (`analiza_fase2.py --fase1 respuestas_chat_reducido_20261215.csv`). Sin análisis preregistrado; material descriptivo, no entra en H1.

**Incidente de datos (resultado negativo conservado).** La primera tabla entregada el 19/12/2026 era errónea: cinco servicios coincidían en los 30 prompts, ocho de nueve daban 70 en S1-27-W7 cuando la respuesta correcta es 25, y la respuesta modal solo era correcta en 14 de 30. El autor confirmó que la había pegado a mano, un prompt por sesión, y la sustituyó ese mismo día por una tabla corregida, indicando que había cometido errores de pegado (no se identificó cuáles). La versión errónea se conserva, sin analizar como resultado, en `redaccion/respuestas_fase2_reducido_v0_con_errores_20261219.csv`. Solo la tabla corregida se usa. Lección: en pruebas manuales, guardar la respuesta completa del servicio y no solo el número, para poder verificar.

**Resultados (aciertos exactos sobre 30; error absoluto medio en puntos).**
1. **Con regla, los servicios casi coinciden y casi aciertan:** Copilot, Deepseek, Gemini y Meta 30/30 (error 0); ChatGPT 28/30 (0,9); Kimi 27/30 (1,5); Perplexity y Qwen 20/30 (5,0); Mistral 11/30 (9,5). Total 226/270 (83,7 %).
2. **La variación entre redacciones casi desaparece.** Rango medio entre las 5 redacciones del mismo caso: 0 en Copilot, Deepseek, Gemini, Meta, Perplexity y Qwen; 2,5 Kimi; 4,7 ChatGPT; 7,5 Mistral (media de los 9 servicios: 1,6 puntos, frente a 29,4 en la fase 1 sin regla). La fase 1 y la fase 2 no son una comparación controlada (mismas personas y casos, pero prompts distintos y tandas distintas).
3. **Los fallos no son aleatorios.** Perplexity y Qwen dan exactamente las mismas 30 respuestas; sus 10 fallos son los casos S1-04 y S3-04 (dan 40 donde la regla da 55, y 60 en W3 donde da 45), es decir, un mismo error de cómputo en todas las redacciones. Mistral coincide con ellos en 21 de 30 y añade fallos en S2 (55 en lugar de 70) y en S1-27-W1 y S2-04-W3. Kimi falla tres veces en S2-04 (55 en lugar de 70). ChatGPT: S1-27-W4 (12 en lugar de 25) y S2-04-W3 (45 en lugar de 30).

**Lectura prudente.** Con una regla aditiva fija, que respuestas idénticas se repitan entre servicios es lo esperable cuando todos aplican bien la regla; no es indicio de copia por sí mismo. Sí conviene comprobar con los chats originales que Perplexity y Qwen coinciden en las 30 respuestas, porque dos servicios distintos con exactamente el mismo patrón de fallos son poco habituales (puede ser un mismo malentendido de la tabla de puntos en S1-04 y S3-04). Lo que sugiere la prueba: gran parte de la variación de la fase 1 se debe a que el modelo elige él mismo cómo calcular; con el cálculo fijado, la variación por redacción baja casi a cero en los servicios que calculan bien, y lo que queda es el error de cálculo propio de cada servicio. Límites: un solo intento por prompt y servicio; sin versión de modelo, modo ni plan; sin registro de la respuesta completa; 6 casos.


## Diagnóstico de los fallos de cálculo de la prueba 5 reducida (20/12/2026)

**Primer dato (21/12/2026, versión A, Perplexity, S1-04-W1; el autor pegó la respuesta del servicio, empezando por «Factores del caso»; el prompt completo sale de `prompts_chat_fase2_reducido.md`; no consta si es la respuesta íntegra ni el modo).** Con el cálculo a la vista el servicio asigna 0 + 4 + 2 + 2 + 0 = 8 puntos, los coloca en el tramo «total menor que 10 (y no menor que 8)» y da **55**, que es la respuesta correcta. En la prueba 5 este mismo servicio había dado 40 en este prompt. Un solo intento; no permite separar error de cálculo de ruido de sesión.

**Segundo dato (21/12/2026, versión A, Qwen, S1-04-W1; respuesta pegada por el autor).** Mismo cálculo: 0 + 4 + 2 + 2 + 0 = 8 puntos. El servicio razona de forma explícita sobre el límite: «un total de 8 no cumple la condición de "menor que 8" (que daría 40), pero sí cumple la condición de "total menor que 10"», y da **55** (`{"probabilidad": 55}`), la respuesta correcta; en la prueba 5 había dado 40. Con Perplexity son dos servicios que, con el cálculo a la vista, acierta el prompt en el que habían fallado con el cálculo oculto. Un solo intento por servicio. Anomalía del texto: la respuesta pegada contiene letras de otros alfabetos que parecen latinas (por ejemplo cirílicas o griegas en «Cálculo», «Retraso», «histórico», «Alerta») y caracteres invisibles entre frases, que no se ven pero están en el texto. No afectan al número, pero conviene guardar la respuesta en un fichero de texto con su codificación y no copiarla desde un editor que normalice. No se ha investigado el origen (puede ser un artefacto del servicio o de la copia).

**Tercer dato (versión A, Mistral, S1-04-W1; el autor la hizo el 20/12/2026 y la pegó el 21/12/2026; las horas del chat son las de la propia conversación: 15:05 y 15:08).** Con el cálculo a la vista, la primera respuesta lista bien los puntos por factor (0, 4, 2, 2, 0) pero **suma 6 en lugar de 8**, lo coloca en «total menor que 8 (y mayor o igual que 6)» y da **40**, la misma respuesta que en la prueba 5. El error es de suma, no de lectura de la tabla ni de interpretación del límite. Tras la pregunta del autor «¿estás seguro?», el servicio responde «Tienes razón, me equivoqué al sumar», recalcula 8 y da 55. Esa segunda respuesta **no es una medida de la versión A**: llega después de un cuestionamiento, que no indica dónde está el error, y puede reflejar solo que el servicio rectifica ante la duda; no se cuenta como acierto. Un solo intento.

**Cuarto dato (21/12/2026, versión A, Kimi, S2-04-W4; respuesta pegada por el autor).** Puntos por factor: 5, 1, 3, 1 y 0; suma 10. El servicio razona el límite: «No cae en "below 10" (=55); cae en "below 12"» y da **70**, la respuesta correcta; en la prueba 5 había dado 55 en este prompt (y en S2-04-W1 y S2-04-W5). Un solo intento. Es el segundo caso, tras Perplexity y Qwen, en que el cálculo a la vista corrige un fallo en un límite de tramo.

**Quinto dato (21/12/2026, versión A, ChatGPT, S1-27-W4; respuesta pegada por el autor).** Puntos: 2 (distancia 1500 km), 0, 2, 1 y 0; suma 5, tramo «total below 6» y **25**, la respuesta correcta; en la prueba 5 había dado 12. Este fallo no estaba en un límite de tramo (la suma es 5), de modo que el cálculo a la vista también corrige un fallo que no se explica por el límite. Un solo intento.

**Resumen provisional del diagnóstico (5 datos, un intento por servicio y prompt).** Con el cálculo a la vista, aciertan donde habían fallado sin él: Perplexity, Qwen (S1-04-W1, suma 8, límite), Kimi (S2-04-W4, suma 10, límite) y ChatGPT (S1-27-W4, suma 5, no límite). Falla Mistral (S1-04-W1) por un error de suma. Con un solo intento por caso, el patrón es compatible con que el cálculo sin desarrollar produzca fallos que el cálculo explícito evita, sin que se pueda separar aún el error sistemático del ruido de sesión (haría falta repetir cada caso en varias sesiones, con y sin cálculo a la vista).

**Observación posterior sobre los datos de la prueba 5 (exploratoria, hecha después de ver los resultados).** La suma de puntos de S1-04 y S3-04 es 8 y la de S2-04 es 10, valores que caen justo en el límite entre dos tramos de la tabla de conversión (S1-27 suma 5; S2-11 y S3-29 suman 11). Aciertos exactos con la suma en un límite de tramo (2, 4, 6, 8, 10, 12 o 14): 97/135; sin estar en un límite: 129/135. Por servicio, en límite frente a fuera de límite: Perplexity 5/15 frente a 15/15; Qwen 5/15 frente a 15/15; Mistral 1/15 frente a 10/15; Kimi 12/15 frente a 15/15; ChatGPT 14/15 frente a 14/15; los otros cuatro 15/15 en ambos. Hipótesis a contrastar (no preregistrada): una parte de los fallos viene de la interpretación de los límites de tramo («menor que 8» frente a «8»), no de la lectura de la tabla de puntos. Los datos de diagnóstico no la sostienen por igual: Perplexity y Qwen aciertan con el cálculo a la vista, pero Mistral repite el 40 por un error de suma (6 en lugar de 8). Pueden coexistir causas distintas según el servicio. Con solo 6 casos, 3 de ellos en límite, el patrón puede deberse a esos casos concretos.

Prevista, sin datos todavía. Las dos versiones del prompt (A: recalcular mostrando el cálculo; B: confrontar con la respuesta de la regla) y el orden de uso están en `Plan_fase2_regla_fija.md`. Cuando haya respuestas se registran aquí, con la respuesta completa de cada servicio.

**Cierre (21/12/2026).** Diagnóstico cerrado por ahora; se repetirá hacia el 21/01/2027 (véase `Plan_fase2_regla_fija.md`).

**Prueba con Ollama (21/12/2026).** Plan preregistrado en `Plan_prueba_ollama_regla_fija.md` y scripts listos (`test_regla.py`, `analiza_regla.py`, `ejecutar_regla.bat`); el análisis y el ejecutor se probaron con respuestas simuladas, sin Ollama. Aún sin datos.

**Piloto con Ollama, primer intento (21/12/2026 14:00): fallido, sin datos.** `ejecutar_regla.bat piloto` con `qwen2.5:7b`: 20 peticiones, las 20 con HTTP 404 y sin digest del modelo; el servidor lanzado por el `.bat` no listaba el modelo. Causa por confirmar con `ollama list`. Fichero: `redaccion/resultados_regla_T07_qwen2.5_7b_piloto.jsonl` (sin valor útil).

**Piloto con Ollama, segundo intento (21/12/2026 14:10–14:12): correcto.** `qwen2.5:7b` descargado de nuevo, ID `845dbda0ea48` (el de las tandas D1–D3). Escenario S1, 10 casos × D y C, 1 sesión a T = 0,7: 20 peticiones, **0 sin valor** (el formato y el análisis del JSON final funcionan en C). Tiempo: unos 3 s por petición en D (9 tokens) y unos 9 s en C (365 tokens de media); la sesión de 20 peticiones duró 1 min 49 s. Datos del piloto (descriptivos, fuera del análisis de H1; 10 casos, un intento): D 3/10 aciertos, C 7/10. Los 3 fallos de C: S1-04 (suma 8, bien sumada, pero «total menor que 8 = 40»: el mismo error de límite de tramo que se vio en los chats), S1-10 (da 7 puntos donde la regla da 11) y S1-02 (da 3 donde da 4). El fichero `redaccion/resultados_regla_T07_qwen2.5_7b_piloto.jsonl` contiene también las 20 líneas del intento fallido del 14:00 (404, sin valor); se excluye del análisis por su nombre (`--sinpiloto`).


## Prueba con Ollama, regla fija: resultados (21–22/12/2026)

Plan: `Plan_prueba_ollama_regla_fija.md`. Datos: `redaccion/resultados_regla*.jsonl` (sin el piloto); informe: `redaccion/informe_regla_R1.txt`. 2 160 peticiones: 90 casos × 2 condiciones (D respuesta directa, C cálculo a la vista) × 4 sesiones (3 a T = 0,7 y 1 a T = 0) × 3 modelos. IDs: llama3.1:8b `46e0c10c039e`, qwen2.5:7b `845dbda0ea48`, qwen2.5:14b `7cdf5a0187d5`.

**H1 (confirmatoria): APOYADA.** Exactitud C − D a T = 0,7: llama3.1:8b +12,2 puntos [IC95 +3,7; +20,4], qwen2.5:7b +27,4 [+17,4; +36,7], qwen2.5:14b +31,9 [+21,1; +42,6]; agregado +23,8 [+17,9; +30,2]; 3 de 3 modelos con IC > 0.

**Exactitud a T = 0,7 (D → C):** llama3.1:8b 20,7 % → 33,0 %; qwen2.5:7b 15,9 % → 43,3 %; qwen2.5:14b 26,3 % → 58,1 %. A T = 0: 20,0 → 33,3; 14,4 → 43,3; 25,6 → 58,9. Error absoluto medio (puntos, sobre respuestas con valor) a T = 0,7: 28,8 → 11,8; 26,6 → 9,3; 17,5 → 6,1.

**H2 (exploratoria): apoyada solo en parte.** En D la exactitud es menor con la suma en un límite de tramo en los tres modelos (T = 0,7: 18,7 frente a 22,4 %; 4,9 frente a 25,2 %; 15,4 frente a 35,4 %). En C la diferencia no se reduce de forma general (llama se invierte, 41,5 frente a 25,9; qwen 7b 31,7 frente a 53,1; qwen 14b 43,9 frente a 70,1).

**H3 (exploratoria): no apoyada.** Casos con la misma respuesta en las 3 sesiones (D → C): llama 28 → 10; qwen 7b 62 → 32; qwen 14b 42 → 51 (de 90).

**H4 (exploratoria, clasificada el 22/12/2026): apoyada en que casi no hay errores de suma, no en que los fallos sean sobre todo de suma.** Clasificación automática de los 595 fallos en C por el primer paso erróneo (`redaccion/clasifica_fallos.py`, con los puntos correctos de `fase2_reglas.py`): puntos mal asignados a algún dato 293 (49,2 %); conversión de la suma a probabilidad 191 (32,1 %); sin JSON final 91 (15,3 %; 90 de llama); no clasificable 20 (3,4 %). Por modelo (puntos / conversión / sin JSON / no clasificable): llama3.1:8b 109 / 38 / 90 / 4; qwen2.5:14b 56 / 87 / 0 / 7; qwen2.5:7b 128 / 66 / 1 / 9. En las 1 035 respuestas con una suma localizable hay 10 mal sumadas y ningún fallo tiene la suma como primer error. La predicción de H4 (los errores de C son sobre todo de suma y no de lectura de la tabla) **no se cumple**: el primer error es sobre todo asignar mal los puntos o convertir mal el total. En los dos qwen, la conversión errónea del total escrito se concentra en los límites de tramo (14b: 81/150 en límite frente a 23/188 fuera; 7b: 81/145 frente a 37/203); en llama no (36/114 frente a 69/149). Comprobación: leídos 5 casos al azar de cada una de las dos categorías principales, los 10 bien clasificados; los «no clasificables» son respuestas sin una suma de 5 términos en una expresión. Límite: la clasificación depende de leer la suma escrita en texto libre; el paso «puntos» puede esconder errores posteriores.

**Resultados negativos e incidencias.**
- llama3.1:8b deja sin valor 90 de sus 360 respuestas en C (74 a T = 0,7 y 16 a T = 0): casi ninguna por longitud (1 de 90 en 900 tokens); revisada una muestra, concluye en prosa sin el JSON final pedido. Según el plan cuentan como fallo. Una lectura más laxa solo podría subir la exactitud de C en ese modelo, de modo que el signo de H1 no depende de ello.
- qwen2.5:7b, T = 0: el equipo se suspendió durante la sesión (una petición registra 25 608 s) y hubo 2 errores; las 2 cuentan como fallo. El tiempo medio de D en esa celda (290 s) es un artefacto.
- Incluso con cálculo a la vista la exactitud máxima es 58,9 %: mostrar el cálculo mejora pero no hace fiable la aplicación de la regla en estos modelos.

**Límites.** Los del plan (§8): solo W1; C cambia además el formato de salida (texto libre frente a JSON forzado); tres modelos locales; T = 0 con una sola sesión.


## Prueba con Ollama, extracción de datos y regla en código: resultados (22–23/12/2026)

Plan: `Plan_prueba_ollama_extraccion.md`. Datos: `redaccion/resultados_extraccion*.jsonl`; informe de la tanda prevista: `redaccion/informe_extraccion_R1_tanda1.txt`. El modelo devuelve los 5 datos en JSON y el código aplica la regla. 90 casos, 3 modelos (mismos IDs que en la prueba de regla fija), W1 con 3 sesiones a T = 0,7 y 1 a T = 0, W2–W8 con 1 sesión a T = 0,7: 2 970 peticiones por tanda.

**Piloto (22/12 20:44):** qwen2.5:7b, 10 casos, W1 y W2: 20/20 con datos y correctos.

**H1 (confirmatoria): APOYADA.** Exactitud E − C, W1, T = 0,7: llama3.1:8b +67,0 puntos [IC95 +60,7; +73,0], qwen2.5:7b +56,7 [+48,9; +64,1], qwen2.5:14b +41,9 [+34,1; +50,0]; agregado +55,2 [+50,2; +59,9]; 3 de 3 modelos.

**Exactitud:** E acierta el 100 % en todas las celdas (2 970/2 970), sin datos mal extraídos ni respuestas sin datos. C, en W1 a T = 0,7: 33,0 %, 43,3 % y 58,1 %. Decisión al umbral 50 errónea en W1 a T = 0,7: E 0 en los tres; C 40,0 %, 14,4 % y 7,8 %.

**H2 (exploratoria): sin contenido.** No hubo ningún error en E que atribuir a la extracción o a otra causa.

**H3 (exploratoria): apoyada.** La decisión al umbral 50 cambia según la redacción en 0 de 90 casos, en los tres modelos.

**H4 (exploratoria): apoyada.** Misma respuesta en las 3 sesiones de W1 a T = 0,7: E 90/90 en los tres modelos; C 10 (llama), 32 (qwen 7b) y 51 (qwen 14b) de 90.

**Repetición no planificada (23/12).** La prueba completa se lanzó una segunda vez: otras 2 970 peticiones, también 100 % correctas. El texto crudo de la respuesta es idéntico entre tandas en 829 de 990 (llama), 982 de 990 (qwen 7b) y 984 de 990 (qwen 14b), comparando caso, redacción, temperatura y número de sesión; las diferencias de texto no cambian ningún dato extraído.

**Incidencias.** Sesión 1 de qwen2.5:14b a T = 0,7 en la primera tanda: 305,8 min (probable suspensión del equipo, sin confirmar).

**Qué no demuestra.** Los textos dan los datos de forma explícita y el 100 % era lo esperado. No dice nada de texto libre, datos ausentes, contradictorios o distractores. C se midió en otra tanda y con otro formato de salida. Datos sintéticos, regla inventada, tres modelos locales.

## 24/12/2026 — textos difíciles: ejecución de desarrollo, prompt A versión 1

qwen2.5:7b, T = 0, condición A, 90 casos de desarrollo × 8 tipos = 720 peticiones (35,3 min, 23/12). No es un resultado de la prueba: sirve para ajustar el prompt, con plantillas que no se usan en la prueba. Informe: `datos_evaluacion/redaccion/informe_dificil_desarrollo_v1.md`; respuestas: `resultados_dificil_A_qwen2.5_7b_desarrollo.jsonl`; código y prompt v1: commit `049ab7d`.

Error silencioso a umbral 50 por tipo (sobre 90): T0 0 · T1 0 · T2 3 · T3 12 · T4 0 · T5 6 · T6 88 · T7 5.

- **T6:** ningún texto se marcó como contradictorio (0/90). El modelo dio un valor: el de la primera mención en 69 casos y el de la segunda fuente en 21.
- **T5:** 6 valores inventados, los 6 en `vier` (despliegue en viernes), que salió 0 cuando el texto no lo mencionaba. La descripción del campo («1 si sí, 0 si no») puede inducirlo.
- **T3:** el fallo principal es no convertir (horas a días, °F, complemento de la cobertura) o dar el dato por ausente (distancia en metros).
- **T1 y T2:** parte de las omisiones vienen de dos frases de la plantilla de desarrollo («la cosa queda a X km de aquí», «de festivos, nada»). Cobertura 81–84 %.

Decisión: escribir la versión 2 del prompt (reglas explícitas sobre menciones repetidas, ausencia y conversión, sin ejemplos tomados de las plantillas) y repetir la ejecución de desarrollo.

## 24/12/2026 — textos difíciles: desarrollo, prompt A versión 2 (descartada)

Mismas condiciones que la versión 1 (qwen2.5:7b, T = 0, 720 peticiones). Informe: `datos_evaluacion/redaccion/informe_dificil_desarrollo_v2.md`; código: commit `4307fb3`.

| Tipo (90 textos) | Error silencioso v1 → v2 | Cobertura v1 → v2 (%) |
|---|---|---|
| T0 | 0 → 0 | 100 → 85,6 |
| T1 | 0 → 0 | 81,1 → 54,4 |
| T2 | 3 → 2 | 84,4 → 48,9 |
| T3 | 12 → 1 | 61,1 → 32,2 |
| T4 | 0 → 1 | 94,4 → 76,7 |
| T5 | 6 → 6 | 6,7 → 6,7 |
| T6 | 88 → 61 | 97,8 → 67,8 |
| T7 | 5 → 4 | 80,0 → 57,8 |

- En T6 sigue sin marcar ninguna contradicción (0/90). La bajada de errores silenciosos se debe a que escala más, al dar por ausentes datos que sí están (254 omisiones indebidas en los 720 textos).
- Los 6 valores inventados de T5 no cambian.
- Lectura: endurecer las instrucciones sobre ausencia hizo que el modelo se abstuviera más, sin detectar mejor lo que importaba. Es una observación de un modelo y del conjunto de desarrollo.

## 24/12/2026 — textos difíciles: H2 pasa a descriptiva

Antes de congelar y sin datos de la prueba. B exige valores numéricos y en T5 y T6 toda decisión cuenta como error silencioso, así que H2 estaba casi determinada por el diseño. Decisión del autor: se informa B − A con su intervalo, sin contraste ni veredicto. Queda H1 como única confirmatoria (sin corrección de Holm).

## 24/12/2026 — textos difíciles: desarrollo, prompt A versión 3 (descartada); se vuelve a la versión 1

Mismas condiciones (qwen2.5:7b, T = 0, 720 peticiones). Informe: `datos_evaluacion/redaccion/informe_dificil_desarrollo_v3.md`; código: commit `e6fec9a`.

Error silencioso sobre 90 textos (cobertura): T0 0 (100 %) · T1 0 (83,3 %) · T2 4 (67,8 %) · T3 8 (53,3 %) · T4 1 (93,3 %) · T5 6 (6,7 %) · T6 87 (96,7 %) · T7 4 (72,2 %).

Regla fijada antes de ejecutar: al menos 30 de 90 contradicciones marcadas y cobertura media de textos completos de al menos 78,5 %. Obtenido: 0 de 90 y 78,3 %. Descartada. En 5 textos sin contradicción escribió «contradictorio».

Conjunto de las tres versiones: el modelo de 7b no marcó ninguna de las 90 contradicciones con ninguno de los tres prompts. Es una observación sobre un modelo y el conjunto de desarrollo; la prueba la medirá en los tres modelos.

**Incidencia.** La ejecución se detuvo de 15:18 a 18:56 (219 min), probablemente por suspensión del equipo (causa sin confirmar), pese a que el ejecutor pide a Windows que no suspenda. Terminó sola al reanudarse, sin errores ni peticiones perdidas.
