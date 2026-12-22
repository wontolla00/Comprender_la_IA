# Registro v254 → v255 (22/12/2026)

## División del Cap. 5 (decisión de David, 22/12/2026)

- Corte entre §5.6 y §5.7. 5A conserva `#cap5`; 5B es `#cap5b` (fragmento nuevo `0122b_html_cap5b.html`). Ninguna sección cambia de número.
- Texto nuevo, mío, para revisar: título «Entrenar, comprimir y servir un modelo», subtítulo, «Para quién», frase puente, intro del mapa de 5B y las frases ajustadas del recuadro «qué cubre» de 5A.
- «Resultado de este capítulo»: repartido entre 5A y 5B con las frases originales.
- `duraciones.json`: palabras y minutos declarados del antiguo Cap. 5 repartidos en proporción (5A 9.029 / 34 min; 5B 12.045 / 46 min). Total sin cambio.
- `build.py`, `test_cifras.py` y `densidad.py` admiten ids `capNb`. `test_volatil`: 4 líneas nuevas en EDITADOS.

## Pendiente

- Dividir Cap. 6 y Cap. 13; mover §11.5b y la tabla de jailbreaks.

## Añadido (22/12/2026)

- Checkpoint `quiz-cap5b` (texto mío, para revisar): respuestas basadas en §5.7.5, §5.7b y §5.7c.
- Recuadro «qué cubre» del 5A sacado de la cabecera (texto oscuro sobre fondo azul).
- Modo Núcleo: el checkpoint de 5A se ocultaba con la sección de profundización anterior; corregido en el script de modo de lectura.
