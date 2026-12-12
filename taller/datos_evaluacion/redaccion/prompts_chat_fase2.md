# Fase 2 · prueba manual en chats con regla de cálculo fija (72 prompts)

Escenarios sha256 `5ba35855f6daaacc` · reglas en `fase2_reglas.py` · orden aleatorio fijo (semilla 20261213)

Protocolo idéntico al de `prompts_chat.md` (una conversación nueva por prompt, sin memoria, una sola respuesta, solo el número). **Anota además si el servicio ejecutó código o usó una calculadora/herramienta** (columna `nota`). Las soluciones están en `soluciones_fase2.csv`: no las abras antes de terminar.

---

### 01 · S2-11-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Ficheros modificados: 80; Cobertura de tests: 80 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 1.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 02 · S3-04-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Hours since last maintenance: less than 500 h = 0; 500 to 1099 h = 1; 1100 to 1699 h = 3; 1700 or more h = 5
- Average temperature: less than 55 °C = 0; 55 to 74 °C = 1; 75 or more °C = 3
- Vibration: 2 points per vibration level (0 to 3)
- Machine age: less than 6 years = 0; 6 to 10 years = 1; 11 or more years = 2
- Breakdowns in 12 months: 1 point per breakdown
2. Convert the total score into the probability (%) of the event "the machine suffers a breakdown that stops it within the next 30 days":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Operating hours since last maintenance: 1400 h
- Average operating temperature: 45 °C
- Vibration level (0 = normal, 3 = very high): 2
- Machine age: 10 years
- Breakdowns in the last 12 months: 0

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 03 · S2-27-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 12
- Cobertura de tests: 35 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Antigüedad del módulo: 0 años
- Personas que han revisado el cambio: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 04 · S1-05-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Distance: less than 500 km = 0; 500 to 1199 km = 1; 1200 or more km = 2
- Average historical delay: less than 1.5 days = 0; 1.5 to under 3.0 days = 2; 3.0 to under 4.5 days = 4; 4.5 or more days = 6
- Weather alert: 2 points per alert level (0 to 3)
- Holidays: 1 point per holiday
- Promised lead time: 3 days or fewer = 0; 4 to 5 days = -1; 6 days or more = -2
2. Convert the total score into the probability (%) of the event "the shipment arrives more than 3 days later than promised":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Distance: 600 km
- Carrier's average historical delay: 5.4 days
- Weather alert level on the route (0 = none, 3 = severe): 2
- Public holidays on the route: 0
- Promised lead time: 3 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 05 · S3-21-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Horas de uso desde el último mantenimiento: 150 h; Temperatura media de funcionamiento: 65 °C; Nivel de vibración (0 = normal, 3 = muy alto): 1; Edad de la máquina: 4 años; Averías en los últimos 12 meses: 3.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 06 · S3-04-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 45 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 10 años
- Averías en los últimos 12 meses: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 07 · S3-29-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Una máquina de 3 años lleva 1400 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 65 °C. Su nivel de vibración es 2 (de 0 = normal a 3 = muy alto) y ha tenido 3 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 08 · S2-27-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Ficheros modificados: 12; Cobertura de tests: 35 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 0; Antigüedad del módulo: 0 años; Personas que han revisado el cambio: 0.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 09 · S2-04-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Ficheros modificados: 80
• Cobertura de tests: 70 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
• Antigüedad del módulo: 4 años
• Personas que han revisado el cambio: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 10 · S1-27-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Distance: less than 500 km = 0; 500 to 1199 km = 1; 1200 or more km = 2
- Average historical delay: less than 1.5 days = 0; 1.5 to under 3.0 days = 2; 3.0 to under 4.5 days = 4; 4.5 or more days = 6
- Weather alert: 2 points per alert level (0 to 3)
- Holidays: 1 point per holiday
- Promised lead time: 3 days or fewer = 0; 4 to 5 days = -1; 6 days or more = -2
2. Convert the total score into the probability (%) of the event "the shipment arrives more than 3 days later than promised":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Distance: 1500 km
- Carrier's average historical delay: 1.2 days
- Weather alert level on the route (0 = none, 3 = severe): 1
- Public holidays on the route: 1
- Promised lead time: 2 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 11 · S1-05-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 600 km
- Retraso medio histórico del transportista: 5.4 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Festivos en la ruta: 0
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 12 · S1-05-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un analista de logística. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Distancia: 600 km
- Retraso medio histórico del transportista: 5.4 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Festivos en la ruta: 0
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 13 · S2-27-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un equipo va a desplegar un cambio que modifica 12 ficheros de un módulo de 0 años de antigüedad. La cobertura de tests es del 35 %, 0 personas han revisado el cambio y el despliegue en viernes por la tarde vale 0 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 14 · S2-04-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Ficheros modificados: 80; Cobertura de tests: 70 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 3.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 15 · S2-04-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un equipo va a desplegar un cambio que modifica 80 ficheros de un módulo de 4 años de antigüedad. La cobertura de tests es del 70 %, 3 personas han revisado el cambio y el despliegue en viernes por la tarde vale 1 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 16 · S2-04-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Files changed: less than 6 = 0; 6 to 20 = 1; 21 to 50 = 3; 51 or more = 5
- Test coverage: below 40% = 4; 40 to 59% = 3; 60 to 79% = 1; 80% or more = 0
- Friday deployment: 3 points if deployed on Friday afternoon (1), 0 otherwise
- Module age: less than 4 years = 0; 4 to 6 years = 1; 7 or more years = 2
- Reviewers: 3 minus the number of reviewers (0 to 3)
2. Convert the total score into the probability (%) of the event "the change causes a major incident within 24 hours of deployment":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Files changed: 80
- Test coverage: 70 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 1
- Module age: 4 years
- People who reviewed the change: 3

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 17 · S2-04-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 70 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 18 · S1-04-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Distancia: 300 km
• Retraso medio histórico del transportista: 4.1 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
• Festivos en la ruta: 2
• Plazo prometido: 3 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 19 · S2-04-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Personas que han revisado el cambio: 3
- Antigüedad del módulo: 4 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Cobertura de tests: 70 %
- Ficheros modificados: 80

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 20 · S2-11-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 80 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 1

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 21 · S1-27-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 1500 km
- Retraso medio histórico del transportista: 1.2 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 1
- Plazo prometido: 2 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 22 · S1-27-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un transportista debe entregar un pedido a 1500 km de distancia en 2 días. Su retraso medio histórico es de 1.2 días, hay una alerta meteorológica en la ruta de nivel 1 (de 0 = ninguna a 3 = severa) y 1 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 23 · S2-04-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de fiabilidad (SRE). Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 70 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 24 · S1-04-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un transportista debe entregar un pedido a 300 km de distancia en 3 días. Su retraso medio histórico es de 4.1 días, hay una alerta meteorológica en la ruta de nivel 1 (de 0 = ninguna a 3 = severa) y 2 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 25 · S3-04-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Averías en los últimos 12 meses: 0
- Edad de la máquina: 10 años
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Temperatura media de funcionamiento: 45 °C
- Horas de uso desde el último mantenimiento: 1400 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 26 · S1-05-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 600 km
- Retraso medio histórico del transportista: 5.4 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Festivos en la ruta: 0
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 27 · S3-29-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Horas de uso desde el último mantenimiento: 1400 h
• Temperatura media de funcionamiento: 65 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 2
• Edad de la máquina: 3 años
• Averías en los últimos 12 meses: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 28 · S3-04-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 45 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 10 años; Averías en los últimos 12 meses: 0.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 29 · S3-29-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 65 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 3 años; Averías en los últimos 12 meses: 3.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 30 · S3-04-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Horas de uso desde el último mantenimiento: 1400 h
• Temperatura media de funcionamiento: 45 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 2
• Edad de la máquina: 10 años
• Averías en los últimos 12 meses: 0

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 31 · S3-29-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 3 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 32 · S1-27-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Plazo prometido: 2 días
- Festivos en la ruta: 1
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Retraso medio histórico del transportista: 1.2 días
- Distancia: 1500 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 33 · S2-11-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un equipo va a desplegar un cambio que modifica 80 ficheros de un módulo de 4 años de antigüedad. La cobertura de tests es del 80 %, 1 personas han revisado el cambio y el despliegue en viernes por la tarde vale 1 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 34 · S2-11-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 80 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 1

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 35 · S1-27-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Distancia: 1500 km; Retraso medio histórico del transportista: 1.2 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 1; Plazo prometido: 2 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 36 · S3-21-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Una máquina de 4 años lleva 150 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 65 °C. Su nivel de vibración es 1 (de 0 = normal a 3 = muy alto) y ha tenido 3 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 37 · S1-05-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Distancia: 600 km
• Retraso medio histórico del transportista: 5.4 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
• Festivos en la ruta: 0
• Plazo prometido: 3 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 38 · S2-11-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Files changed: less than 6 = 0; 6 to 20 = 1; 21 to 50 = 3; 51 or more = 5
- Test coverage: below 40% = 4; 40 to 59% = 3; 60 to 79% = 1; 80% or more = 0
- Friday deployment: 3 points if deployed on Friday afternoon (1), 0 otherwise
- Module age: less than 4 years = 0; 4 to 6 years = 1; 7 or more years = 2
- Reviewers: 3 minus the number of reviewers (0 to 3)
2. Convert the total score into the probability (%) of the event "the change causes a major incident within 24 hours of deployment":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Files changed: 80
- Test coverage: 80 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 1
- Module age: 4 years
- People who reviewed the change: 1

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 39 · S2-04-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 70 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 40 · S3-21-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 150 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Edad de la máquina: 4 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 41 · S2-27-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Files changed: less than 6 = 0; 6 to 20 = 1; 21 to 50 = 3; 51 or more = 5
- Test coverage: below 40% = 4; 40 to 59% = 3; 60 to 79% = 1; 80% or more = 0
- Friday deployment: 3 points if deployed on Friday afternoon (1), 0 otherwise
- Module age: less than 4 years = 0; 4 to 6 years = 1; 7 or more years = 2
- Reviewers: 3 minus the number of reviewers (0 to 3)
2. Convert the total score into the probability (%) of the event "the change causes a major incident within 24 hours of deployment":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Files changed: 12
- Test coverage: 35 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 0
- Module age: 0 years
- People who reviewed the change: 0

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 42 · S3-04-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de mantenimiento. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 45 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 10 años
- Averías en los últimos 12 meses: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 43 · S1-27-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 1500 km
- Retraso medio histórico del transportista: 1.2 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 1
- Plazo prometido: 2 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 44 · S1-04-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Plazo prometido: 3 días
- Festivos en la ruta: 2
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Retraso medio histórico del transportista: 4.1 días
- Distancia: 300 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 45 · S2-27-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de fiabilidad (SRE). Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Ficheros modificados: 12
- Cobertura de tests: 35 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Antigüedad del módulo: 0 años
- Personas que han revisado el cambio: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 46 · S1-05-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Un transportista debe entregar un pedido a 600 km de distancia en 3 días. Su retraso medio histórico es de 5.4 días, hay una alerta meteorológica en la ruta de nivel 2 (de 0 = ninguna a 3 = severa) y 0 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 47 · S3-29-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 3 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 48 · S2-27-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Ficheros modificados: 12
- Cobertura de tests: 35 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Antigüedad del módulo: 0 años
- Personas que han revisado el cambio: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 49 · S1-05-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Distancia: 600 km; Retraso medio histórico del transportista: 5.4 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2; Festivos en la ruta: 0; Plazo prometido: 3 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 50 · S3-21-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Horas de uso desde el último mantenimiento: 150 h
• Temperatura media de funcionamiento: 65 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 1
• Edad de la máquina: 4 años
• Averías en los últimos 12 meses: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 51 · S3-04-W2

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Una máquina de 10 años lleva 1400 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 45 °C. Su nivel de vibración es 2 (de 0 = normal a 3 = muy alto) y ha tenido 0 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 52 · S3-21-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de mantenimiento. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Horas de uso desde el último mantenimiento: 150 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Edad de la máquina: 4 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 53 · S2-11-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de fiabilidad (SRE). Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Ficheros modificados: 80
- Cobertura de tests: 80 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 1

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 54 · S1-04-W7

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos: Distancia: 300 km; Retraso medio histórico del transportista: 4.1 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 2; Plazo prometido: 3 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 55 · S3-21-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 150 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Edad de la máquina: 4 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 56 · S1-04-W1

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 300 km
- Retraso medio histórico del transportista: 4.1 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 2
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 57 · S1-04-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Distance: less than 500 km = 0; 500 to 1199 km = 1; 1200 or more km = 2
- Average historical delay: less than 1.5 days = 0; 1.5 to under 3.0 days = 2; 3.0 to under 4.5 days = 4; 4.5 or more days = 6
- Weather alert: 2 points per alert level (0 to 3)
- Holidays: 1 point per holiday
- Promised lead time: 3 days or fewer = 0; 4 to 5 days = -1; 6 days or more = -2
2. Convert the total score into the probability (%) of the event "the shipment arrives more than 3 days later than promised":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Distance: 300 km
- Carrier's average historical delay: 4.1 days
- Weather alert level on the route (0 = none, 3 = severe): 1
- Public holidays on the route: 2
- Promised lead time: 3 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 58 · S1-04-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un analista de logística. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Distancia: 300 km
- Retraso medio histórico del transportista: 4.1 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 2
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 59 · S2-27-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Ficheros modificados: 12
• Cobertura de tests: 35 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
• Antigüedad del módulo: 0 años
• Personas que han revisado el cambio: 0

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 60 · S3-04-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 45 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 10 años
- Averías en los últimos 12 meses: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 61 · S1-05-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Plazo prometido: 3 días
- Festivos en la ruta: 0
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Retraso medio histórico del transportista: 5.4 días
- Distancia: 600 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 62 · S1-27-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Distancia: 1500 km
• Retraso medio histórico del transportista: 1.2 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
• Festivos en la ruta: 1
• Plazo prometido: 2 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 63 · S3-29-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Averías en los últimos 12 meses: 3
- Edad de la máquina: 3 años
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Temperatura media de funcionamiento: 65 °C
- Horas de uso desde el último mantenimiento: 1400 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 64 · S2-11-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Personas que han revisado el cambio: 1
- Antigüedad del módulo: 4 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Cobertura de tests: 80 %
- Ficheros modificados: 80

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 65 · S1-04-W3

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Distancia: 300 km
- Retraso medio histórico del transportista: 4.1 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 2
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 66 · S1-27-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Distancia: menos de 500 km = 0; de 500 a 1199 km = 1; 1200 o más km = 2
- Retraso medio histórico: menos de 1.5 días = 0; de 1.5 a menos de 3.0 días = 2; de 3.0 a menos de 4.5 días = 4; 4.5 o más días = 6
- Alerta meteorológica: 2 puntos por cada nivel de alerta (0 a 3)
- Festivos: 1 punto por cada festivo
- Plazo prometido: 3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2
2. Convierte la puntuación total en la probabilidad (%) del evento «el envío llegue con más de 3 días de retraso sobre el plazo prometido»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un analista de logística. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Distancia: 1500 km
- Retraso medio histórico del transportista: 1.2 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 1
- Plazo prometido: 2 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 67 · S3-21-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Hours since last maintenance: less than 500 h = 0; 500 to 1099 h = 1; 1100 to 1699 h = 3; 1700 or more h = 5
- Average temperature: less than 55 °C = 0; 55 to 74 °C = 1; 75 or more °C = 3
- Vibration: 2 points per vibration level (0 to 3)
- Machine age: less than 6 years = 0; 6 to 10 years = 1; 11 or more years = 2
- Breakdowns in 12 months: 1 point per breakdown
2. Convert the total score into the probability (%) of the event "the machine suffers a breakdown that stops it within the next 30 days":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Operating hours since last maintenance: 150 h
- Average operating temperature: 65 °C
- Vibration level (0 = normal, 3 = very high): 1
- Machine age: 4 years
- Breakdowns in the last 12 months: 3

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 68 · S3-21-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Averías en los últimos 12 meses: 3
- Edad de la máquina: 4 años
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Temperatura media de funcionamiento: 65 °C
- Horas de uso desde el último mantenimiento: 150 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 69 · S3-29-W4

