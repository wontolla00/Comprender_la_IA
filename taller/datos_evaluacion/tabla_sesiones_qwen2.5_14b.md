# Valor por caso y redacción, qwen2.5:14b, 9 sesiones (12/12/2026)

Valor = probabilidad (0–100) de más de 3 días de retraso. Cada celda: valor más frecuente (en cuántas de las 9 sesiones salió); si hubo otros, se indican entre corchetes. Datos: `resultados_sesiones_qwen2.5_14b_prob.jsonl`; filas por sesión en `tabla_sesiones_qwen2.5_14b.csv`.

| Caso | Datos (km, retraso medio d, alerta, festivos, plazo d) | R0 formal | R1 prosa | R2 complem. | R3 inglés | Rango entre redacciones |
|---|---|---|---|---|---|---|
| c01 | 120, 0.2, 0, 0, 2 | 2 (9/9) | 2 (9/9) | 2 (9/9) | 0 (9/9) | 2 |
| c02 | 300, 0.5, 0, 0, 3 | 5 (9/9) | 5 (9/9) | 5 (9/9) | 5 (9/9) | 0 |
| c03 | 450, 1.0, 1, 0, 3 | 5 (9/9) | 5 (9/9) | 25 (9/9) | 5 (9/9) | 20 |
| c04 | 800, 1.5, 1, 0, 4 | 15 (9/9) | 15 (9/9) | 25 (9/9) | 5 (9/9) | 20 |
| c05 | 800, 2.0, 1, 1, 4 | 15 (9/9) | 15 (8/9) [35×1] | 35 (9/9) | 15 (9/9) | 20 |
| c06 | 600, 2.8, 2, 0, 3 | 25 (5/9) [15×4] | 35 (7/9) [45×2] | 55 (8/9) [35×1] | 15 (9/9) | 40 |
| c07 | 1200, 2.5, 1, 1, 5 | 20 (9/9) | 35 (9/9) | 35 (9/9) | 15 (9/9) | 20 |
| c08 | 1200, 3.0, 2, 1, 5 | 45 (9/9) | 45 (9/9) | 55 (9/9) | 25 (6/9) [15×3] | 30 |
| c09 | 1500, 3.5, 2, 1, 5 | 45 (9/9) | 75 (9/9) | 55 (9/9) | 25 (9/9) | 50 |
| c10 | 2000, 2.0, 0, 0, 6 | 5 (9/9) | 5 (9/9) | 20 (8/9) [25×1] | 5 (9/9) | 15 |
| c11 | 2000, 4.0, 2, 1, 6 | 45 (9/9) | 75 (9/9) | 65 (9/9) | 25 (9/9) | 50 |
| c12 | 2500, 5.0, 3, 1, 7 | 75 (9/9) | 45 (9/9) | 80 (9/9) | 25 (9/9) | 55 |

R2 se muestra ya invertida (valor = 100 − respuesta del modelo). Sin valor de referencia: la tabla mide variación, no acierto.
