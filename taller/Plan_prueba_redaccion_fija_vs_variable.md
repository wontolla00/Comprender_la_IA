# Plan de prueba preregistrado: ¿fijar la redacción de la pregunta aumenta la consistencia de una decisión por umbral?

**Estado:** plan para congelar antes de recoger datos (se comitea antes de la primera tanda; los cambios posteriores se anotan como desviaciones).
**Fecha del plan:** 12/12/2026 · **Autor:** David · **Scripts:** `taller/datos_evaluacion/redaccion/`
**Origen:** la medición piloto de 12/12/2026 (`Registro_evaluacion_recuperacion_chunking.md`, «Estabilidad de una decisión agéntica…»; recuadro de §4.3 del manual, v219).

## 1. Qué se quiere saber y qué NO

**Afirmación a poner a prueba.** «En un sistema agéntico que decide comparando con un umbral un valor que da un LLM, usar siempre la misma redacción de la pregunta da decisiones más consistentes que dejar que la redacción varíe.»

La medición piloto la apoya en un solo modelo, con 12 casos sin valor de referencia y 9 sesiones en una hora. Este plan la somete a una prueba más dura: tres modelos de dos familias, tres escenarios, valor de referencia conocido, ocho redacciones con control de equivalencia, tres días con reinicio del servidor, dos formas de medir el valor y análisis fijado de antemano.

**Qué NO se pretende.**
- Reproducir ni evaluar la tesis del artículo de He y Thinking Machines Lab (invarianza al lote). Esta prueba no la toca.
- Medir el no determinismo de ejecución en sentido estricto: aquí lo que se mide es la **consistencia de una decisión** ante la sesión y la redacción.
- Concluir nada sobre APIs en la nube (el lote y la versión del servidor no se controlan allí y no se miden aquí).

## 2. Hipótesis y reglas de lectura (fijadas antes de ver los datos)

| Id | Hipótesis | Tipo | Regla |
|---|---|---|---|
| **H1** | El **acuerdo** entre dos consultas independientes de un mismo caso es mayor con redacción **fija** que con redacción **variable** (umbral 50, modo `prob`). | **Primaria** | Apoyada si el IC95 de la diferencia (fija − variable) del agregado de modelos es > 0 **y** lo es en al menos 2 de los 3 modelos. Si no, «no apoyada con estos datos». |
| H2 | El valor se mueve más entre redacciones que entre sesiones: cociente SD(redacciones)/SD(sesiones) con IC95 inferior > 1. | Secundaria | Se informa por modelo y escenario; no decide H1. |
| H3 | El efecto crece con el tipo de cambio: triviales < estilo < polaridad e idioma. | Exploratoria | Descriptiva (diferencia absoluta media respecto a W1). |
| H4 | Las redacciones difieren en exactitud (Brier, sesgo, AUROC frente al valor de referencia): una redacción fija puede ser consistente y estar sesgada. | Exploratoria | Descriptiva; se informa la fija elegida **por validación** (§5). |
| H5 | La **banda de escalado** y el **acuerdo de 3 redacciones** reducen el desacuerdo a costa de escalar casos. | Exploratoria | Curva escalado–acuerdo–exactitud; sin umbral de éxito. |
| H6 | Entre días (con reinicio del servidor) no hay deriva sistemática. | Exploratoria | Diferencia media y tasa de decisiones distintas por pares de días. |
| H7 | **Dependencia de la plantilla:** en una proporción apreciable de casos, la decisión depende de qué redacción se haya fijado (umbral 50, todas las redacciones, valor medio entre sesiones). *Añadida el 13/12/2026, antes de D1.* | Secundaria | Se informa la proporción de casos dependientes y el desacuerdo entre dos plantillas al azar, con IC95, por modelo; también solo con base y triviales. No decide H1. |
| H8 | **Promedio frente a fija:** promediar las redacciones se acerca más a p que la redacción fija validada. *Añadida el 13/12/2026, antes de D1.* | Secundaria | Diferencia de ECM frente a p (fija − promedio) por caso en la mitad B, con IC95; > 0 favorece el promedio. No decide H1. |

Solo H1 es confirmatoria. Todo lo demás es exploratorio y se etiqueta así en cualquier texto que lo cite. No hay corrección por comparaciones múltiples porque hay una sola confirmatoria.

