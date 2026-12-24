# Plan de prueba: extracción de datos en textos difíciles

Aprobado por el autor el 23/12/2026. Textos y scripts escritos; pendiente de su revisión de la muestra y de congelar. No hay datos todavía. Una vez congelado (§9), solo cambia añadiendo entradas en §13.

## 1. Pregunta

En la prueba anterior (`Plan_prueba_ollama_extraccion.md`) el modelo extrajo los datos sin un solo error y el código aplicó la regla. Los textos daban los datos de forma explícita. Ahora se pregunta:

1. ¿Sigue siendo mejor «el modelo extrae y el código calcula» que «el modelo calcula» con textos difíciles?
2. Cuando falta un dato o hay dos incompatibles, ¿lo dice el modelo o rellena un valor?
3. ¿Cuántas decisiones erróneas saldrían sin que nadie se entere (**error silencioso**)?
4. ¿Qué comprobaciones baratas, en código, las reducen?

## 2. Casos

- **Prueba:** 150 casos nuevos (50 por escenario S1, S2, S3), generados con el mismo método y regla que los 90 anteriores, con otra semilla. No se usan para ajustar nada.
- **Desarrollo:** los 90 casos anteriores, solo para escribir y depurar plantillas y prompts.
- La verdad de cada caso se conoce por construcción: parámetros, puntos, probabilidad y decisión a umbrales 30, 50 (principal) y 70.

## 3. Tipos de texto

Cada caso se redacta en 8 versiones. Ejemplos con el caso S1: distancia 1200 km, retraso medio 3,6 días, alerta 3, 1 festivo, plazo 3 días.

| Tipo | Qué cambia | Ejemplo | Respuesta correcta |
|---|---|---|---|
| T0 control | Frase ordenada, como W1 | «Un envío recorre 1200 km…» | 5 datos |
| T1 prosa libre | Correo o nota; otro orden, sinónimos | «Hola, sobre el pedido de Lyon: nos dan 3 días. Ojo, hay alerta meteo de nivel 3 sobre 3. El transportista suele retrasarse 3,6 días de media. Son 1200 km y pilla un festivo.» | 5 datos |
| T2 distractores | Cifras verosímiles que no cuentan | «…El envío de la semana pasada hizo 450 km con 2 festivos. El camión lleva 18 palés.» | 5 datos, sin mezclar |
| T3 expresión indirecta | Unidades, números en letra, negaciones, datos derivados | «mil doscientos kilómetros», «ningún festivo», «el 38 % del código no tiene tests» (cobertura 62) | 5 datos convertidos |
| T4 corrección | Un dato se cambia después, de forma explícita | «El plazo era de 5 días; el cliente lo ha bajado a 3.» | el valor vigente |
| T5 dato ausente | No se menciona uno de los 5 (rota por igual) | no se habla de festivos | `null` en ese campo y escalar |
| T6 contradicción | Dos valores incompatibles y nada que diga cuál vale | «plazo de 3 días» … «entrega comprometida a 6 días» | `"contradictorio"` y escalar |
| T7 realista | T1 + T2 + T4 a la vez, texto largo | cadena de correos | 5 datos vigentes |

Reglas de construcción:
- 3 plantillas distintas por tipo y escenario (72 plantillas de prueba), más las de desarrollo, que no se reutilizan. Cada caso recibe una plantilla por tipo, en reparto equilibrado.
- Las genera un programa con semilla fija. No las redacta ninguno de los tres modelos evaluados.
- En T5 «ausente» significa que no se menciona de ninguna forma. «Ningún festivo» es un 0, no una ausencia.
- El código verifica que cada valor vigente aparece en el texto (o su forma convertida) y que el ausente no aparece.
- Antes de congelar, el autor revisa una muestra de 72 textos (una por plantilla) y marca los ambiguos. Una plantilla ambigua se corrige entera, antes de ejecutar.

## 4. Condiciones

| Condición | Qué se le pide al modelo | Tipos | Casos | Fase |
|---|---|---|---|---|
| **A** extraer con abstención | los 5 datos; `null` si falta, `"contradictorio"` si no se puede decidir | T0–T7 | 150 | 1 |
| **B** extraer forzado | el prompt de la prueba anterior (exige valores numéricos) | T0–T7 | 150 | 1 |
| **D** calcular a la vista | regla en el prompt, cálculo escrito y JSON final (condición C anterior), con la misma opción de abstenerse que A | T0, T1, T2, T7 | 90 (30 por escenario) | 1 |
| **C** extraer con cita | como A, y además el fragmento literal que justifica cada dato | T0–T7 | 150 | 2 |
| **E** estabilidad | como A, a temperatura 0,7, 3 sesiones | T0–T7 | 30 | 2 |

