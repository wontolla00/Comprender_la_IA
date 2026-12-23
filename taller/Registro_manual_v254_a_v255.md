# Registro v254 → v255 (22/12/2026)

## División del Cap. 5 (decisión de David, 22/12/2026)

- Corte entre §5.6 y §5.7. 5A conserva `#cap5`; 5B es `#cap5b` (fragmento nuevo `0122b_html_cap5b.html`). Ninguna sección cambia de número.
- Texto nuevo, mío, para revisar: título «Entrenar, comprimir y servir un modelo», subtítulo, «Para quién», frase puente, intro del mapa de 5B y las frases ajustadas del recuadro «qué cubre» de 5A.
- «Resultado de este capítulo»: repartido entre 5A y 5B con las frases originales.
- `duraciones.json`: palabras y minutos declarados del antiguo Cap. 5 repartidos en proporción (5A 9.029 / 34 min; 5B 12.045 / 46 min). Total sin cambio.
- `build.py`, `test_cifras.py` y `densidad.py` admiten ids `capNb`. `test_volatil`: 4 líneas nuevas en EDITADOS.

## Pendiente

- Mover §11.5b y la tabla de jailbreaks.

## Añadido (22/12/2026)

- Checkpoint `quiz-cap5b` (texto mío, para revisar): respuestas basadas en §5.7.5, §5.7b y §5.7c.
- Recuadro «qué cubre» del 5A sacado de la cabecera (texto oscuro sobre fondo azul).
- Modo Núcleo: el checkpoint de 5A se ocultaba con la sección de profundización anterior; corregido en el script de modo de lectura.

## Cap. 6 → 6A / 6B / 6C (23/12/2026)

- Fragmentos nuevos: `0151b` (checkpoint y resultado de 6A, cabecera de 6B), `0170b` (checkpoint y resultado de 6B, cabecera de 6C), `0184b` (resultado de 6C). §6.14 pasa en `orden.txt` detrás de §6.5.
- Texto mío, para revisar: checkpoints `quiz-cap6` y `quiz-cap6b`, objetivos y mapas de 6B y 6C, puentes de transición, resultado de 6C.
- Resultado de 6A y 6B: reparto del texto anterior. Fila «GraphRAG» y «Memoria» del mapa de 6A: pasan a los mapas de 6B y 6C.
- Índice temático y glosario: etiquetas «Cap. 6» actualizadas a 6A, 6B o 6C según la sección. Las menciones genéricas a «Cap. 6» en el resto del texto se dejan.
- Duraciones: los 55 min declarados se reparten por palabras (12, 23, 20); el tiempo mostrado sale del ritmo de 100 palabras/min.

## Cap. 13 → 13A / 13B y red teaming al Cap. 21 (23/12/2026)

- §13.13 pasa a §21.9b (13.13.x → 21.9b.x), con su laboratorio, antes de §21.10. Anclas `#s1313…` sin cambios.
- Texto mío, para revisar: resultado repartido entre 13A y 13B, objetivo y entradilla de 13B, puente y nota sobre el traslado.
- Checkpoints nuevos (`quiz-cap13`, `quiz-cap13b`): cinco preguntas cada uno, texto mío, para revisar.
- Checkpoints de cinco preguntas, texto mío, para revisar: nuevos en Cap. 0, 2, 3, 4, 7, 8, 10, 11, 14, 15, 16, 21 y 22 (65 preguntas); dos más en `quiz-cap1`, `cap5`, `cap5b`, `cap6`, `cap6b`, `611` (6C), `cap9`, `cap12` y `cap20` (18 preguntas). Quince distractores alargados para que la opción correcta no destaque por su longitud. `quiz-611` no tenía recuadro de resumen: añadido.
