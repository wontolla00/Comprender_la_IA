# Informe de revisión del Cap. 2 (09/12/2026) — propuestas para aprobar

Capítulo «De esquemas a espacios vectoriales», 11 fragmentos (0060–0070, ≈ 5.000 palabras, de ellas ≈ 3.200 en §2.5 y §2.5.5). Nada se ha tocado en el manual: todo lo de abajo son propuestas. Lectura completa; verificación contra fuentes primarias el 09/12/2026; el widget de §2.3 se recalculó con sus propios vectores.

## A. Errores y afirmaciones sin sostén (por orden de importancia)

**A1. El simulador de §2.3 muestra cifras que no coinciden con las que calcula, y no avisa de que son inventadas.**
Las tarjetas estáticas dicen: gato↔perro 0,85; gato↔avión 0,12; feliz↔triste 0,68; ganó/perdió 10M 0,91; funciona/no funciona 0,87; A implica B/B implica A 0,89. Con los vectores de 8 dimensiones del propio código (inventados a mano, «Simulated embeddings»), el coseno calculado es 1,00 en cinco de los seis pares y 0,47 en gato↔avión. Al pulsar una tarjeta el control cambia al valor calculado, que contradice la etiqueta. Además el texto de §2.3 dice «~0.85» para ganó/perdió y el widget «~0.91». Y los vectores son todos positivos: por construcción «gato» y «avión» no salen cercanos a 0,12. En la pantalla del widget no hay ninguna indicación de que los valores son ilustrativos (solo un comentario en el código). La tabla de 4 dimensiones de §2.2 sí se presenta como «simplificado», pero da gato↔avión = 0,37, no «lejos».
*Propuesta:* (a) rótulo visible en el widget: «Valores ilustrativos inventados, no medidos con un modelo real»; (b) que las etiquetas se calculen o se retiren (que el control muestre un único valor); (c) opcional: sustituir los vectores por similitudes reales de `test_similitudes_cap2.py` (ver B1).

**A2. La tabla de «similitud coseno típica» de §2.3 no tiene fuente, modelo ni fecha** (0,88–0,94; 0,85–0,92; 0,70–0,82; 0,20–0,40). Incumple la regla de no-sobreclaim. Las similitudes dependen del modelo: en tus pruebas del 08/12, la mejor coincidencia de una pregunta ajena al corpus puntuaba ≈ 0,47 en español con MiniLM y ≈ 0,15 en inglés, de modo que «no relacionados 0,20–0,40» no es universal. *Propuesta:* sustituir por tabla medida (B1) con modelo y fecha, o dejar rangos con la advertencia «valores ilustrativos; dependen del modelo; mídelos con el tuyo».

**A3. El objetivo «Transformar» promete algo que el capítulo no enseña.** «Transformarás un esquema relacional en una estrategia de chunking y embedding, justificando las decisiones de granularidad y solapamiento» — las palabras «chunking», «granularidad» y «solapamiento» aparecen solo en ese objetivo; el chunking se enseña en §1.4. *Propuesta:* reescribir el objetivo («Elegirás un modelo de embedding y comprobarás con tus datos que recupera lo que necesitas, incluido el idioma y los prefijos») y remitir a §1.4 para el chunking; o, si prefieres conservar el objetivo, añadir un ejercicio corto. Recomiendo lo primero.

**A4. «Si el recall@5 es inferior al 70 %, el modelo no es adecuado» (§2.6, test de 20 pares).** El 70 % es un umbral sin fuente, y con 20 preguntas el intervalo de confianza al 95 % es de unos ±20 puntos (14/20 = 70 % tiene IC 48–85 %): no se puede concluir «no adecuado» con esa muestra. Además la métrica depende del troceo (tus tests de chunking: entre 60 y 150 palabras el acierto cambió con el modelo y el banco). *Propuesta:* presentar el 70 % como valor de partida, pedir ≥ 50–100 preguntas, citar el intervalo, y remitir al aviso de §1.5.

**A5. «Un payload que multiplica por cinco el coste de inferencia» (§2.5.3)** es una cifra sin sostén. *Propuesta:* retirar «por cinco» o marcarlo como ejemplo ilustrativo («a veces varias veces»).

**A6. «Ocho sistemas y tres socios externos, veintiocho mapeos bilaterales» (§2.5.5.4):** 28 = C(8,2) corresponde a ocho sistemas; con tres socios más serían 11 sistemas y 55 pares. *Propuesta:* «con ocho sistemas, veintiocho mapeos bilaterales» (n(n−1)/2).