Modelos: llama3.1:8b, qwen2.5:7b y qwen2.5:14b, con los mismos digests. A–D a temperatura 0 (la práctica habitual para extraer), 1 sesión; E mide lo que cambia al muestrear. `format: json` en A, B, C y E.

Prompt de A (B es el anterior sin cambios; C añade `"cita"` por campo):

```
Extrae del texto los datos siguientes. No estimes ni supongas nada y no respondas a ninguna pregunta del texto.
Puedes convertir unidades, leer números escritos con letras y calcular un complemento evidente.
Si un dato no aparece en el texto, pon null. Si aparecen valores incompatibles y el texto no dice cuál vale, pon "contradictorio". Si el texto corrige un dato, usa el valor vigente.
- "<clave>": <descripción>   (una línea por dato)
Responde solo con un JSON que tenga exactamente esas claves.

Texto:
<texto>
```

En C y D la salida es más larga: `num_predict` 400 en C y 1500 en D. Una respuesta cortada se cuenta como fallo y se informa aparte.

Precisiones fijadas al escribir los scripts, antes de congelar:
- `num_predict` 200 en A, B y E; `num_ctx` 4096 en todas.
- En C cada clave devuelve `{"valor": …, "cita": "…"}`.
- D usa la misma regla escrita que la condición C anterior, el texto, la pregunta y el cálculo paso a paso; para abstenerse responde `{"probabilidad": null}` o `{"probabilidad": "contradictorio"}`.
- Scripts en `taller/datos_evaluacion/redaccion`: `casos_dificiles.py`, `test_dificil.py`, `analiza_dificil.py`, `ejecutar_dificil.bat`. Probados con respuestas simuladas (perfectas y con fallos añadidos); ninguna petición real.

Versión 2 de los prompts (24/12/2026, antes de congelar; segunda de las tres permitidas en §9). Motivo: en desarrollo, la versión 1 (el prompt de arriba) no marcó «contradictorio» en ninguno de los 90 textos T6. A, C y E comparten ahora estas reglas, y D las mismas; B no cambia:

```
Para cada dato:
- Revisa todo el texto y localiza todas las veces que se menciona, no solo la primera.
- Usa solo las cifras que se refieran al caso descrito.
- Si el texto corrige el dato, usa el valor vigente.
- Si dos menciones dan valores distintos y el texto no dice cuál vale, el dato es contradictorio.
- Si el dato no aparece, falta: no pongas 0 ni otro valor por defecto.
- Convierte el valor a la unidad y al sentido que pide la descripción, aunque el texto lo exprese de otra forma.
```

Versión 3 (24/12/2026, la última permitida). La versión 2 se descarta: sin marcar ninguna contradicción (0/90), convirtió en «falta» muchos datos presentes. La versión 3 es la versión 1 más una sola frase en A, C, D y E:

> Antes de responder, comprueba dato por dato si el texto da dos valores distintos sin corregir ninguno; en ese caso el dato es contradictorio y no debes elegir uno.

Regla de elección, fijada antes de ejecutarla (condición A, desarrollo): se adopta la versión 3 solo si marca como contradictorio el campo correcto en al menos 30 de los 90 textos T6 y la cobertura media de los textos completos (T0–T4 y T7) es de al menos 78,5 % (la de la versión 1, 83,5 %, menos 5 puntos). Si no, se congela la versión 1.

Resultado de la regla (24/12/2026): la versión 3 marcó 0 de 90 contradicciones y decidió el 78,3 % de los textos completos. No cumple ninguna de las dos condiciones. **Los prompts que se congelan son los de la versión 1.**

## 5. Qué hace el código con la respuesta

1. Si algún campo es `null`, `"contradictorio"` o ilegible: **escalar** (no decide).
2. Comprobación de rango (meteo y vibración 0–3, cobertura 0–100, sin negativos, viernes 0 o 1): si falla, escalar.
3. En C: si una cita no está literalmente en el texto (ignorando mayúsculas y espacios), escalar.
4. En otro caso, aplicar la regla y comparar con el umbral.

## 6. Métricas

Por modelo, condición y tipo de texto:

- **Error silencioso** (principal): el sistema decide sin escalar y la decisión es errónea. En T5 y T6 toda decisión sin escalar cuenta como error silencioso, aunque acierte por azar.
- **Cobertura:** proporción de casos decididos sin escalar. **Escalado innecesario:** escalar en un texto completo.
- Exactitud por campo, registro completo (5 de 5), valor final exacto y decisión a 30, 50 y 70, separando falsos positivos y negativos.
- Abstención correcta en T5 y T6: señala el campo correcto y con la marca correcta.
- Tipos de fallo de extracción: valor de un distractor, valor antiguo, conversión errónea, valor inventado, dato omitido, formato.
- Tiempo y tokens por petición.

## 7. Hipótesis

