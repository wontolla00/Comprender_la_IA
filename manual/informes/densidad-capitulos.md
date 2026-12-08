# Densidad por capítulo (08/12/2026)

Medido con `tests/densidad.py` sobre el `index.html` v193 (archivo único). **Son indicadores de proxy, no un veredicto**; sirven para comparar capítulos entre sí y para decidir dónde mirar a mano.

## Cómo se mide

- **Prosa** = solo `<p>` y `<li>` de ≥ 5 palabras (sin código ni tablas). «total» = todas las palabras visibles del capítulo, con tablas, widgets y laboratorio.
- **Frase media / % de frases > 30 palabras / párrafo medio / párrafos > 120 palabras.**
- **INFLESZ** (legibilidad en español; sílabas aproximadas por grupos vocálicos): < 40 muy difícil, 40–55 algo difícil, 55–65 normal, 65–80 bastante fácil.
- **Términos nuevos por 1000 palabras:** SIGLAS, CamelCase, términos con dígitos y lo que va en negrita/código, contados la primera vez que aparecen en el manual (se acumulan desde el Cap. 0). Es una estimación: no distingue un término técnico de una sigla trivial.
- **Palabras por H2** (mediana): tramo de texto entre títulos de sección. **Índice de densidad** = media de z-scores de 7 indicadores (frase media, % frases largas, párrafo medio, 100 − INFLESZ, términos nuevos/1000, palabras por H2, párrafos largos/1000); 0 = media del manual.
- **Límites:** «ejemplos por 1000» cuenta solo «Por ejemplo/Ejemplo/Caso N» y subestima los casos narrados; «figuras» cuenta solo `<svg>` (no diagramas hechos con CSS); «interactivos» cuenta `onclick`, incluidos botones de pestañas.

## Tabla

| Cap. | total | frase | % >30 | párr. | párr.>120 | INFLESZ | nuevos/1000 | pal./H2 | H2>2500 | código | tablas | figuras | interact. | índice | salto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10336 | 13.8 | 5 | 59 | 12 | 57 | 16.1 | 666 | 1 | 0 | 9 | 1 | 13 | 0.49 | +0.00 |
| 1 | 7241 | 13.2 | 4 | 35 | 4 | 62 | 44.9 | 400 | 0 | 1 | 2 | 0 | 34 | 0.09 | -0.40 |
| 2 | 5226 | 13.9 | 6 | 48 | 0 | 62 | 22.1 | 238 | 0 | 0 | 8 | 0 | 0 | -0.43 | -0.52 |
| 3 | 3322 | 11.8 | 4 | 33 | 1 | 64 | 26.0 | 232 | 0 | 0 | 4 | 0 | 0 | -0.68 | -0.25 |
| 4 | 7254 | 14.6 | 7 | 50 | 5 | 62 | 20.1 | 245 | 1 | 3 | 3 | 0 | 0 | -0.01 | +0.67 |
| 5 | 20869 | 16.5 | 11 | 51 | 13 | 63 | 30.0 | 876 | 1 | 1 | 24 | 0 | 15 | 0.78 | +0.79 |
| 6 | 22229 | 14.7 | 6 | 38 | 6 | 62 | 33.4 | 872 | 2 | 3 | 26 | 4 | 41 | 0.18 | -0.60 |
| 7 | 6334 | 13.7 | 7 | 44 | 3 | 62 | 15.3 | 961 | 0 | 1 | 6 | 0 | 5 | 0.09 | -0.09 |
| 8 | 8927 | 15.3 | 7 | 41 | 2 | 64 | 16.9 | 355 | 0 | 11 | 9 | 0 | 0 | -0.33 | -0.42 |
| 9 | 14258 | 15.0 | 8 | 45 | 8 | 55 | 13.5 | 388 | 1 | 0 | 21 | 1 | 26 | 0.18 | +0.51 |
| 10 | 26066 | 16.3 | 12 | 61 | 23 | 62 | 15.8 | 824 | 2 | 4 | 20 | 0 | 3 | 0.77 | +0.59 |
| 11 | 3992 | 14.8 | 8 | 33 | 1 | 51 | 23.0 | 516 | 0 | 0 | 7 | 0 | 4 | 0.25 | -0.52 |
| 12 | 9146 | 15.7 | 9 | 44 | 3 | 57 | 16.5 | 890 | 1 | 2 | 7 | 0 | 12 | 0.40 | +0.15 |
| 13 | 23320 | 15.8 | 9 | 54 | 15 | 59 | 12.8 | 795 | 3 | 3 | 30 | 0 | 0 | 0.51 | +0.11 |
| 14 | 7198 | 15.2 | 8 | 50 | 6 | 58 | 8.3 | 373 | 1 | 0 | 7 | 0 | 3 | 0.11 | -0.40 |
| 15 | 5175 | 20.3 | 20 | 62 | 5 | 63 | 19.2 | 358 | 0 | 1 | 5 | 0 | 6 | 1.08 | +0.97 |
| 16 | 7049 | 15.4 | 7 | 46 | 3 | 61 | 14.4 | 504 | 0 | 1 | 5 | 0 | 0 | 0.08 | -1.00 |
| 17 | 1978 | 15.9 | 4 | 42 | 0 | 66 | 8.2 | 240 | 0 | 0 | 2 | 0 | 0 | -0.76 | -0.84 |
| 18 | 1529 | 13.3 | 0 | 23 | 0 | 70 | 10.0 | 186 | 0 | 0 | 1 | 0 | 2 | -1.49 | -0.73 |
| 19 | 3193 | 11.4 | 1 | 25 | 0 | 63 | 8.3 | 252 | 0 | 0 | 1 | 0 | 0 | -1.31 | +0.18 |
| 20 | 10463 | 16.5 | 11 | 69 | 14 | 56 | 4.6 | 648 | 2 | 0 | 4 | 0 | 9 | 0.80 | +2.11 |
| 21 | 7643 | 12.3 | 3 | 34 | 2 | 66 | 24.2 | 535 | 0 | 0 | 14 | 0 | 7 | -0.56 | -1.36 |
| 22 | 5403 | 14.2 | 6 | 32 | 1 | 61 | 36.7 | 308 | 0 | 1 | 7 | 0 | 7 | -0.22 | +0.34 |

