# Cap. 1 — lectura en profundidad, remisiones y decisión (08/12/2026, sobre v195)

Método: texto del capítulo extraído del HTML construido (7.315 palabras visibles, sin el código de los ejemplos), leído de principio a fin; remisiones buscadas entrantes (otros capítulos y páginas volátiles → Cap. 1), salientes (Cap. 1 → resto) e internas; el dato del paper de RAFT verificado contra arXiv 2403.10131 (copia consultada el 21/11/2026 por la herramienta de lectura). Nada de lo siguiente está aplicado.

## Veredicto
Las dos primeras secciones (1.1–1.4, ≈ 2.900 palabras) cumplen lo que promete el título («tu pipeline ETL, pero semántico»). **El 49 % del capítulo (≈ 3.560 palabras: §1.6b 2.284 + §1.8 1.276) trata de LoRA y RAFT**, y el ejercicio práctico, lo más útil para quien llega sin experiencia, queda al final, **después** del recuadro «Resultado de este capítulo». Un lector nuevo recibe el pipeline RAG y, sin aviso, matrices A y B, α/r, inicialización de B, distractores, y una sección de marcas de agua estadísticas con el Art. 50.2 del AI Act.

## Hallazgos
### Estructura y dificultad
1. Peso desproporcionado de §1.6b y §1.8 (49 %). §1.6b ya es «profundización» (oculta en modo núcleo) y el índice las llama «Prerrequisito de Cap. 5 · saltable», pero **§1.8 no está marcada como profundización** y el texto de §1.6b dice que «1.6b y 1.8 están marcadas “Obligatorio”», lo contrario.
2. El **ejercicio práctico («1.x»)** está después del Resultado, con numeración «1.x» literal. No aparece en el índice general.
3. El orden de lectura natural sería: pipeline (1.1–1.4) → ejercicio → comparativa (1.7) → bloque opcional (1.6b, 1.8).
4. **Dos ejemplos conductores compiten**: el «Caso ancla» (aseguradora, 1.200 pólizas) solo aparece en la apertura y nunca se retoma; en §1.2 se presenta Meridian Energy como «el ejemplo que nos acompañará durante todo el manual». El capítulo promete «sabrás cómo diseñar el pipeline que resuelve este problema» y no lo resuelve.
5. Hay un hueco de numeración (1.1–1.4, 1.6b, 1.7, 1.8, «1.x»), explicado en una nota de proceso dentro del texto del alumno.

### Cifras y citas (regla de no-sobreclaim)
6. **«Contextual: LLM añade contexto al chunk (+35 % recall)»** (panel de la fase 2, §1.3) contradice la propia §1.4, que dice con razón que el 35 % es reducción de la tasa de fallo, «no puntos de recall ganados». Es el error de «cita invertida» que el manual enseña a detectar.
7. **RAFT 80/20 contradictorio** (verificado con el paper): §1.6b dice que el 80 % de los ejemplos incluye el documento oráculo y el 20 % no; §1.8 dice que el mejor rendimiento sale con «~80 % con distractores / ~20 % con solo el oráculo», que además es otra cosa (en el paper, la fracción P conserva el oráculo **y** distractores y el resto lleva **solo distractores**) y presenta como hallazgo lo que el paper llama un ajuste: la P óptima varía entre conjuntos de datos (40 %, 60 % y 100 % en sus pruebas). La frase sobre «si entrenas solo con distractores, el modelo puede volverse excesivamente escéptico» no la he podido verificar en el paper.
8. **Costes de RAFT sin fuente ni fecha** (§1.8): «50–200 €», «300–1.500 €», «2–10 h de A100», «30–150 €»; y en §1.6b «80 GB de VRAM», «8 GB», «~280 matrices», «miles de euros». El capítulo usa en su arranque la fórmula honesta «regla práctica del autor, sin medición»; estas cifras no la llevan.
9. **Tres versiones de la regla de chunking**: «256–512 tokens + 10 % de solapamiento» (§1.3), «256–512 y 10–15 %» (§1.4) y «300–500 tokens con solapamiento de 50–100» (ejercicio).
10. El ejercicio se anuncia como «✓ Ejecutable» y usa `gpt-4o-mini`; **no he podido ejecutarlo** (necesita clave de API y descarga del modelo de embeddings). El umbral de distancia 1,5 no tiene justificación en el texto.