**Qué se escribirá según el resultado** (decidido ahora):
- H1 apoyada → se mantiene la recomendación de §4.3 (redacción fija) y se actualiza el recuadro con las cifras de este plan.
- H1 no apoyada o heterogénea (apoyada en 1 de 3 modelos) → el recuadro se matiza («depende del modelo») y se retira la afirmación general.
- En ambos casos se publican también las exploratorias, incluidas las que no salgan.

## 3. Diseño

**Unidad de análisis:** el **caso** (un conjunto de parámetros de un escenario). Los intervalos se obtienen por bootstrap sobre casos.

| Factor | Niveles | Detalle |
|---|---|---|
| Modelo | 3 | `llama3.1:8b`, `qwen2.5:7b`, `qwen2.5:14b` (dos familias; el 14B usa parte de CPU con una GPU de 8 GB). Sustituto si uno falla el piloto: `nemotron-3.5-bolt:e4b`. |
| Escenario | 3 | S1 retraso de un envío; S2 incidencia tras un despliegue; S3 avería de una máquina. Sin datos personales. |
| Caso | 30 por escenario (90) | Muestreo estratificado por probabilidad verdadera: 5 casos por cada uno de 6 tramos (0–.15, .15–.30, .30–.45, .45–.60, .60–.80, .80–1). Esto garantiza casos cerca de cualquier umbral razonable. |
| Redacción | 8 | W1 base (lista formal ES); **triviales** W5 (campos en orden inverso) y W6 (viñetas y verbos sinónimos); **estilo** W2 (prosa), W7 (telegráfica); **instrucción** W8 (rol y orden de rigor: son dos tratamientos a la vez, no estilo puro); **polaridad** W3 (pregunta complementaria, respuesta invertida); **idioma** W4 (inglés). |
| Sesión | 6 por modelo en `prob` (2 por día), 3 en `sino` (1 por día; solo `qwen2.5:7b` y `qwen2.5:14b` desde el 13/12/2026, ver §11) | Una sesión = modelo descargado de memoria + 720 peticiones en orden aleatorio distinto (3 escenarios × 30 casos × 8 redacciones). |
| Día | 3 (D1, D2, D3) | Separados al menos 24 h; el servidor se reinicia al empezar cada día (lo hace `ejecutar_dia.bat`). |
| Modo | 2 | `prob`: el modelo escribe `{"probabilidad": n}`; `sino`: el modelo responde SI/NO y se lee la probabilidad del primer token (logprobs). `prob` es lo que haría un agente normal y es el **primario**; `sino` es el análisis de sensibilidad con valor continuo. |

**Fijo en todas las peticiones:** temperatura 0, semilla 0, `NUM_PARALLEL=1`, mismo servidor y misma máquina, formato JSON forzado en `prob`, una petición a la vez.

**Valor de referencia.** Cada caso se genera con una función logística conocida p = σ(z(parámetros)) que el LLM nunca ve, y un desenlace y ~ Bernoulli(p) con semilla fija. Así se puede medir exactitud (Brier, AUROC, sesgo frente a p) además de consistencia. Es una referencia **sintética**: dice cuánto se acerca el LLM a una regla conocida, no a la realidad.

**Control de equivalencia.** Antes de empezar, el autor revisa (`python escenarios.py --revision`) un caso por escenario con las 8 redacciones y firma la lista del §8. Los tipos permiten atribuir el efecto: si solo las redacciones **triviales** ya mueven el valor, hay sensibilidad pura; si solo lo hacen idioma y polaridad, hay cambio de significado percibido. Se declara de antemano que W3 (polaridad), W4 (idioma) y W8 (instrucción) **no** son equivalentes al milímetro; W8 va en un tipo propio para no confundir el efecto del estilo con el de una instrucción añadida, y se excluye de la política «sin idioma ni polaridad».

**Tamaño.** 720 celdas por sesión; 18 sesiones `prob` (12.960 peticiones) + 6 sesiones `sino` (4.320): **17.280 peticiones** (19.440 antes de quitar `llama3.1:8b` del modo `sino` el 13/12/2026). Precisión esperada (a confirmar con el piloto): si la desviación típica de la diferencia por caso fuera de 0,2, el error típico con 90 casos sería de 0,2/√90 ≈ 0,021 y el IC95 tendría una semianchura de unos 0,04. Es un supuesto, no un resultado.