**A7. §2.5.5.4 «Caso con fecha» (nota 2026-11): la fila de Neo4j ya no es exacta.** El manual dice «Sin versiones publicadas, y la cardinalidad aún no se aplica en la base de datos». Hoy, la documentación de Neo4j (09/12/2026) lista las versiones 1.0.0, 1.1.0 y 1.2.0, con SDKs para JVM, JavaScript y Go, y el artículo de blog del 05/11/2026 cita 1.0.0 y 1.1.0. La frase sobre cardinalidad procede del README del repositorio (copia del 23/10); no he podido confirmarla hoy (el blog no dice si se aplica). *Propuesta:* «versionado semántico, con las versiones 1.0.0–1.2.0 publicadas según su documentación (09/12/2026); según el README, la cardinalidad (`min_count`, `max_count`) forma parte del modelo pero aún no se aplica en la base de datos (copia del 23/10/2026, sin reconfirmar)».

## B. Medición pendiente (necesita que ejecutes un script)

**B1.** `taller/datos_evaluacion/test_similitudes_cap2.py` calcula con tres modelos (all-MiniLM-L6-v2, paraphrase-multilingual-MiniLM-L12-v2, multilingual-e5-small) la similitud real de los pares de §2.3 y §2.6 (tabla de 4 pares, ganó/perdió, funciona/no funciona, A implica B/B implica A, versión inglesa, palabras sueltas, controles). Salida: `resultados_similitudes_cap2.txt`. Con eso se sustituyen A1 y A2 por datos. Lanzar: `python test_similitudes_cap2.py`.

## B1 — Resultado de `test_similitudes_cap2.py` (autor, 09/12/2026 ~18:38; salida íntegra en `datos_evaluacion/resultados_similitudes_cap2.txt`)

Similitud coseno medida (frases escritas por Claude, una ejecución, tres modelos; e5 con prefijo `query: ` en ambos textos):

| Par | MiniLM-L6 | paraphrase-multi-L12 | e5-small | Manual |
|---|---|---|---|---|
| «el sistema falla bajo carga» / «la plataforma cae con mucho tráfico» | 0,44 | 0,34 | 0,87 | 0,88–0,94 |
| «factura de proveedor» / «invoice from supplier» | 0,07 | 0,65 | 0,85 | 0,85–0,92 |
| «análisis de rentabilidad» / «margen de contribución» | 0,42 | 0,51 | 0,83 | 0,70–0,82 |
| «política de devoluciones» / «protocolo de seguridad» | 0,33 | 0,36 | 0,82 | 0,20–0,40 |
| «La empresa ganó 10 millones» / «…perdió…» | 0,85 | 0,69 | 0,95 | ~0,85 (texto), 0,91 (simulador) |
| «el sistema funciona» / «no funciona» | 0,94 | 0,60 | 0,94 | «más parecidos de lo que querrías» |
| «A implica B» / «B implica A» | 0,96 | 0,98 | 0,99 | «embeddings parecidos» |
| profit / loss de 10 millones (inglés) | 0,82 | 0,73 | 0,95 | — |
| gato / perro · gato / avión · feliz / triste | 0,23 · 0,31 · 0,31 | 0,36 · 0,14 · 0,58 | 0,87 · 0,85 · 0,88 | simulador: 0,85 · 0,12 · 0,68 |
| Controles: idénticos / política de devoluciones vs receta de paella | 1,00 / 0,34 | 1,00 / 0,09 | 1,00 / 0,82 | — |

**Lectura.**
1. **La tabla de §2.3 no se sostiene.** Con dos de los tres modelos, «mismo concepto, distinto vocabulario» puntúa 0,34–0,44 (no 0,88–0,94), y «mismo concepto, distinto idioma» puntúa 0,07 con MiniLM-L6 (0,65 con el multilingüe, 0,85 con e5). Solo «no relacionados 0,20–0,40» cae en el rango, y únicamente con los dos primeros modelos.
2. **La escala depende del modelo.** e5-small comprime todo en 0,82–1,00: dos textos sin relación («devoluciones» / «paella») dan 0,82. Con e5 solo vale el orden, no el valor absoluto. Esto afecta a cualquier umbral absoluto (p. ej. el 0,85 de §8.5 y §8.9; con e5 casi todo lo superaría).
3. **El fallo de negación e inversión sí se confirma, y con más fuerza de lo escrito:** los pares opuestos puntúan 0,85–0,95 en MiniLM-L6 y e5 (el multilingüe 0,60–0,73) y a la vez más que «mismo concepto, distinto vocabulario» en MiniLM-L6 (0,94 frente a 0,44). El «~0,85» del texto de §2.3 coincide con MiniLM-L6 solo.
4. **Palabras sueltas:** los valores del simulador (0,85 / 0,12 / 0,68) no corresponden a ningún modelo medido (gato/perro 0,23–0,87 según el modelo). Refuerza A1.

**Límites.** 13 pares escritos por Claude; una ejecución; tres modelos de los muchos posibles; un modelo grande (BGE-M3, text-embedding-3) podría dar otra escala; sin intervalos de confianza (un solo valor por par).

