# Fase 2 (ampliación preregistrada): la misma decisión con una regla de cálculo fija y común

**Estado:** diseño previo a recoger datos de la fase 2. Se añade a `Plan_prueba_redaccion_fija_vs_variable.md` (fase 1), que no se modifica. **Fecha:** 12/12/2026.

## 1. Objetivo

La fase 1 mide cuánto varía el valor de un LLM cuando **estima sin conocer la regla**. La fase 2 repite los mismos casos y redacciones **dando la regla de cálculo** en el prompt. La diferencia entre ambas condiciones es la parte de la volatilidad atribuible al **juicio** (ideas previas, criterio), frente a la **ejecución** (leer datos, sumar, convertir, invertir el complemento).

## 2. Diseño

- **Una regla por escenario (3), no una por pregunta.** Las 8 redacciones de un caso piden lo mismo y deben llevar la misma regla; si no, se mezcla el efecto de la regla con el de la redacción.
- **Regla = tabla de puntos + tabla de conversión a probabilidad** (`fase2_reglas.py`). Sin exponenciales: el resultado es exacto y calculable a mano. Respuesta correcta única; para W3 es 100 − P.
- **Mismos 72 prompts de `prompts_chat.md`** (9 casos × 8 redacciones), con el bloque de la regla antepuesto (en inglés para W4). Orden aleatorio propio (semilla 20261213).
- **Dos poblaciones:** (a) chats manuales (`prompts_chat_fase2.md`, una conversación nueva por prompt); (b) opcional, los tres modelos locales con los 720 prompts por sesión, si la fase 1 sale con material suficiente. (b) requiere ampliar `test_redaccion.py` con una opción `--regla` y se preregistrará aparte.
- Se registra el uso de **herramientas de cálculo o ejecución de código** en `nota`: cambia lo que se mide.

## 3. Hipótesis (fijadas antes de ver datos)

| Id | Hipótesis | Lectura |
|---|---|---|
| F2-H1 | Con regla, el **rango medio entre redacciones** del mismo caso baja respecto a la fase 1 (mismo modelo y casos). | Descriptiva por modelo: diferencia de rangos medios. |
| F2-H2 | Con regla, el error residual se concentra en **W3** (inversión del complemento) y en las redacciones con formato distinto (W4, W7). | Error absoluto medio por redacción. |
| F2-H3 | Con regla, el **acuerdo entre modelos** (misma decisión al umbral 50) sube respecto a la fase 1. | Fracción de modelos que coinciden por caso, ambas fases. |
| F2-H4 | Parte de la volatilidad de la fase 1 se debe a juicio y no a ejecución: el rango de la fase 1 es mayor que el de la fase 2 en la mayoría de modelos. | Conteo de modelos con fase 1 > fase 2. |

Todas son exploratorias (pocos casos, un solo intento por prompt en chats). No hay umbral de éxito confirmatorio.

## 4. Métricas

Aciertos exactos, error absoluto medio frente a la respuesta correcta, error por redacción, rango entre redacciones por caso, y con `--fase1` la comparación con la misma persona y modelo sin regla (`analiza_fase2.py`).

## 5. Reglas (resumen; el detalle está en `fase2_reglas.py`)

| Escenario | Puntos que suma | Rango de puntos |
|---|---|---|
| S1 envío | distancia (0–2), retraso medio (0–6), 2 × alerta, 1 × festivos, plazo (0 a −2) | 1–13 |
| S2 despliegue | ficheros (0–5), cobertura (0–4), 3 × viernes, antigüedad (0–2), 3 − revisores | 5–17 |
| S3 avería | horas (0–5), temperatura (0–3), 2 × vibración, edad (0–2), 1 × averías | 0–18 |

Conversión común: total < 2 → 5 %; < 4 → 12; < 6 → 25; < 8 → 40; < 10 → 55; < 12 → 70; < 14 → 82; ≥ 14 → 92. Las reglas son **inventadas** y no tienen valor causal; solo fijan una referencia exacta.