## 4. Variables y definiciones

- **Decisión:** `d = 1` si valor ≥ umbral. Umbrales: 30, 50, 70; **primario 50**.
- **Acuerdo entre dos consultas independientes** (métrica primaria): probabilidad de que dos llamadas sobre el mismo caso, en **sesiones distintas**, den la misma decisión.
  - Política **fija** con la redacción w: ambas llamadas usan w. Se promedia sobre las 8 posibles redacciones fijas.
  - Política **variable**: cada llamada usa una redacción sorteada de las 8 (puede repetirse). Se calcula **exactamente** con los datos factoriales, sin sorteos.
  - Variantes de variable: solo base y triviales (W1, W5, W6); sin idioma ni polaridad.
- **Componentes de varianza:** SD entre sesiones (misma redacción) y SD entre redacciones (mismo caso, descontado el ruido de sesión), con cociente e IC95 por bootstrap sobre casos. Ambos son desviaciones típicas (comparación homogénea).
- **Exactitud** (cambiada el 13/12/2026, ver §11): **preferente frente a p** — error cuadrático medio (ECM) de v/100 frente a p, sesgo, MAE, correlación de Pearson con p y **acierto de la decisión** (v ≥ umbral frente a 100·p ≥ umbral). Se conservan Brier frente a y (y frente a la tasa base) y AUROC frente a y, como estaban, pero se declaran secundarios por ruidosos.
- **Fija validada:** la redacción se elige por **ECM frente a p** en la mitad A de los casos (índices pares) y se evalúa en la mitad B; evita elegir la «mejor» sobre los mismos datos. Se informa también la elegida por Brier frente a y (criterio original).
- **Dependencia de la plantilla (H7):** con el valor medio de cada redacción entre sesiones, un caso es dependiente si no todas las redacciones dan la misma decisión; desacuerdo entre plantillas = probabilidad de que dos redacciones distintas al azar decidan distinto.
- **Promedio de redacciones (H8):** en cada sesión, valor del caso = media de las redacciones (todas, o solo base y triviales); se compara con la fija validada en ECM y acierto frente a p y en acuerdo entre sesiones.
- **Regla de decisión:** la del plan es v ≥ umbral; se informa además, como sensibilidad, v > umbral y la proporción de valores exactamente iguales al umbral.
- **Mitigaciones:** banda de escalado de ±b puntos alrededor del umbral (b = 0, 5, 10, 20), política fija con banda, y acuerdo de 3 redacciones (se decide solo si las tres coinciden); se informa tasa de escalado, acuerdo y exactitud sobre lo decidido.

## 5. Análisis (lo ejecuta `analiza_redaccion.py`, sin decisiones manuales)

1. Calidad de datos por modelo y modo: peticiones sin valor, sesiones válidas.
2. Componentes de varianza por escenario y total.
3. Acuerdo fija/variable a los tres umbrales con IC95 (bootstrap sobre casos, 2.000 réplicas, semilla 12345).
4. H1: tabla por modelo y agregado, con la regla del §2 aplicada y enunciada en el informe.
4b. Sensibilidad a «>» frente a «≥» y dependencia de la plantilla (H7).
5. Exactitud por redacción (frente a p y frente a y); fija validada; promedio frente a fija (H8).
6. Mitigaciones al umbral primario, con acierto frente a p y la política de promedio con banda.
7. Diferencias entre días.
8. Todo el análisis se repite para el modo `sino`.

**Reglas fijadas:** sesión **válida** = completa (720 celdas) y con ≤ 5 % de peticiones sin valor; las incompletas se excluyen y se listan. Un valor fuera de 0–100 cuenta como sin valor. No se descarta ningún caso ni redacción tras ver datos. Si un modelo tiene más del 5 % de peticiones sin valor en `prob`, se informa aparte y no entra en el agregado de H1 (se sustituye por el modelo de reserva y se declara como desviación).

## 6. Amenazas a la validez y cómo se tratan