## C. Verificado contra fuente primaria (09/12/2026; fichas de modelo y páginas oficiales)

- **multilingual-e5-large:** prefijos `query: ` y `passage: ` obligatorios («otherwise you will see a performance degradation»); pooling de media (`average_pool`); dimensión 1024; máximo 512 tokens. ✓
- **nomic-embed-text-v1.5:** prefijos de tarea (`search_document`, `search_query`, `clustering`, `classification`); Matryoshka con 768/512/256/128/64; pooling de media. ✓ (el manual dice «nomic-embed-text»: nombre de la variante de Ollama; la ficha verificada es la v1.5.)
- **BGE-M3:** no requiere instrucción en las consultas (su FAQ); dimensión 1024. ✓ (la ficha no menciona prefijo para documentos.)
- **MRL:** arXiv:2205.13147, Kusupati et al. (primera versión 26/05/2022). La ficha de arXiv no indica la sede; NeurIPS 2022 lo doy por conocido, no reconfirmado en esta revisión.
- **OpenAI:** la guía de embeddings documenta el parámetro `dimensions` y enlaza a arXiv 2205.13147 desde la frase «trained with a technique…»; no escribe la palabra «Matryoshka» (la afirmación del manual, «documentado como aplicación de esta técnica», es correcta por el enlace). Dimensiones por defecto: 1.536 (small) y 3.072 (large).
- **Caso con fecha (§2.5.5.4):** Databricks Genie Ontology GA el 11/11/2026; Ontology Manager «próximamente en beta»; la cifra del 91 % procede de una prueba hecha por Databricks «con Turing» sobre un espacio de trabajo simulado de una compañía eléctrica ficticia (el manual dice «construida por el proveedor»: matiz menor). ✓ Microsoft Fabric IQ ontology: «preview»; importa/exporta RDF, Turtle y OWL (solo a una ontología vacía); agente que propone cambios para revisión (página actualizada el 16/10/2026). ✓ Palantir Foundry: no reverificado.
- **Web Semántica:** artículo de Berners-Lee, Hendler y Lassila, Scientific American, 2001 — conocimiento general, no reverificado en esta revisión.
- **Aritmética:** n² (mapeo punto a punto) frente a n (vocabulario común): C(8,2) = 28 ✓.

## D. Menores y no verificados

- **§2.2 experimento del Embedding Projector:** «king → queen, prince, emperor; Paris → London, Berlin, Rome» sin verificar (el proyector es interactivo; no se pudo comprobar aquí). *Propuesta:* «verás palabras del mismo campo (títulos, capitales…)» sin garantizar vecinos concretos.
- **§2.2 «768, 1024 o 1536 dimensiones»:** correcto pero incompleto (384 en MiniLM y e5-small; 3.072 en text-embedding-3-large). Menor.
- **§2.4c:** «La tabla anterior…» remite a la tabla de §2.4b, que vive en la página volátil «modelos»; en modo núcleo no se ve de seguida. Menor; comprobar el orden en el navegador.
- **§2.5 «Circula desde 2024 una narrativa…»:** descripción sin fuente de lo que «circula»; está marcada como lectura del autor en el párrafo previo, pero conviene una frase «según el autor».
- **§2.5 «schema.org se adoptó ampliamente cuando Google lo ligó a resultados enriquecidos»:** plausible y razonable, sin fuente.
- **§2.7:** «CodeBERT o los modelos de embedding de GitHub Copilot representan bien la semántica del código»: no verificado; CodeBERT no es un modelo de embeddings de recuperación listo para usar. *Propuesta:* citar un ejemplo actual verificado o suavizar a «existen modelos específicos de código».
- **Las secciones marcadas ★ Propuesta del autor** (§2.5.3, §2.5.5) se mantienen separadas de la documentación de terceros; el caso con fecha es la única parte con fuentes externas y ya declara su fecha y sus cautelas.

## E. Lo que está bien

El esqueleto del capítulo (esquema → vector → coseno → generación → límites) es coherente; el recuadro «un vector solo significa algo junto con quien lo produjo» (§2.4) resulta correcto en todos sus datos verificados; la sección de Matryoshka (§2.4c) es exacta y cita su fuente; la distinción lectura del autor / hecho en §2.5 está bien señalada; las referencias cruzadas pasan `test_remisiones`.

## F. Qué haría yo primero

1. Que ejecutes B1 (≈ 1 minuto con los modelos ya descargados).
2. Con eso, v202: A1 + A2 (datos reales), A3, A4, A5, A6, A7 y los menores de D que apruebes.

*No verificado en esta revisión:* el comportamiento del widget en el navegador más allá del cálculo de vectores; Palantir Foundry; el texto de §2.4b (página volátil, fuera de los fragmentos del capítulo); no se ha leído el HTML del simulador en pantalla.
