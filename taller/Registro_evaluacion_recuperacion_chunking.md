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

## Límites que se mantienen
- Corpus y preguntas son sintéticos: miden el comportamiento con este tipo de texto, no con documentos reales.
- Un solo generador por fuente; la comparación A/B sirve para ver si las conclusiones dependen de quién escribió los datos.
- Los controles de calidad automáticos (solape léxico) son heurísticos; no sustituyen la revisión humana de una muestra.