| Amenaza | Qué se hace |
|---|---|
| Las redacciones no son equivalentes | Control por tipos (§3), revisión firmada (§8), y análisis «solo base y triviales». |
| La referencia sintética no es la realidad | Se declara; solo se usa para exactitud relativa entre redacciones, nunca para afirmar acierto real. |
| Valores en múltiplos de 5 (modo `prob`) | El modo `sino` da un valor continuo; se compara. |
| Un solo servidor y máquina | Se declara; no se generaliza a APIs en la nube. |
| Sesiones no independientes (mismo proceso, caché) | Descarga del modelo antes de cada sesión, orden aleatorio por sesión, reinicio del servidor cada día; la dependencia que queda se declara. |
| Elegir después lo que mejor sale | Un solo análisis confirmatorio; reglas y modelo de reserva fijados; la fija se elige por validación. |
| Pocos casos en el umbral | Muestreo estratificado por p; resultados por escenario y por umbral. |
| Cambio de versión de Ollama/modelo entre días | Cada registro guarda versión y digest; el análisis los lista; si cambian, se informa. |
| Tasa base desconocida para el modelo | Los prompts no dicen cuál es la frecuencia real del evento (en el generador ronda el 47 %); ante «avería en 30 días» el modelo tira de su idea del mundo real, que es más baja. El sesgo frente a la referencia (H4) no se atribuye por tanto solo al modelo. No afecta a la métrica primaria (acuerdo entre llamadas). No se cambia el texto de los prompts para no alterar el sha firmado. |
| Error en los scripts | Probados con un servidor simulado y datos sintéticos con efectos conocidos; el piloto revisa el flujo real. |

## 7. Ejecución y planificación

**Cálculo de tiempos** (por sesión de 720 peticiones). Medido en el piloto (12–13/12): `qwen2.5:14b` `prob` ≈ 3,7 s por petición → ≈ 44 min por sesión; `qwen2.5:7b` `prob` ≈ 2,3 s → ≈ 28 min; `llama3.1:8b` `prob` ≈ 2,4 s → ≈ 29 min; `qwen2.5:14b` `sino` ≈ 2,8 s → ≈ 34 min. Sin medir: `qwen2.5:7b` `sino`, estimado en ≈ 25 min. Total por día ≈ 4,4 h.

| Bloque | Qué | Duración estimada |
|---|---|---|
| **D0 · preparación** | Revisión de redacciones, congelar el plan (commit) y **piloto** de los 3 modelos | 1–1,5 h (con su atención al principio) |
| **D1** | `ejecutar_dia.bat D1` (2 sesiones `prob` por modelo + 1 `sino` de cada qwen) | ≈ 4,5 h, sin supervisión |
| **D2** | `ejecutar_dia.bat D2` | ≈ 4,5 h |
| **D3** | `ejecutar_dia.bat D3` | ≈ 4,5 h |
| **Análisis** | `analiza_redaccion.py` y registro | 30–45 min |

Total de máquina: **≈ 13–14 h** repartidas en 3 días. Orden recomendado: lanzar cada día por la tarde o noche, con el equipo sin suspensión y conectado a la corriente (si hace falta, `powercfg /change standby-timeout-ac 0` mientras dure la prueba). Calendario de ejemplo si empiezas ya: D0 sábado 12/12 o domingo 13/12; D1 domingo o lunes por la tarde; D2 y D3 en los dos días siguientes; análisis el día siguiente a D3.

**Piloto (D0), un modelo cada vez** (perfil `piloto` = escenario S1, 15 casos × 8 redacciones, 120 peticiones por sesión; escribe en ficheros aparte, que **no** entran en el análisis final):

```
cd C:\Perso\Projects\Trilogia\Obra completa\06_Comprender_la_IA_git\taller\datos_evaluacion\redaccion
python test_redaccion.py --modelo llama3.1:8b  --modo prob --perfil piloto --sesiones 2 --dia P --salida piloto_llama.jsonl
python test_redaccion.py --modelo qwen2.5:7b   --modo prob --perfil piloto --sesiones 2 --dia P --salida piloto_qwen7.jsonl
python test_redaccion.py --modelo qwen2.5:14b  --modo prob --perfil piloto --sesiones 2 --dia P --salida piloto_qwen14.jsonl
python test_redaccion.py --modelo llama3.1:8b  --modo sino --perfil piloto --sesiones 2 --dia P --salida piloto_llama_sino.jsonl
python analiza_redaccion.py piloto_llama.jsonl piloto_qwen7.jsonl piloto_qwen14.jsonl --escenarios escenarios_v1.json --boot 300
```

