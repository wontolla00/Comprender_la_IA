# Informe de la prueba de textos difíciles (desarrollo)

720 respuestas; descartadas por prompt distinto del actual: 0.

## Hipótesis confirmatorias (umbral 50)

H1: sin datos.
H2: sin datos.

## Métricas por modelo, condición y tipo (umbral 50; E suma las 3 sesiones)

| modelo | cond | tipo | n | error silencioso | % | cota 95 % | cobertura % | decisión correcta % | FP | FN | valor exacto % | campos ok % | 5/5 % | abstención correcta % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen2.5:7b | A | T0 | 90 | 0 | 0.0 | 3.27 | 100.0 | 100.0 | 0 | 0 | 100.0 | 100.0 | 100.0 | — |
| qwen2.5:7b | A | T1 | 90 | 0 | 0.0 | 3.27 | 81.1 | 81.1 | 0 | 0 | 100.0 | 96.2 | 81.1 | — |
| qwen2.5:7b | A | T2 | 90 | 3 | 3.3 | 8.39 | 84.4 | 81.1 | 2 | 1 | 88.2 | 94.2 | 73.3 | — |
| qwen2.5:7b | A | T3 | 90 | 12 | 13.3 | 20.71 | 61.1 | 47.8 | 8 | 4 | 41.8 | 70.9 | 12.2 | — |
| qwen2.5:7b | A | T4 | 90 | 0 | 0.0 | 3.27 | 94.4 | 94.4 | 0 | 0 | 97.6 | 98.4 | 92.2 | — |
| qwen2.5:7b | A | T5 | 90 | 6 | 6.7 | 12.73 | 6.7 | — | 0 | 0 | — | 98.0 | 90.0 | 93.3 |
| qwen2.5:7b | A | T6 | 90 | 88 | 97.8 | 99.60 | 97.8 | — | 0 | 0 | — | 79.6 | 0.0 | 0.0 |
| qwen2.5:7b | A | T7 | 90 | 5 | 5.6 | 11.33 | 80.0 | 74.4 | 3 | 2 | 86.1 | 92.7 | 67.8 | — |

## Criterio de uso (§8): error silencioso con cota superior al 95 % ≤ 2 %

Utilizables sin revisión en este banco: ninguna combinación.

## Motivos de escalado y tipos de fallo de extracción

| modelo | cond | motivo de escalado | textos | n |
|---|---|---|---|---|
| qwen2.5:7b | A | contradictorio | completo | 1 |
| qwen2.5:7b | A | falta | T5/T6 | 86 |
| qwen2.5:7b | A | falta | completo | 83 |
| qwen2.5:7b | A | ilegible | completo | 5 |

| modelo | cond | fallo de campo | n |
|---|---|---|---|
| qwen2.5:7b | A | conversión o lectura errónea | 89 |
| qwen2.5:7b | A | elige un valor en contradicción | 90 |
| qwen2.5:7b | A | formato | 6 |
| qwen2.5:7b | A | inventado (dato ausente) | 6 |
| qwen2.5:7b | A | omitido o abstención indebida | 95 |
| qwen2.5:7b | A | valor antiguo | 8 |
| qwen2.5:7b | A | valor de un distractor | 21 |

## Exploratorias

H3/H4, error silencioso de A por tipo: T0 0.0 % · T1 0.0 % · T2 3.3 % · T3 13.3 % · T4 0.0 % · T5 6.7 % · T6 97.8 % · T7 5.6 %
H5, error silencioso C — % frente a A 15.8 %; escalado innecesario C — % frente a A 16.5 %.
H6, qwen2.5:7b: campos erróneos en A 8.8 %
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

- qwen2.5:7b, T5: decide 52/90; de ellas, erróneas respecto del valor oculto: 1.

### Sensibilidad al umbral (condición A, todos los tipos)

- Umbral 30: error silencioso 15.4 %.
- Umbral 50: error silencioso 15.8 %.
- Umbral 70: error silencioso 15.6 %.

## Tiempo y tokens por petición

- qwen2.5:7b A: 2.9 s, 43 tokens (720 peticiones)