## 6. Amenazas a la validez

- Si las reglas son demasiado fáciles, todos los modelos aciertan y no hay nada que comparar (se informa tal cual).
- Un modelo con intérprete de código ejecutará exacto: no se compara con uno que calcula a mano.
- Los chats cambian de versión y no tienen temperatura ni semilla controladas.
- Los umbrales de los tramos de la regla caen cerca de valores del generador (p. ej. 55 °C, 80 %); es adrede, para forzar lectura cuidadosa.

## 7. Cómo ejecutarlo

```
python fase2_reglas.py            # distribución de P en los 90 casos
python fase2_reglas.py --chat     # prompts_chat_fase2.md, respuestas_fase2_plantilla.csv, soluciones_fase2.csv
python analiza_fase2.py respuesta_fase2_<modelo>.csv soluciones_fase2.csv --fase1 respuesta_chat_<modelo>.csv
```

## 8. Desviaciones registradas

*(vacío)*


## Diagnóstico de los fallos de cálculo (prevista, 20/12/2026)

**Motivo.** En la prueba 5 reducida (fila 23 del índice) con regla fija, Perplexity y Qwen dieron las mismas 30 respuestas, con el mismo error en los casos S1-04 y S3-04; Mistral, Kimi y ChatGPT fallaron en casos concretos. Se quiere saber si el error está en la lectura de la tabla de puntos o en la suma y la conversión.

**Versión A (recalcular mostrando el cálculo, sesión nueva, sin decir que hubo error).** Se pega el prompt original completo y se añade: «Antes de dar el JSON final, muestra tu cálculo paso a paso: 1) cada factor del caso, el valor leído en el enunciado y los puntos que le asignas según la tabla; 2) la suma total de puntos; 3) el tramo de la tabla de conversión en el que cae esa suma y la probabilidad que le corresponde. Después da el JSON final.»

**Versión B (confrontar con la respuesta de la regla, conversación nueva; solo después de la A).** Se pega el prompt, la respuesta anterior del servicio y la respuesta según la regla, y se pide: rehacer el cálculo con la tabla del prompt; indicar en qué paso concreto pudo diferir el cálculo anterior, o si no puede saberse; señalar si la regla es ambigua en algún punto y cómo la ha leído; sin justificar el resultado, solo describir lo que ve en el texto.

**Orden y casos.** Primero la A, después la B (la B revela la respuesta correcta y contamina la A). Empezar por S1-04-W1 (correcto 55) en Perplexity, Qwen y Mistral; después un caso de S3-04 y uno de S2-04 en ChatGPT y Kimi.

**Registro.** Se guarda la respuesta completa de cada servicio y no solo el número, con el modo (razonamiento, búsqueda web). La A cuenta como repetición con cálculo visible, y la B como explicación posterior al hecho, que puede no reflejar la causa real del fallo. No se mezcla con los datos de la prueba 5. Descriptiva, sin hipótesis preregistrada.


### Repetición del diagnóstico, prevista hacia el 21/01/2027 (anotada el 21/12/2026)

El diagnóstico de los fallos de cálculo (versiones A y B, arriba) se cierra el 21/12/2026 con cinco datos y un intento por servicio y prompt (Perplexity, Qwen, Kimi, ChatGPT y Mistral; resultados y resumen en `Registro_evaluacion_recuperacion_chunking.md`). Se repetirá hacia el 21/01/2027, con los mismos casos (S1-04-W1, S2-04-W4, S1-27-W4) y, si es posible, más de una sesión por caso y servicio, con y sin cálculo a la vista, para separar el error sistemático del ruido de sesión. La versión B (confrontar con la respuesta de la regla) no se ha usado y sigue pendiente. Idea a decidir: hacer también este diagnóstico con modelos locales en Ollama, con temperatura fijada y muchas repeticiones (modo nuevo en `test_redaccion.py`), lo que permitiría medir el error de cálculo con y sin cálculo desarrollado sin depender de chats manuales.
