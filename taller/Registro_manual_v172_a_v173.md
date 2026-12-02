# Registro v172 → v173 (redes recurrentes, §0.1.3b)

## Qué cambió
- `index.html`: subsección `s013b` (§0.1.3b) entre el ejemplo de retropropagación y §0.1.4, con dos `iframe srcdoc`, glosarios emergentes (RNN, estado oculto, LSTM, puertas, GRU), nota `s013b-recurrentes-2026-12` y entrada en el índice; versión v172 → v173.
- Fuentes de los ejemplos: `taller/widget_rnn_olvido.html` (idéntico al incrustado) y `taller/widget_celda_lstm_gru.html`.
- Origen: post de techNmak (Triaje `2026-12-02 (c)`), descartado como fuente.

## Cómo se generaron (otros modelos) y cómo se eligieron
- Prompts: bloque común + prompt A (celda LSTM/GRU) + prompt B (RNN desplegado) + plantilla de aceptación con vectores de prueba calculados aparte.
- Se probaron 10 versiones en Chrome a 1000 y 390 px: todos los escenarios, pasos y extremos; los valores se compararon con un cálculo independiente en Python.

## Resultados negativos (consignados)
- RNN: una versión no ejecuta (markdown pegado dentro del script); otra lanza errores de JavaScript y le faltan valores; otra es un proyecto React/TSX, no un HTML autónomo. Entre las dos buenas, una tenía «Schmidhuber, S.» en las referencias (corregido a J.).
- LSTM/GRU: dos versiones muestran «NaN» en las fórmulas (variable `s` usada como número y como objeto); una omite la nota de la puerta de olvido de 2000 y superpone en la barra los dos términos; dos dibujan a la vez el diagrama LSTM y el GRU, y una de ellas imprime una etiqueta rota («entity-Cummins») en el texto; la elegida tenía las etiquetas de las puertas solapadas con su valor y una flecha cruzando la caja de g (corregidos).
- Ajuste de integración: en el RNN, `scrollIntoView` se sustituyó por `window.scrollTo`, para que el cambio de panel no desplace la página del manual (probado dentro de un `iframe`).

## Verificado
- Vectores de prueba (LSTM inicial, olvidar todo, recordar todo, entradas a cero, GRU; RNN: cuatro escenarios y entrada constante) con tolerancia 1e-3; sin errores de consola; sin desbordes horizontales a 390 px; div equilibrados, sin ids duplicados.
- Resúmenes de arXiv: Vaswani et al. (1706.03762), Pascanu et al. (1211.5063), Cho et al. (1406.1078; el resumen no menciona las puertas: que la GRU se introduce en ese artículo es conocimiento previo, no comprobado ahora).

## Sin verificar
- Los artículos de Hochreiter y Schmidhuber (1997), Gers et al. (2000) y Bengio et al. (1994) no se releyeron en esta sesión.
- Defectos conocidos y no corregidos: en escala logarítmica, las etiquetas de barras muy pequeñas del RNN se solapan un poco; los ejemplos usan una sola unidad.

## Decisiones
- Se numeró «0.1.3b» para no renumerar 0.1.4 y 0.1.5, que se citan en otros sitios.
- Sin nombrar proyectos propios (el repositorio es público).