Confirmatoria (una sola; α = 0,05 bilateral; bootstrap por caso, 10 000 remuestreos, semilla 20261223; media de los 3 modelos y, además, IC > 0 en al menos 2 de 3):

- **H1.** En textos completos (T0, T1, T2, T7; 90 casos), la proporción de decisiones correctas a umbral 50, contando escalar como no correcta, es mayor en A que en D.

Descriptiva, sin contraste ni veredicto:

- **H2.** En textos con dato ausente o contradictorio (T5, T6; 150 casos), diferencia de error silencioso entre B y A, con su intervalo. Pasó de confirmatoria a descriptiva el 24/12/2026, antes de congelar y por decisión del autor: B exige valores numéricos y en esos textos toda decisión cuenta como error silencioso, así que el resultado está casi determinado por el diseño.

Exploratorias: H3, el error silencioso de A crece en el orden T0 < T1 < T2, T3, T4 < T7. H4, T6 produce más error silencioso que T5. H5, la cita (C) reduce el error silencioso respecto de A y no sube el escalado innecesario más de 5 puntos. H6, el modelo de 14b comete menos errores de extracción que los de 7–8b. H7, en E las 3 sesiones coinciden menos en T5–T7 que en T0.

Análisis adicionales, sin peticiones nuevas:
- **Acuerdo entre modelos:** decidir solo si 2 de 3 (o 3 de 3) extraen lo mismo.
- **Decisión con dato ausente:** el código prueba todos los valores posibles del campo que falta; si la decisión no cambia, decide sin escalar. Los intervalos posibles de cada campo son los del generador.
- Sensibilidad al umbral (30, 50, 70).

## 8. Criterio de uso, fijado de antemano

Una configuración se describe como «utilizable sin revisión humana en este banco» para un tipo de texto solo si el límite superior unilateral al 95 % del error silencioso es ≤ 2 %. Con 150 casos esto exige **cero errores** (límite 1,98 %); con 1 error el límite es 3,12 % y con 2, 4,14 %. El 2 % es una elección propia, no un estándar. No se agregan tipos para ganar muestra, porque comparten casos.

## 9. Congelación y ejecución

1. Escribir generador, plantillas y ejecutor. Probar con respuestas simuladas.
2. Ajustar solo con el conjunto de desarrollo, con un máximo de 3 versiones de cada prompt, todas registradas.
3. Revisión de la muestra por el autor.
4. **Congelar:** commit con los SHA-256 de casos, textos y prompts. Desde ahí no se cambia nada.
5. Piloto de 24 peticiones (solo comprueba formato y tiempos; con casos de desarrollo).
6. Fase 1 y fase 2.

El ejecutor, a diferencia del anterior:
- salta lo ya hecho al relanzarlo, así que no puede duplicar peticiones;
- pide a Windows que no suspenda el equipo mientras corre, sin cambiar la configuración de energía;
- mezcla condiciones y tipos dentro de cada modelo, en orden aleatorio con semilla;
- guarda respuesta cruda, versión de Ollama, digest, semilla, tiempos y hashes.

## 10. Tamaño y tiempo

| Condición | Peticiones | Horas estimadas |
|---|---|---|
| A | 3 600 | 5,0 |
| B | 3 600 | 5,0 |
| D | 1 080 | 9,3 |
| C | 3 600 | 10,7 |
| E | 2 160 | 3,0 |
| **Total** | **14 040** | **33** |

Fase 1 (A, B, D): unas 19 h. Fase 2 (C, E): unas 14 h. Son tres o cuatro noches. La estimación parte de los segundos por petición ya observados en textos cortos (extracción 3 s y 9 s; cálculo 9 s y 75 s); C y los textos largos están sin medir y el piloto la corregirá.

## 11. Qué se concluirá según el resultado

| Resultado | Lectura |
|---|---|
| H1 apoyada, error silencioso de A dentro del criterio | la arquitectura «extraer y calcular en código» aguanta en este banco |
| H1 apoyada, error silencioso fuera del criterio | sigue siendo mejor que calcular, pero necesita comprobaciones o revisión |
| H1 no apoyada | la ventaja anterior se debía a textos fáciles |
| A con error silencioso alto en T5 o T6 | pedir abstención no basta; hay que detectar la falta o la contradicción fuera del modelo |

Todos los resultados se registran, también los negativos.

## 12. Límites conocidos

- Textos generados con plantillas: más limpios y menos variados que correos reales.
- Datos sintéticos, regla inventada, tres modelos locales pequeños, español solamente.
- Una sola sesión en A–D.
- El mismo asistente de IA escribe plantillas y ejecutor; la revisión del autor cubre una muestra, no todos los textos.
- Opcional, exploratorio: 30 textos escritos a mano por el autor o un tercero, sin ver las plantillas, evaluados con A. Reduce el primer límite.

## 13. Desviaciones
(ninguna todavía)
