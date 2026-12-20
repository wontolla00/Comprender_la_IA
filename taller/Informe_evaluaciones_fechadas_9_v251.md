# Informe — evaluaciones fechadas de §9.1, §9.5 y §9.10.5 (y FACTS en 0475)
Fecha: 20/12/2026. Solo lectura; propuestas U1–U3 a la espera de aprobación. Lecturas con WebFetch (resumen).

## Coincide
- §9.10.5 (0227), tabla del LDT (arXiv 2605.08605, v2 del 5/11/2026; Davis, Haller, Alfarano, Santolucito): Apéndice J, evaluación de octubre de 2026 con Claude Opus 5.5, GPT-6 Astra y GPT-6.1 Sol vía OpenRouter, primeros 50 puzzles de cada prueba, esfuerzo «high», máximo 100.000 tokens de salida. Sudoku-Extreme 54 % / 68 % / 44 % (1,02 / 1,42 / 0,19 USD por puzzle); Snowflake 100 / 100 / 96 %; Maze-Hard 26 / 26 / 12 %. Evaluación de abril de 2026 con Claude Opus 4.6, DeepSeek V4-Pro y GPT-5.4: 0,0 % en las tres pruebas (200 puzzles). Tabla 1: TRM 5M, 79,5 %, 4,7 h de B200; LDT 800K, 99,988 %, 13 min. Resumen de arXiv: 99,999 % de 422.786 puzzles de prueba, 4 errores en ~1,27 M evaluaciones. Sin cambios. Las afiliaciones «Axiom, Amherst y Barnard» no figuran en la página de arXiv (no comprobadas).
- §9.1 (volátil 0211), fotografía de diciembre de 2026: la clasificación oficial de ARC Prize (semiprivado, modo Standard) da GPT-6.3 Astra 83,0 %, Claude Fable 5.2 81,2 %, GPT-6.2 Astra 70,3 %, Gemini 4 Carbon 65,1 %: coincide. Fechas de lanzamiento de la página: 11/12, 09/11, 17/11 y 10/11/2026.

## Discrepancias (propuestas)
- U1 (0211 volátil, tabla de marzo de 2026, bloque «Concepto del autor»): la clasificación actual da Gemini 3.1 Pro 0,4 % (5/03/2026), GPT-5.4 0,2 % (5/03/2026) y Claude Opus 4.6 0,5 % (fechado 5/02/2026), todos en modo Standard; el manual da 0,37 %, 0,25 % y «≈ 0 %». 0,37 % redondea a 0,4 %; 0,25 % para Opus 4.6 y «≈ 0 %» para GPT-5.4 no coinciden. La página redondea a un decimal; no se pudieron contrastar los valores originales del lanzamiento.
- U2 (0211 volátil, mismo bloque): «Las puntuaciones con arnés propio quedan fuera de la clasificación» no es exacto: la página publica una columna «Provider adapter» (el modelo usa las funciones recomendadas por su proveedor para conservar más estado) con 100,0 % (GPT-6.3 Astra), 97,7 % (Fable 5.2), 100,0 % (GPT-6.2 Astra) y 99,1 % (Gemini 4 Carbon). «Decenas de miles de USD por evaluación»: la página da 22,1 / 21,9 / 29,5 / 7,2 mil USD.
- U3 (0215, §9.5): «Ejemplos de nombres en diciembre de 2026» cita GPT-6 Astra y GPT-6.1 Sol (nombres de octubre del apéndice J) y DeepSeek-R1, y la tabla dice «vs. o3 completo». En diciembre de 2026 el catálogo vigente es GPT-6.3 Astra y GPT-6.2 Sol (OpenAI), Fable 5.2 (Anthropic) y DeepSeek V4-Pro / deepseek-flash.

## No comprobado
- FACTS Grounding (0475): la clasificación de Kaggle no devuelve tabla a la lectura automática (solo metadatos); 84,2 % (GPT-6.1 Terra), 62,4 % (Opus 5.5), 62,5 % (Sonnet 5.5), 57,0 % (Haiku 5.5) y 48,6 % (Gemini 3 Flash Preview) siguen como «copia consultada el 07/12/2026». Sin cambio.

## Aplicado (20/12/2026, aprobado por el autor)
U1-U3 en volatil/modelos/0211 y 0215. FACTS (0475) sin cambio.