## Lectura

1. **El salto es sobre todo de volumen, no de dificultad de frase.** Los capítulos del Módulo 1 (0–4) tienen de 3.300 a 10.300 palabras; el Cap. 5 salta a 20.900, y los Caps. 6, 10 y 13 a 22.200, 26.100 y 23.300 (entre 2 y 3 veces más). La dificultad por frase apenas cambia (frase media de 13 a 16 palabras).
2. **Dónde se junta densidad de texto y volumen:** Caps. 5, 10, 13 y 20. Los Caps. 10 y 13 acumulan 23 y 15 párrafos de más de 120 palabras; el Cap. 13 tiene 3 secciones H2 de más de 2.500 palabras y 0 figuras ni interactivos en 23.000 palabras.
3. **Densidad terminológica:** el pico de términos nuevos está en el Cap. 1 (45 por 1000, esperado: es el puente de vocabulario), seguido de los Caps. 22, 6 y 5 (37, 33 y 30). Los Caps. 5 y 6 son además los más largos del Módulo 2, de modo que los términos llegan a la vez que el volumen.
4. **El Cap. 0, que es la puerta de entrada, no es el más fácil:** INFLESZ 57, 12 párrafos de más de 120 palabras y tramos de 666 palabras entre títulos. Los Caps. 2 y 3 son más fáciles (índice −0,4 y −0,7).
5. **Cap. 15 (MLOps):** el índice más alto (1,08) por frases largas (frase media 20,3; 20 % de frases de más de 30 palabras), aunque es corto. Candidato a revisión de frases, no de estructura.
6. **La curva no es una rampa.** Va en dientes de sierra (Caps. 2–3 fáciles, Cap. 4 sube, Cap. 5 sube más, Cap. 6 baja, Caps. 9–10 suben). El Cap. 20 (referencia) tiene el índice más alto tras el Cap. 15 y 8.000 palabras de prosa.
7. **Casi no hay figuras:** 1 en el Cap. 0, 4 en el Cap. 6, 1 en el Cap. 9 y ninguna en el resto (con la salvedad de los diagramas hechos con CSS, que no se cuentan).

## Qué no se puede concluir

- No se ha medido comprensión real ni con lectores; la INFLESZ y el resto son proxies de texto.
- El ritmo de 100 palabras por minuto sigue sin validar.

## Propuestas ordenadas por coste

1. **Partir los H2 largos** de los Caps. 13, 6, 10 y 20 con subtítulos H3 y un resumen de 3 líneas al inicio de cada tramo (sin tocar el texto del autor).
2. **Resumen de una página y ejemplo mínimo al comienzo** de los Caps. 5, 6, 10 y 13.
3. **Rebajar el Cap. 0:** dividir sus párrafos largos y añadir un diagrama del recorrido de una petición.
4. **Revisar las frases largas** del Cap. 15 y de los Caps. 5, 10 y 20.
5. **Un intermedio entre los Caps. 4 y 5** (el salto de volumen es de 3×): un capítulo-puente corto o dividir el Cap. 5.