**Criterios para pasar a D1** (si no se cumplen, se corrige antes de empezar y los datos del piloto se descartan):
- ≤ 2 % de peticiones sin valor por modelo en `prob`.
- Más de 5 valores distintos emitidos por modelo (no responde siempre lo mismo) y ningún valor entre 0 y 1 que parezca una fracción.
- Tiempo por petición medido; con él se recalcula la duración de cada día.
- En `sino`, el servidor devuelve logprobs (si no, se omite el modo y se declara).
- El informe del piloto se ejecuta sin errores.

**Lanzamiento de cada día** (en un `cmd` normal; abre su propia ventana de `ollama serve` minimizada y escribe `logs\Dx.log`):

```
cd C:\Perso\Projects\Trilogia\Obra completa\06_Comprender_la_IA_git\taller\datos_evaluacion\redaccion
ejecutar_dia.bat D1
```

**Durante** (opcional, sin analizar resultados): abrir `logs\D1.log` y mirar, cada hora, que la línea de progreso avanza y que «sin valor» sigue por debajo del 5 %. Si Ollama se cae, volver a lanzar el mismo comando: las sesiones incompletas se excluirán solas y se repiten añadiendo sesiones.

**Después de cada día:** no analizar; solo comprobar que los tres `resultados_redaccion_*_prob.jsonl` y los dos `_sino.jsonl` (qwen) han crecido (≈ 1.440 líneas nuevas por modelo en `prob`, 720 en `sino`).

**Tras D3:**
```
python analiza_redaccion.py resultados_redaccion_*.jsonl --escenarios escenarios_v1.json > analisis_final.txt
```

## 8. Lista de comprobación previa (firmar antes de D1)

- [ ] He leído `python escenarios.py --revision` y, en cada escenario, las 8 redacciones piden **el mismo evento**, con los **mismos datos** y la **misma escala 0–100**.
- [ ] Acepto que W3 (polaridad) es la pregunta complementaria y que su respuesta se invierte (valor = 100 − respuesta).
- [ ] Acepto que W4 (inglés) y W8 (rol y orden de rigor) pueden cambiar el significado percibido y se analizan como tipos aparte.
- [ ] El sha de `escenarios_v1.json` empieza por `5ba35855f6daaacc`.
- [ ] El plan y los scripts están comiteados antes de D1.
- [ ] El equipo no se suspenderá durante las tandas.

## 9. Ficheros

| Fichero | Para qué |
|---|---|
| `escenarios.py` | Genera `escenarios_v1.json` (semilla fija) y el listado de revisión. |
| `escenarios_v1.json` | 90 casos, 8 redacciones, prompts de ambos modos, p verdadera y desenlace; con sha256. |
| `test_redaccion.py` | Ejecutor: una sesión = modelo descargado + 720 peticiones en orden aleatorio; añade al `.jsonl`. |
| `ejecutar_dia.bat` | Reinicia Ollama con `NUM_PARALLEL=1` y lanza el plan de un día. |
| `analiza_redaccion.py` | Análisis preregistrado y regla de H1. |
| `resultados_redaccion_<modelo>_<modo>.jsonl` | Datos crudos (una línea por petición, con versión de Ollama, digest y sha de escenarios). |

## 10. Qué se publica y cómo se registra

- Datos crudos, scripts, `analisis_final.txt` y este plan (con las desviaciones que haya) en el repositorio.
- Entrada en `Registro_evaluacion_recuperacion_chunking.md` e `Indice_pruebas.md` (fila 17), con los malos resultados incluidos.
- Si H1 se confirma o se matiza, se actualiza el recuadro de §4.3 en una versión nueva; el post puede citar el plan como preregistro.

## 11. Desviaciones registradas