### Remisiones
11. **Remisión equivocada**: late chunking dice «interacciona con la elección de modelo de embedding — ver §2.5». §2.5 es «Por qué fracasó la Web Semántica»; el lugar correcto es **§2.4b** («Elegir un modelo de embedding»).
12. Remisiones salientes comprobadas y correctas: §6.2 (híbrida), §6.7 y §6.7.1, §6.9, Cap. 5.5, §10.10.3, Cap. 16.
13. **Entrantes** (Cap. 4 → §1.7; Cap. 5 → §1.6b y §1.8; Cap. 6 → §1.4; Cap. 7 → §1.4; Cap. 9 → §1.8; página «modelos» → §1.4 y §1.7): todas apuntan a ids y números que se conservan en cualquier reordenado propuesto aquí.

### Notas de proceso en texto del alumno
14. «(Nota de numeración: esta sección puente se referencia como “1.6b”…)» (§1.6b) y «Reemplaza el diagrama estático. Clic en nodo, Play anima flujo offline → online.» (§1.3).

### Texto
15. Solo se declara un objetivo de aprendizaje («Mapear…»); el resto de capítulos revisados hasta ahora declara tres.
16. El recuadro «Resultado de este capítulo» afirma que «entiendes cómo se construye un dataset RAFT», algo que quien salte §1.8 (saltable según el índice) no habrá visto.

## Propuestas
| # | Propuesta | Toca texto del autor |
|---|---|---|
| 1 | Mover el ejercicio antes de §1.6b y numerarlo «1.5» (hueco de numeración cubierto); añadirlo al índice | Rótulo «1.x» → «1.5» |
| 2 | Marcar §1.8 (con la radioactividad) como «Avanzado · Opcional» (oculta en modo núcleo); en modo núcleo el capítulo pasa de ≈ 7.300 a ≈ 3.900 palabras | Solo atributo + rótulo en el índice |
| 3 | Reconciliar «1.6b y 1.8 están marcadas “Obligatorio”» → «son prerrequisito del Cap. 5 y saltables ahora»; ajustar el índice («incl. 1.6b LoRA/RAFT + 1.8» → «1.6b y 1.8 opcionales») y el Resultado («si leíste 1.6b y 1.8, además…») | Sí, tres frases |
| 4 | Corregir «+35 % recall» → «−35 % de fallos de recuperación (Anthropic, 2024; §1.4)» | Sí, una cifra |
| 5 | RAFT: sustituir la frase del 80/20 de §1.8 por lo que dice el paper (P varía entre 40 % y 100 %; 80/20 es un ejemplo); dejar §1.6b como «ejemplo» | Sí, un párrafo |
| 6 | Marcar las cifras de coste de §1.8 y §1.6b como «orden de magnitud, estimación del autor sin medición (dic. 2026)», o retirarlas | Sí, etiquetas |
| 7 | Unificar la regla de chunking: «256–512 tokens, solapamiento 10–15 % (regla práctica del autor)» en §1.3, §1.4 y el ejercicio | Sí, tres sitios |
| 8 | Corregir «ver §2.5» → «ver §2.4b» | Sí, un número |
| 9 | Retirar las dos notas de proceso (texto literal al Registro) | Sí (borrado) |
| 10 | Caso ancla: o bien retomarlo en 1.4 y en el Resultado, o bien fundirlo con Meridian | Sí (decisión del autor) |
| 11 | Añadir dos objetivos (chunking; RAG frente a fine-tuning) | Sí (texto nuevo) |
| 12 | Ejercicio: o marcar «no verificado por el autor en esta edición» o ejecutarlo y fecharlo | Decisión del autor |