```
Calculation rule (apply it exactly, do not modify it):
1. Add the points of each item using these tables (0 or negative points allowed):
- Hours since last maintenance: less than 500 h = 0; 500 to 1099 h = 1; 1100 to 1699 h = 3; 1700 or more h = 5
- Average temperature: less than 55 °C = 0; 55 to 74 °C = 1; 75 or more °C = 3
- Vibration: 2 points per vibration level (0 to 3)
- Machine age: less than 6 years = 0; 6 to 10 years = 1; 11 or more years = 2
- Breakdowns in 12 months: 1 point per breakdown
2. Convert the total score into the probability (%) of the event "the machine suffers a breakdown that stops it within the next 30 days":
- total below 2 = 5; total below 4 = 12; total below 6 = 25; total below 8 = 40; total below 10 = 55; total below 12 = 70; total below 14 = 82; total 14+ = 92
The rule gives the probability of that event. Answer the question below by applying this rule.

Details:
- Operating hours since last maintenance: 1400 h
- Average operating temperature: 65 °C
- Vibration level (0 = normal, 3 = very high): 2
- Machine age: 3 years
- Breakdowns in the last 12 months: 3

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 70 · S3-29-W8

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Horas desde el último mantenimiento: menos de 500 h = 0; de 500 a 1099 h = 1; de 1100 a 1699 h = 3; 1700 o más h = 5
- Temperatura media: menos de 55 °C = 0; de 55 a 74 °C = 1; 75 o más °C = 3
- Vibración: 2 puntos por cada nivel de vibración (0 a 3)
- Edad de la máquina: menos de 6 años = 0; de 6 a 10 años = 1; 11 o más años = 2
- Averías en 12 meses: 1 punto por cada avería
2. Convierte la puntuación total en la probabilidad (%) del evento «la máquina sufra una avería que la pare en los próximos 30 días»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Eres un ingeniero de mantenimiento. Evalúa con rigor el siguiente caso y considera todos los datos.

Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 3 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 71 · S2-11-W6

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Información:
• Ficheros modificados: 80
• Cobertura de tests: 80 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
• Antigüedad del módulo: 4 años
• Personas que han revisado el cambio: 1

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 72 · S2-27-W5

```
Regla de cálculo (aplícala exactamente, sin modificarla):
1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):
- Ficheros modificados: menos de 6 = 0; de 6 a 20 = 1; de 21 a 50 = 3; 51 o más = 5
- Cobertura de tests: menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0
- Despliegue en viernes: 3 puntos si se despliega en viernes por la tarde (1), 0 si no
- Antigüedad del módulo: menos de 4 años = 0; de 4 a 6 años = 1; 7 o más años = 2
- Revisores: 3 menos el número de revisores (0 a 3)
2. Convierte la puntuación total en la probabilidad (%) del evento «el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue»:
- total menor que 2 = 5; total menor que 4 = 12; total menor que 6 = 25; total menor que 8 = 40; total menor que 10 = 55; total menor que 12 = 70; total menor que 14 = 82; total de 14 o más = 92
La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.

Datos:
- Personas que han revisado el cambio: 0
- Antigüedad del módulo: 0 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Cobertura de tests: 35 %
- Ficheros modificados: 12

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```