- 12/12/2026, antes de recoger datos (revisión del autor de las redacciones): (1) W2 en S1 y S3 recupera las anclas verbales de las escalas ordinales («de 0 = ninguna a 3 = severa», «de 0 = normal a 3 = muy alto»); (2) W3 en S2 pasa a «el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue» (complemento exacto de W1, sin atribuir incidencias a otras causas); (3) W8 se reclasifica de «estilo» a «instrucción» por incluir rol y orden de rigor a la vez. Casos, valores de referencia y desenlaces no cambian (misma semilla); cambia el sha de `escenarios_v1.json` (de `7c5f36e1812fd83b` a `5ba35855f6daaacc`). Además, W2 en S1 repite «en la ruta» junto a la alerta, por literalidad con W1. W8 se mantiene como tratamiento combinado (rol más rigor); separarlo en «solo rol» y «solo rigor» queda como ampliación posible, no incluida (añadiría un 25 % de peticiones).
- 12/12/2026, antes de recoger datos (precisiones, sin cambiar diseño ni sha): (a) el factor **modelo** se analiza como tercer eje junto a sesión y redacción (los tres modelos locales; los chats manuales de `prompts_chat.md` son material cualitativo aparte, fuera del análisis preregistrado); (b) se declara la limitación de la tasa base (§6); (c) el autor prevé usar los resultados, sean cuales sean, en un artículo sobre la volatilidad por modelo en decisiones con umbral en arquitecturas agénticas, citando este plan como preregistro.
- 13/12/2026, después del piloto parcial (D0: `qwen2.5:14b` y `qwen2.5:7b` en `prob`, escenario S1, 15 casos, 2 sesiones; `piloto_qwen14.jsonl`, `piloto_qwen7.jsonl`) y **antes de D1**. Los datos del piloto no entran en el análisis final. Cambios **solo de análisis**; prompts, casos, diseño y sha (`5ba35855f6daaacc`) no cambian:
  1. **Exactitud y fija validada frente a p, no frente a y.** Motivo: con y ~ Bernoulli(p), el Brier y el AUROC frente a y están dominados por el ruido del sorteo; en el piloto la fija elegida por Brier frente a y fue peor que la media de las redacciones en la mitad de evaluación en los dos modelos (14B: W2, 0,466 frente a 0,369; 7B: W4, 0,337 frente a 0,298), aunque la media de las redacciones correlaciona con p (r ≈ 0,79 y 0,59). Se conservan las métricas frente a y como secundarias.
  2. **H7 (dependencia de la plantilla) y H8 (promedio frente a fija), secundarias.** Motivo: el piloto muestra que H1 es casi segura por construcción (temperatura 0: 112/120 y 107/120 celdas idénticas entre sesiones; acuerdo con fija ≈ 0,99–1,00) y salió «APOYADA» ya con 15 casos. H1 y su regla **no se cambian** para no alterar la confirmatoria tras ver datos; H7 y H8 son las que pueden fallar y responden a la pregunta práctica (si la plantilla elegida decide la acción).
  3. **Sensibilidad a la regla de decisión** («>» frente a «≥») y proporción de valores exactamente en el umbral.
  4. **Corrección de un error:** el IC95 de la política variable en el bloque de acuerdo se calculaba con dos bootstraps distintos para cada extremo; ahora con uno. No afectaba a H1.
  5. Columna de acierto frente a p en las mitigaciones y política «promedio de redacciones» con banda de ±0 y ±10.
  Decisiones abiertas sin cambio: W4 pide la clave JSON `"probabilidad"` (en español) dentro de un prompt en inglés; se mantiene y se declara como limitación, para no cambiar el sha ni romper la comparación con los chats ya hechos (S3-29-W4). Queda pendiente de decisión del autor añadir una condición con temperatura distinta de 0; si no se añade, las conclusiones valen solo para temperatura 0.
  Pendiente del piloto: `llama3.1:8b` en `prob` y el modo `sino` (comprobación de logprobs), antes de D1.
