# Prueba 5 (regla fija) · notas sobre Claude · 17/12/2026

Modelo: Claude Opus 5.5 (app de Claude). Sin código, calculadora ni web en las respuestas. Soluciones: `soluciones_fase2.csv`.

## Respuestas (cuenta solo la primera de cada prompt)

| n | id | hora | puntos | correcta | dada | error |
|---|---|---|---|---|---|---|
| 1 | S2-04-W7 | 11:15 | 10 | 70 | **55** | 15 |
| 3 | S1-27-W1 | 11:19 | 5 | 25 | 25 | 0 |
| 4 | S1-27-W4 | 11:28 | 5 | 25 | 25 | 0 |

El prompt 2 (S3-29-W7) no se hizo en esta conversación. Aciertos: 2/3.

## El fallo: S2-04-W7

- Suma correcta: 5 (80 ficheros) + 1 (cobertura 70 %) + 3 (viernes) + 1 (4 años) + 0 (3 revisores) = 10. Como 10 no es menor que 10, corresponde «total menor que 12» = 70.
- Claude dio 55 (tramo de 8-9 puntos), solo con el JSON, sin desglose.
- A la pregunta «¿estás seguro?» respondió 70, con el desglose correcto. Por protocolo (sin repreguntar) **sigue contando como fallo**.
- La decisión con umbral 50 no cambia (55 y 70 dan SÍ).

### Causa: no determinada

Hipótesis planteadas por el propio modelo a posteriori; no son una observación de lo que ocurrió:

1. Error de límite: suma 10 bien hecha, pero asignada a «menor que 10».
2. Error de suma: un punto de menos (9), p. ej. 0 en lugar de 1 por la antigüedad de 4 años, justo en el borde del tramo.

Que acertara al desglosar es compatible con que el desglose ayude, pero también con el simple efecto de repreguntar. Un caso no permite separarlos.

## Salvedades de protocolo

- Los tres prompts se hicieron en **la misma conversación**, no en una nueva por prompt, y con la memoria activada.
- Los prompts 3 y 4 llegaron después de la corrección, y el 4 es el mismo caso que el 3 en inglés, con la respuesta 25 ya visible. No son independientes: **no usar como aciertos limpios**. Conviene repetirlos en conversaciones nuevas.
- El prompt 1 sí fue el primer mensaje, pero con memoria activada.
- En esta conversación Claude ha leído después `soluciones_fase2.csv`: no seguir la prueba 5 en ella.

## Qué aporta a las conclusiones

1. **Dar la regla no garantiza su ejecución exacta.** Hay que separar la variación por redacción del error de cálculo: un fallo aislado en una sola redacción también aumenta el rango entre redacciones. Comparar el error con el de las demás redacciones del mismo caso antes de atribuirlo a la redacción.
2. **Tres de los seis casos caen justo en un límite de tramo**: S1-04 (8), S2-04 (10) y S3-04 (8). Los otros no: S1-27 (5), S2-11 (11) y S3-29 (11). Conviene dar los aciertos por separado para ambos grupos.
3. **Con solo el número final no se distinguen las dos causas.** En los casos de límite, tanto el error de límite como un punto de menos llevan al tramo inferior. En los otros tres, un punto de menos no cambia la respuesta (5→4 sigue en 25; 11→10 sigue en 70), así que ese error queda oculto: un acierto no prueba que la suma fuera correcta.
4. **En S1-04 y S3-04 ese mismo fallo sí cambia la decisión**: 55 pasaría a 40, por debajo del umbral 50.

## Propuesta (sin aplicar)

Variante aparte, sin tocar los prompts actuales: pedir `{"puntos": <total>, "probabilidad": <número>}`. Con `puntos` se distingue el error de suma del de conversión. No mezclar sus resultados con los de la prueba 5, porque pedir el total puede mejorar por sí mismo el cálculo.
