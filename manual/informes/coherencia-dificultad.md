# Coherencia de la dificultad por capítulo (08/12/2026)

**Alcance de la lectura (importante).** Leído por completo: Cap. 0 §0.1 (≈ 2.100 palabras, desde la introducción hasta el comienzo de §0.2) y el comienzo de Cap. 5 (§5.0–§5.1), más una lectura de la cabecera y de la lista de secciones de los 23 capítulos, y un análisis automático de dónde aparece por primera vez cada concepto (`tests/densidad.py` y un recuento de menciones). **No** se han leído completos los ~200.000 palabras restantes; lo que sigue sobre ellos es estructural, no una valoración de cada párrafo.

## Veredicto

La dificultad **no es coherente**: hay una rampa lógica de módulos (puente desde datos → arquitectura → producción → carrera → referencia), pero se rompe en puntos concretos y el primero es justo el que señala el comentario del lector.

## Hallazgos, de más a menos grave

1. **Cap. 0 §0.1: redes neuronales antes de tokens y probabilidad.** En §0.1.1–0.1.2 (≈ 270 palabras) se dice que el modelo es predicción estadística. En §0.1.3, sin transición, aparece una neurona (suma ponderada + sesgo + sigmoide), después retropropagación, regla de la cadena y descenso del gradiente con fórmula (θ_nuevo = θ − η·gradiente) y un ejemplo con cuatro pesos. Luego §0.1.3b (≈ 660 palabras): RNN, estado oculto, tanh, gradiente que se desvanece, LSTM con tres puertas, GRU. Luego una tabla de seis familias de redes (MLP, CNN, RNN, autoencoder, GAN, Transformer), la arquitectura Transformer y la atención con query, key, value, máscara causal y softmax. Todo esto **antes** de §0.2, que es donde se explica qué es un token y qué es una distribución de probabilidad. La cabecera dice «Sin prerrequisitos técnicos nuevos» y «en 60 minutos». El comentario del lector es correcto.
2. **Las definiciones emergentes son más difíciles que el término.** El «vector» se define como «lista ordenada de números (embeddings) que representa las características, el significado semántico o la información compleja de datos…»; el lector novato aprende dos términos nuevos al mirar uno.
3. **Orden de Cap. 5 y volumen.** Cap. 5 tiene 70 secciones y ≈ 21.000 palabras (≈ 3 veces el Cap. 4). Mezcla lo troncal (5.1 distribución, 5.3 generación, 5.7 fine-tuning) con material de referencia avanzado en medio del recorrido: 5.2b «Taxonomía completa de mecanismos de atención: 47 variantes» antes de 5.3. Repite temas ya tratados (temperatura en 0.3 y en 5.4; atención en 0.1.5, 5.2 y 5.2b).
4. **Prerrequisitos que llegan tarde.** «Qué es un tensor» se explica en 5.0, pero vectores, matrices y pesos se usan desde el Cap. 0; LoRA (matrices pequeñas) se explica en 1.6b, cuatro capítulos antes de que el lector llegue al fine-tuning (5.7). Menciones de «fine-tuning» antes del Cap. 5: 53 (Caps. 1, 2, 4); de «embedding» antes del Cap. 2: 38 (Caps. 0 y 1); de «RAG» antes del Cap. 1: 23 (Cap. 0).
5. **Contenido avanzado a la entrada de un capítulo.** En el v189 original, lo primero que ve el lector tras la cabecera del Cap. 6 es el recuadro «Un caso real con números: poda + destilación + MTP» (REAP, expertos MoE, destilación LoRA), y tras la del Cap. 10, «El puente en su forma más pura: regresión simbólica» (PySR, SINDy). El Cap. 13 abre con la escala E0–E4 (MATOS IA) y un laboratorio de red teaming de cinco ejercicios antes de §13.1. Es un orden heredado, no un fallo del refactor.
6. **Material de gobernanza y regulación en el Módulo 1.** El Cap. 4 incluye §4.5 «El AI Act» (con continuación y actualización) cuando el lector aún no ha visto un sistema RAG; el tratamiento completo está en el Cap. 16.
7. **Conceptos citados mucho antes de ser definidos.** «Patrón sándwich»: 30 menciones en los Caps. 1–11 antes de §12.2; «agente»: 112 menciones antes del Cap. 10 (la mayoría genéricas); «AI Act»: 62 antes del Cap. 16. En parte son remisiones hacia delante, que es legítimo si se señalan como tales.
8. **Pequeñas incoherencias detectadas al leer:** la subtítulo del Cap. 0 dice «en 60 minutos» y la cabecera calcula ≈ 1 h 30 min; los dos primeros objetivos del Cap. 0 son casi iguales («Explicarás… por qué un LLM no es una base de datos» y «Explicar por qué un LLM predice en lugar de saber»); en el Cap. 10 hay dos secciones tituladas «10.3» (no verificado si es duplicado de contenido o de título).

## Lo que está bien resuelto (conservar y copiar)

- **5.0 «Qué es un tensor»**: dice por qué va antes, para quién es y cuándo saltarla.
- **1.6b «Lo mínimo que necesitas antes de LoRA y RAFT»** con checklist previa al Cap. 5, y los ejemplos numéricos propios con una sola unidad que advierten qué enseñan y qué no.
- Etiquetas «Avanzado · Opcional», «Referencia», «Frontera de investigación»; recuadro «Resultado de este capítulo» en cada capítulo; prerrequisitos declarados por capítulo (Cap. 5: Módulo 1; Cap. 6: Caps. 5 y 6, etc.).

## Propuestas (ninguna aplicada; requieren decisión del autor)

1. **Reordenar §0.1 sin reescribir:** mover §0.2 (tokens, probabilidad) antes de §0.1.3, y dejar RNN/LSTM/GRU, la tabla de familias y la retropropagación en un bloque «Avanzado · Opcional» o en el Cap. 5. Mantener en §0.1 solo lo necesario para el modelo mental: predice el siguiente token a partir de una distribución.
2. **Añadir un paso previo breve** («qué es una red neuronal, en una página, sin fórmulas») en el Cap. 0 antes de la primera neurona.
3. **Reordenar el Cap. 5:** llevar 5.2b (47 variantes) y 5.5c–5.5e a un tramo claramente de referencia al final; subir 5.7 (fine-tuning) cuando el Módulo 1 ya lo ha anticipado con LoRA.
4. **Mover los recuadros de entrada** de los Caps. 6, 10 y 13 y el laboratorio del Cap. 13 a donde corresponden por tema.
5. **Mover §4.5 (AI Act)** al Cap. 16 o dejar en el Cap. 4 solo un párrafo con remisión.
6. **Corregir las incoherencias menores** del hallazgo 8.