- 13/12/2026, tras la segunda parte del piloto (`piloto_llama8.jsonl`, `piloto_qwen14_sino.jsonl`, `piloto_llama8_sino.jsonl`) y **antes de D1**: (1) **`llama3.1:8b` deja el modo `sino`** y sigue en `prob`. Motivo: rechaza W2 en `sino` en los 15 casos («Lo siento…»), de modo que sus sesiones `sino` superarían siempre el 5 % sin valor y quedarían excluidas; se elige esto y no sustituir el modelo porque H1 solo usa `prob`, donde `llama3.1:8b` funciona (0 % sin valor) y es el único modelo de otra familia. El rechazo se informa como resultado (la redacción decide también si el modelo contesta). (2) **Corrección del ejecutor y del análisis:** en `sino`, si el token emitido no es SI/NO/YES la respuesta cuenta como sin valor (antes se le calculaba un valor con el top-10 de logprobs). (3) El análisis escribe en UTF-8 (en Windows fallaba al redirigir a un fichero). (4) Se anota que `qwen2.5:14b` en `sino` es casi binario (84 de 120 valores < 1 o > 99): el modo `sino` sigue como análisis exploratorio, sin esperar de él un valor continuo. Tamaño: 17.280 peticiones; ≈ 4,5 h por día. Prompts, casos y sha sin cambios.
- 15/12/2026, durante la recogida: el plan pedía días separados al menos 24 h. Los inicios reales fueron D1 13/12 19:26, D2 14/12 13:08 (≈17,7 h después) y D3 15/12 11:03 (≈22 h después de D2). Cada día reinicia el servidor y cada día cubre todas las sesiones previstas, así que el efecto es acotado, pero el contraste entre días (H6) se interpreta como «días distintos con servidor reiniciado», no como «días separados 24 h». D1 y D2 completos: 720 válidas por sesión, 0 sin valor en las 10 sesiones.
- 15/12/2026, antes de recoger datos (extensión, no forma parte de H1): **condición de temperatura distinta de 0** (H9, exploratoria). Motivo: a temperatura 0 la diferencia fija − variable es casi cierta por construcción, y las conclusiones solo valen para temperatura 0. Diseño: los tres modelos en modo `prob`, temperatura 0,7 (resto de parámetros de muestreo por defecto de Ollama), un solo día (etiqueta T1; a temperatura 0 las decisiones cambian entre días en el 0,4–1,7 % de las celdas), 3 sesiones por modelo (6.480 peticiones, ≈ 5 h), mismos casos, redacciones y sha. Se excluye `sino` (su valor sale de los logprobs, no del muestreo). A temperatura mayor que 0 la semilla cambia en cada petición (derivada de sesión y posición, y queda en el registro); con semilla fija no habría variación entre sesiones. Ficheros: `resultados_redaccion_T07_*_prob.jsonl`; se analizan con `analiza_redaccion.py` aparte de D1–D3, sin cambios en el script. **Expectativas fijadas antes de ver datos:** (a) el acuerdo de la política fija baja respecto a temperatura 0 (0,98–0,99) porque el muestreo añade variación entre sesiones; (b) la diferencia fija − variable sigue siendo positiva pero menor que la de temperatura 0 (0,187 agregado); (c) el cociente entre la variación por redacción y por sesión baja claramente (a temperatura 0: 4,4–5,9). Si (b) o (c) fallan se registra como resultado. No altera el veredicto de H1, que se fijó para temperatura 0.

## 12. Fase 3 (futura): modelos frontier por API

**Estado:** no se ejecuta ahora; el autor no contrata de momento las API de cada proveedor. Se deja diseñada porque el escenario comercial más plausible es llamar a un LLM frontier por API, y esta prueba y las de chats no cubren ese caso (los chats son apps de consumo con capa propia; la prueba 3 usa modelos locales).

**Diseño previsto.** Los mismos 720 prompts por sesión, el mismo orden aleatorio por sesión, sesiones repartidas en varios días y el mismo análisis preregistrado (H1 incluida). Solo cambia el ejecutor: un adaptador por proveedor en `test_redaccion.py`, sin prompt de sistema, temperatura 0 y semilla donde se admitan.

**Qué aporta.** Mide la volatilidad en el escenario de despliegue real y reintroduce lo que controla el proveedor (lotes, actualizaciones del modelo). Obliga a anotar por modelo qué parámetros acepta, qué versión devuelve cada respuesta y cuándo cambia.

**Condiciones antes de lanzarla.** Claves de API (las aporta el autor), presupuesto (calcular con las tarifas vigentes de cada proveedor: del orden de 4.300 peticiones por modelo con seis sesiones, de unos pocos cientos de tokens cada una), lista de modelos y versiones fijada de antemano, y preregistro de los cambios respecto a esta prueba.

**Desviación respecto al plan actual.** La limitación «no se generaliza a APIs en la nube» (§6) queda sustituida por: «la prueba 3 solo cubre modelos locales; las APIs se cubren en la fase 3».

- 15/12/2026, tras recoger datos de H9: realizada la condición de temperatura 0,7 tal como se preregistró (3 modelos `prob`, 3 sesiones, 1 día; 0 % sin valor). Las tres expectativas se cumplen; resultados en el registro (sección «Condición de temperatura 0,7») y en `redaccion/informe_redaccion_T07.txt`.
