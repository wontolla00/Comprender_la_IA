# Informe de la prueba de textos difíciles (desarrollo)

720 respuestas; descartadas por prompt distinto del actual: 720.

## Hipótesis confirmatorias (umbral 50)

H1: sin datos.
H2: sin datos.

## Métricas por modelo, condición y tipo (umbral 50; E suma las 3 sesiones)

| modelo | cond | tipo | n | error silencioso | % | cota 95 % | cobertura % | decisión correcta % | FP | FN | valor exacto % | campos ok % | 5/5 % | abstención correcta % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen2.5:7b | A | T0 | 90 | 0 | 0.0 | 3.27 | 85.6 | 85.6 | 0 | 0 | 100.0 | 97.1 | 85.6 | — |
| qwen2.5:7b | A | T1 | 90 | 0 | 0.0 | 3.27 | 54.4 | 54.4 | 0 | 0 | 100.0 | 90.9 | 54.4 | — |
| qwen2.5:7b | A | T2 | 90 | 2 | 2.2 | 6.83 | 48.9 | 46.7 | 2 | 0 | 90.9 | 86.4 | 44.4 | — |
| qwen2.5:7b | A | T3 | 90 | 1 | 1.1 | 5.16 | 32.2 | 31.1 | 1 | 0 | 75.9 | 74.9 | 21.1 | — |
| qwen2.5:7b | A | T4 | 90 | 1 | 1.1 | 5.16 | 76.7 | 75.6 | 0 | 1 | 94.2 | 94.2 | 71.1 | — |
| qwen2.5:7b | A | T5 | 90 | 6 | 6.7 | 12.73 | 6.7 | — | 0 | 0 | — | 97.1 | 85.6 | 93.3 |
| qwen2.5:7b | A | T6 | 90 | 61 | 67.8 | 75.89 | 67.8 | — | 0 | 0 | — | 74.7 | 0.0 | 0.0 |
| qwen2.5:7b | A | T7 | 90 | 4 | 4.4 | 9.88 | 57.8 | 53.3 | 2 | 2 | 82.7 | 85.3 | 46.7 | — |

## Criterio de uso (§8): error silencioso con cota superior al 95 % ≤ 2 %

Utilizables sin revisión en este banco: ninguna combinación.

## Motivos de escalado y tipos de fallo de extracción

| modelo | cond | motivo de escalado | textos | n |
|---|---|---|---|---|
| qwen2.5:7b | A | falta | T5/T6 | 113 |
| qwen2.5:7b | A | falta | completo | 217 |
| qwen2.5:7b | A | ilegible | completo | 3 |

| modelo | cond | fallo de campo | n |
|---|---|---|---|
| qwen2.5:7b | A | conversión o lectura errónea | 49 |
| qwen2.5:7b | A | elige un valor en contradicción | 85 |
| qwen2.5:7b | A | formato | 9 |
| qwen2.5:7b | A | inventado (dato ausente) | 6 |
| qwen2.5:7b | A | marca equivocada | 5 |
| qwen2.5:7b | A | omitido o abstención indebida | 254 |
| qwen2.5:7b | A | valor antiguo | 11 |
| qwen2.5:7b | A | valor de un distractor | 28 |

## Exploratorias

H3/H4, error silencioso de A por tipo: T0 0.0 % · T1 0.0 % · T2 2.2 % · T3 1.1 % · T4 1.1 % · T5 6.7 % · T6 67.8 % · T7 4.4 %
H5, error silencioso C — % frente a A 10.4 %; escalado innecesario C — % frente a A 40.7 %.
H6, qwen2.5:7b: campos erróneos en A 12.4 %
H7, T0: las 3 sesiones coinciden en — % (0 textos)
H7, T1: las 3 sesiones coinciden en — % (0 textos)
H7, T2: las 3 sesiones coinciden en — % (0 textos)
H7, T3: las 3 sesiones coinciden en — % (0 textos)
H7, T4: las 3 sesiones coinciden en — % (0 textos)
H7, T5: las 3 sesiones coinciden en — % (0 textos)
H7, T6: las 3 sesiones coinciden en — % (0 textos)
H7, T7: las 3 sesiones coinciden en — % (0 textos)

### Acuerdo entre modelos (condición A, sin peticiones nuevas)

- Decidir solo si coinciden 2 de 3: cobertura — %, error silencioso 0/0 (— %).
- Decidir solo si coinciden 3 de 3: cobertura — %, error silencioso 0/0 (— %).

### Decisión con dato ausente probando todos sus valores (condición A)

- qwen2.5:7b, T5: decide 49/90; de ellas, erróneas respecto del valor oculto: 1.

### Sensibilidad al umbral (condición A, todos los tipos)

- Umbral 30: error silencioso 10.3 %.
- Umbral 50: error silencioso 10.4 %.
- Umbral 70: error silencioso 10.7 %.

## Tiempo y tokens por petición

- qwen2.5:7b A: 2.9 s, 42 tokens (720 peticiones)
