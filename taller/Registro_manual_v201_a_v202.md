# Registro v201 → v202 (09/12/2026)

**Qué se hizo.** Revisión del Cap. 2 aplicada en bloque, con la aprobación del autor («si», 09/12/2026) a todas las propuestas de `taller/Informe_revision_cap2.md`. v201 queda en `archivo/Comprender_la_IA_2026_v201.html`.

**Cambios y texto retirado (literal).**
- **§2.3, tabla (A2).** Retirada: columna «Similitud coseno típica» con `0.88 – 0.94`, `0.85 – 0.92`, `0.70 – 0.82`, `0.20 – 0.40` y la columna «Interpretación» (sin fuente). Nueva: tabla medida con all-MiniLM-L6-v2, paraphrase-multilingual-MiniLM-L12-v2 y multilingual-e5-small (datos en `taller/datos_evaluacion/resultados_similitudes_cap2.txt`) y nota de método y tres lecciones (escala dependiente del modelo, e5 comprime en 0.82–1.00, mismo concepto en otro idioma puede puntuar 0.07).
- **§2.3, aviso.** `La similitud coseno sería alta (~0.85).` → `La similitud coseno sale alta: entre 0.69 y 0.95 según el modelo en la prueba de arriba (por ejemplo, 0.95 con multilingual-e5-small).`
- **§2.3, simulador (A1).** Añadido aviso visible «Valores ilustrativos inventados, no medidos». Retiradas las etiquetas `Similitud: 0.85 / 0.12 / 0.68 / 0.91`, `Similitud: 0.87 — ¡Debería ser baja!`, `Similitud: 0.89 — Causalidad opuesta`, `Emociones opuestas (¡alta similitud!)`, `similitud coseno de ~0.91`, `similitud 0.87`, `similitud 0.89` (no coincidían con lo que calcula el simulador, que da 1.00 en esos pares); ahora remiten a la medición real.
- **Cabecera «Transformar» (A3).** `Transformarás un esquema relacional en una estrategia de chunking y embedding, justificando las decisiones de granularidad y solapamiento.` → elegir modelo y comprobarlo con datos propios; remite a §1.4 para el troceado.
- **§2.6 (A4).** 70 % de recall@5 pasa a «valor de partida, no un estándar»; «al menos 20 pares (mejor 50–100)»; margen de ±20 puntos con 20 preguntas; remite al aviso del umbral de §1.5.
- **§2.5.3 (A5).** `un payload que multiplica por cinco el coste de inferencia` → `un payload que paga la descripción tantas veces como registros haya` (el «cinco» no tenía fuente).
- **§2.5.5.4 (A6).** `Con ocho sistemas y tres socios externos, veintiocho mapeos bilaterales cuestan` → `Con ocho sistemas, los mapeos bilaterales posibles son n(n−1)/2 = 28 y cuestan` (28 = C(8,2) solo cuenta los ocho sistemas).
- **§2.5.5, fila Neo4j (A7).** `Sin versiones publicadas, y la cardinalidad aún no se aplica en la base de datos.` → versiones 1.0.0–1.2.0 y SDK según su documentación (09/12/2026); la cardinalidad, según el README (copia del 23/10/2026, no reconfirmada).
- **§2.5.5, Databricks.** La cifra del 91 % se describe como prueba del proveedor «con Turing» en un espacio simulado.
- **Menores (D).** §2.2: Projector sin vecinos concretos (`queen`, `prince`, `emperor`, `London`, `Berlin`, `Rome` retirados) y lista de dimensiones con 384 y 3072; §2.4c: `La tabla anterior` → `La tabla de modelos de §2.4b`; §2.5: «Según el autor, circula desde 2024…»; §2.7: la frase sobre CodeBERT y «los modelos de embedding de GitHub Copilot» se sustituye por una cautela sin atribución a Copilot.

**Texto nuevo para aprobación.** Todo lo anterior se aplicó ya con la aprobación en bloque; las redacciones exactas están en los fragmentos `0060`, `0062`, `0063`, `0066`–`0070` y en `git diff`.

**Cifras y fuentes.** Medidas propias del 09/12/2026 (una ejecución, sentence-transformers, tres modelos). Neo4j: documentación del proyecto, 09/12/2026. Databricks: blog de GA (11/11/2026).

**No verificado.** La cardinalidad de Neo4j no se ha reconfirmado (solo README del 23/10). Palantir Foundry no se reverificó. La página volátil §2.4b no se revisó. Los valores de la tabla son de una ejecución y de frases escritas para el ejemplo.

**Comprobado.** Pruebas de contenido y `test_completo` (1.083 ids, sobre `index.html`) en verde; navegador (Chromium): §2.3 muestra la tabla nueva, el aviso del simulador y sin etiquetas fijas, sin errores de página. `test_solo_cambios_f3` es histórico y falla desde v190 por la cabecera de versión (ya fallaba con v201).

**Fallos.** `test_volatil` y `test_reensamblado` fallaron tras los cambios (esperado): se declararon en `EDITADOS` los seis textos editados de v189 y se actualizó el hash del baseline. Las pruebas de Playwright del repo no corren en este entorno (sin módulo); se hizo una comprobación equivalente en el contenedor.
