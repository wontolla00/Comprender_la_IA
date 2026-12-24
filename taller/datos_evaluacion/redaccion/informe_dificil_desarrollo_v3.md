# Informe de la prueba de textos difíciles (desarrollo)

720 respuestas; descartadas por prompt distinto del actual: 1440.

## H1 (confirmatoria) y H2 (descriptiva), umbral 50

H1: sin datos.
H2: sin datos.

## Métricas por modelo, condición y tipo (umbral 50; E suma las 3 sesiones)

| modelo | cond | tipo | n | error silencioso | % | cota 95 % | cobertura % | decisión correcta % | FP | FN | valor exacto % | campos ok % | 5/5 % | abstención correcta % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen2.5:7b | A | T0 | 90 | 0 | 0.0 | 3.27 | 100.0 | 100.0 | 0 | 0 | 100.0 | 100.0 | 100.0 | — |
| qwen2.5:7b | A | T1 | 90 | 0 | 0.0 | 3.27 | 83.3 | 83.3 | 0 | 0 | 100.0 | 96.7 | 83.3 | — |
| qwen2.5:7b | A | T2 | 90 | 4 | 4.4 | 9.88 | 67.8 | 63.3 | 4 | 0 | 86.9 | 89.3 | 58.9 | — |
| qwen2.5:7b | A | T3 | 90 | 8 | 8.9 | 15.47 | 53.3 | 44.4 | 6 | 2 | 50.0 | 71.1 | 20.0 | — |
| qwen2.5:7b | A | T4 | 90 | 1 | 1.1 | 5.16 | 93.3 | 92.2 | 0 | 1 | 96.4 | 97.8 | 88.9 | — |
| qwen2.5:7b | A | T5 | 90 | 6 | 6.7 | 12.73 | 6.7 | — | 0 | 0 | — | 98.0 | 90.0 | 93.3 |
| qwen2.5:7b | A | T6 | 90 | 87 | 96.7 | 99.09 | 96.7 | — | 0 | 0 | — | 79.6 | 0.0 | 0.0 |
| qwen2.5:7b | A | T7 | 90 | 4 | 4.4 | 9.88 | 72.2 | 67.8 | 3 | 1 | 83.1 | 90.9 | 57.8 | — |

## Criterio de uso (§8): error silencioso con cota superior al 95 % ≤ 2 %

Utilizables sin revisión en este banco: ninguna combinación.

## Motivos de escalado y tipos de fallo de extracción

| modelo | cond | motivo de escalado | textos | n |
|---|---|---|---|---|
| qwen2.5:7b | A | contradictorio | completo | 5 |
| qwen2.5:7b | A | falta | T5/T6 | 87 |
| qwen2.5:7b | A | falta | completo | 104 |
| qwen2.5:7b | A | ilegible | completo | 8 |

| modelo | cond | fallo de campo | n |
|---|---|---|---|
| qwen2.5:7b | A | conversión o lectura errónea | 78 |
| qwen2.5:7b | A | elige un valor en contradicción | 89 |
| qwen2.5:7b | A | formato | 9 |
| qwen2.5:7b | A | inventado (dato ausente) | 6 |
| qwen2.5:7b | A | marca equivocada | 1 |
| qwen2.5:7b | A | omitido o abstención indebida | 123 |
| qwen2.5:7b | A | valor antiguo | 10 |
| qwen2.5:7b | A | valor de un distractor | 29 |

## Exploratorias

H3/H4, error silencioso de A por tipo: T0 0.0 % · T1 0.0 % · T2 4.4 % · T3 8.9 % · T4 1.1 % · T5 6.7 % · T6 96.7 % · T7 4.4 %
H5, error silencioso C — % frente a A 15.3 %; escalado innecesario C — % frente a A 21.7 %.
H6, qwen2.5:7b: campos erróneos en A 9.6 %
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

- Umbral 30: error silencioso 15.0 %.
- Umbral 50: error silencioso 15.3 %.
- Umbral 70: error silencioso 14.9 %.

## Tiempo y tokens por petición

- qwen2.5:7b A: 21.1 s, 42 tokens (720 peticiones)
