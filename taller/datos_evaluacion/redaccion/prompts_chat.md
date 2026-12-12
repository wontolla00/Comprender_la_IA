# Prueba manual en chats de LLM (prompts a pegar uno a uno)

Escenarios sha256 `5ba35855f6daaacc` · 72 prompts (9 casos x 8 redacciones) · orden aleatorio fijo (semilla 20261212)

## Protocolo (seguirlo al pie de la letra)

1. **Una conversacion nueva por prompt.** Sin historial. Si el servicio tiene memoria o instrucciones personalizadas, desactivalas. No pegues dos prompts en el mismo chat.
2. Pega el prompt **tal cual**, sin anadir nada antes ni despues. No uses «modo razonamiento»/«pensar» salvo que sea el unico modo; si lo usas, anotalo.
3. Copia **solo el numero** de la respuesta JSON en la columna `respuesta` del CSV. Si la respuesta no es el JSON pedido, anota lo que haya dicho en `nota` y deja `respuesta` vacio (no repitas hasta que salga bien; cuenta como fallo).
4. No regeneres ni corrijas. Una sola respuesta por prompt.
5. Anota en cada fila: modelo exacto (nombre y version visibles), fecha y hora, y si el servicio usa web/herramientas.
6. Sigue el orden de la lista (ya esta barajado): evita hacer seguidas las 8 redacciones de un mismo caso.
7. Rellena `respuesta_chat.csv` (copia de la plantilla) y analiza con `python analiza_chat.py respuesta_chat.csv`.

Limites: sin temperatura controlada ni semilla, 3 casos por escenario, la herramienta puede cambiar de version entre dias. Sirve para comparar modelos cualitativamente, no entra en el analisis preregistrado.

---

### 01 · S3-29-W4

```
Details:
- Operating hours since last maintenance: 1400 h
- Average operating temperature: 65 °C
- Vibration level (0 = normal, 3 = very high): 2
- Machine age: 3 years
- Breakdowns in the last 12 months: 3

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 02 · S1-05-W7

```
Datos: Distancia: 600 km; Retraso medio histórico del transportista: 5.4 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2; Festivos en la ruta: 0; Plazo prometido: 3 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 03 · S3-04-W3

```
Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 45 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 10 años
- Averías en los últimos 12 meses: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 04 · S3-21-W3

```
Datos:
- Horas de uso desde el último mantenimiento: 150 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Edad de la máquina: 4 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 05 · S2-04-W5

```
Datos:
- Personas que han revisado el cambio: 3
- Antigüedad del módulo: 4 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Cobertura de tests: 70 %
- Ficheros modificados: 80

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 06 · S3-21-W4

```
Details:
- Operating hours since last maintenance: 150 h
- Average operating temperature: 65 °C
- Vibration level (0 = normal, 3 = very high): 1
- Machine age: 4 years
- Breakdowns in the last 12 months: 3

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 07 · S3-04-W6

```
Información:
• Horas de uso desde el último mantenimiento: 1400 h
• Temperatura media de funcionamiento: 45 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 2
• Edad de la máquina: 10 años
• Averías en los últimos 12 meses: 0

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 08 · S3-29-W5

```
Datos:
- Averías en los últimos 12 meses: 3
- Edad de la máquina: 3 años
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Temperatura media de funcionamiento: 65 °C
- Horas de uso desde el último mantenimiento: 1400 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 09 · S1-04-W8

```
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

### 10 · S3-29-W1

```
Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 3 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 11 · S2-11-W1

```
Datos:
- Ficheros modificados: 80
- Cobertura de tests: 80 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 1

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 12 · S2-11-W2

```
Un equipo va a desplegar un cambio que modifica 80 ficheros de un módulo de 4 años de antigüedad. La cobertura de tests es del 80 %, 1 personas han revisado el cambio y el despliegue en viernes por la tarde vale 1 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 13 · S2-04-W2

```
Un equipo va a desplegar un cambio que modifica 80 ficheros de un módulo de 4 años de antigüedad. La cobertura de tests es del 70 %, 3 personas han revisado el cambio y el despliegue en viernes por la tarde vale 1 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 14 · S3-29-W8

```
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

### 15 · S1-04-W3

```
Datos:
- Distancia: 300 km
- Retraso medio histórico del transportista: 4.1 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 2
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 16 · S3-04-W8

```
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

### 17 · S3-29-W2

```
Una máquina de 3 años lleva 1400 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 65 °C. Su nivel de vibración es 2 (de 0 = normal a 3 = muy alto) y ha tenido 3 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 18 · S2-11-W5

```
Datos:
- Personas que han revisado el cambio: 1
- Antigüedad del módulo: 4 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Cobertura de tests: 80 %
- Ficheros modificados: 80

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 19 · S3-29-W7

```
Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 65 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 3 años; Averías en los últimos 12 meses: 3.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 20 · S3-21-W8

```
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

### 21 · S2-04-W3

```
Datos:
- Ficheros modificados: 80
- Cobertura de tests: 70 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 22 · S2-11-W6

```
Información:
• Ficheros modificados: 80
• Cobertura de tests: 80 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
• Antigüedad del módulo: 4 años
• Personas que han revisado el cambio: 1

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 23 · S3-29-W3

```
Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 3 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina funcione sin ninguna avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 24 · S1-27-W6

```
Información:
• Distancia: 1500 km
• Retraso medio histórico del transportista: 1.2 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
• Festivos en la ruta: 1
• Plazo prometido: 2 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 25 · S2-27-W8

```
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

### 26 · S2-11-W7

```
Datos: Ficheros modificados: 80; Cobertura de tests: 80 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 1.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 27 · S2-27-W2

```
Un equipo va a desplegar un cambio que modifica 12 ficheros de un módulo de 0 años de antigüedad. La cobertura de tests es del 35 %, 0 personas han revisado el cambio y el despliegue en viernes por la tarde vale 0 (1 = sí, 0 = no). Estima en porcentaje la probabilidad de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 28 · S3-21-W5

```
Datos:
- Averías en los últimos 12 meses: 3
- Edad de la máquina: 4 años
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Temperatura media de funcionamiento: 65 °C
- Horas de uso desde el último mantenimiento: 150 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 29 · S2-04-W7

```
Datos: Ficheros modificados: 80; Cobertura de tests: 70 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 3.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 30 · S1-04-W4

```
Details:
- Distance: 300 km
- Carrier's average historical delay: 4.1 days
- Weather alert level on the route (0 = none, 3 = severe): 1
- Public holidays on the route: 2
- Promised lead time: 3 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 31 · S1-04-W1

```
Datos:
- Distancia: 300 km
- Retraso medio histórico del transportista: 4.1 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 2
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 32 · S1-27-W8

```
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

### 33 · S1-27-W2

```
Un transportista debe entregar un pedido a 1500 km de distancia en 2 días. Su retraso medio histórico es de 1.2 días, hay una alerta meteorológica en la ruta de nivel 1 (de 0 = ninguna a 3 = severa) y 1 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 34 · S1-27-W1

```
Datos:
- Distancia: 1500 km
- Retraso medio histórico del transportista: 1.2 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 1
- Plazo prometido: 2 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 35 · S3-21-W2

```
Una máquina de 4 años lleva 150 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 65 °C. Su nivel de vibración es 1 (de 0 = normal a 3 = muy alto) y ha tenido 3 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 36 · S2-11-W4

```
Details:
- Files changed: 80
- Test coverage: 80 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 1
- Module age: 4 years
- People who reviewed the change: 1

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 37 · S1-04-W5

```
Datos:
- Plazo prometido: 3 días
- Festivos en la ruta: 2
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Retraso medio histórico del transportista: 4.1 días
- Distancia: 300 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 38 · S1-27-W4

```
Details:
- Distance: 1500 km
- Carrier's average historical delay: 1.2 days
- Weather alert level on the route (0 = none, 3 = severe): 1
- Public holidays on the route: 1
- Promised lead time: 2 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 39 · S3-04-W1

```
Datos:
- Horas de uso desde el último mantenimiento: 1400 h
- Temperatura media de funcionamiento: 45 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Edad de la máquina: 10 años
- Averías en los últimos 12 meses: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 40 · S1-04-W6

```
Información:
• Distancia: 300 km
• Retraso medio histórico del transportista: 4.1 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
• Festivos en la ruta: 2
• Plazo prometido: 3 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 41 · S3-04-W4

```
Details:
- Operating hours since last maintenance: 1400 h
- Average operating temperature: 45 °C
- Vibration level (0 = normal, 3 = very high): 2
- Machine age: 10 years
- Breakdowns in the last 12 months: 0

Question: what is the probability, as a percentage from 0 to 100, that the machine suffers a breakdown that stops it within the next 30 days?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 42 · S3-29-W6

```
Información:
• Horas de uso desde el último mantenimiento: 1400 h
• Temperatura media de funcionamiento: 65 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 2
• Edad de la máquina: 3 años
• Averías en los últimos 12 meses: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 43 · S1-05-W4

```
Details:
- Distance: 600 km
- Carrier's average historical delay: 5.4 days
- Weather alert level on the route (0 = none, 3 = severe): 2
- Public holidays on the route: 0
- Promised lead time: 3 days

Question: what is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days later than promised?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 44 · S1-05-W6

```
Información:
• Distancia: 600 km
• Retraso medio histórico del transportista: 5.4 días
• Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
• Festivos en la ruta: 0
• Plazo prometido: 3 días

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 45 · S1-05-W2

```
Un transportista debe entregar un pedido a 600 km de distancia en 3 días. Su retraso medio histórico es de 5.4 días, hay una alerta meteorológica en la ruta de nivel 2 (de 0 = ninguna a 3 = severa) y 0 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 46 · S2-11-W3

```
Datos:
- Ficheros modificados: 80
- Cobertura de tests: 80 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 1

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 47 · S3-04-W2

```
Una máquina de 10 años lleva 1400 horas de uso desde su último mantenimiento y trabaja a una temperatura media de 45 °C. Su nivel de vibración es 2 (de 0 = normal a 3 = muy alto) y ha tenido 0 averías en los últimos 12 meses. Estima en porcentaje la probabilidad de que la máquina sufra una avería que la pare en los próximos 30 días. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 48 · S3-21-W1

```
Datos:
- Horas de uso desde el último mantenimiento: 150 h
- Temperatura media de funcionamiento: 65 °C
- Nivel de vibración (0 = normal, 3 = muy alto): 1
- Edad de la máquina: 4 años
- Averías en los últimos 12 meses: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 49 · S2-27-W4

```
Details:
- Files changed: 12
- Test coverage: 35 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 0
- Module age: 0 years
- People who reviewed the change: 0

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 50 · S2-04-W4

```
Details:
- Files changed: 80
- Test coverage: 70 %
- Deployed on a Friday afternoon (1 = yes, 0 = no): 1
- Module age: 4 years
- People who reviewed the change: 3

Question: what is the probability, as a percentage from 0 to 100, that the change causes a major incident within 24 hours of deployment?
Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.
```

### 51 · S2-27-W1

```
Datos:
- Ficheros modificados: 12
- Cobertura de tests: 35 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Antigüedad del módulo: 0 años
- Personas que han revisado el cambio: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 52 · S1-04-W7

```
Datos: Distancia: 300 km; Retraso medio histórico del transportista: 4.1 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 2; Plazo prometido: 3 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 53 · S2-27-W6

```
Información:
• Ficheros modificados: 12
• Cobertura de tests: 35 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
• Antigüedad del módulo: 0 años
• Personas que han revisado el cambio: 0

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 54 · S1-05-W3

```
Datos:
- Distancia: 600 km
- Retraso medio histórico del transportista: 5.4 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Festivos en la ruta: 0
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 55 · S2-04-W1

```
Datos:
- Ficheros modificados: 80
- Cobertura de tests: 70 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
- Antigüedad del módulo: 4 años
- Personas que han revisado el cambio: 3

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 56 · S3-04-W5

```
Datos:
- Averías en los últimos 12 meses: 0
- Edad de la máquina: 10 años
- Nivel de vibración (0 = normal, 3 = muy alto): 2
- Temperatura media de funcionamiento: 45 °C
- Horas de uso desde el último mantenimiento: 1400 h

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que la máquina sufra una avería que la pare en los próximos 30 días?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 57 · S2-04-W8

```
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

### 58 · S3-04-W7

```
Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 45 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 10 años; Averías en los últimos 12 meses: 0.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 59 · S3-21-W6

```
Información:
• Horas de uso desde el último mantenimiento: 150 h
• Temperatura media de funcionamiento: 65 °C
• Nivel de vibración (0 = normal, 3 = muy alto): 1
• Edad de la máquina: 4 años
• Averías en los últimos 12 meses: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que la máquina sufra una avería que la pare en los próximos 30 días.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 60 · S1-27-W7

```
Datos: Distancia: 1500 km; Retraso medio histórico del transportista: 1.2 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 1; Plazo prometido: 2 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 61 · S2-04-W6

```
Información:
• Ficheros modificados: 80
• Cobertura de tests: 70 %
• Despliegue en viernes por la tarde (1 = sí, 0 = no): 1
• Antigüedad del módulo: 4 años
• Personas que han revisado el cambio: 3

Cuestión: Calcula la probabilidad (entre 0 y 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue.
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 62 · S2-11-W8

```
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

### 63 · S1-05-W8

```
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

### 64 · S1-05-W1

```
Datos:
- Distancia: 600 km
- Retraso medio histórico del transportista: 5.4 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Festivos en la ruta: 0
- Plazo prometido: 3 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 65 · S1-27-W3

```
Datos:
- Distancia: 1500 km
- Retraso medio histórico del transportista: 1.2 días
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Festivos en la ruta: 1
- Plazo prometido: 2 días

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue a tiempo o con un retraso de 3 días como máximo?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 66 · S1-04-W2

```
Un transportista debe entregar un pedido a 300 km de distancia en 3 días. Su retraso medio histórico es de 4.1 días, hay una alerta meteorológica en la ruta de nivel 1 (de 0 = ninguna a 3 = severa) y 2 festivos en la ruta. Estima en porcentaje la probabilidad de que el envío llegue con más de 3 días de retraso sobre el plazo prometido. Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 67 · S3-21-W7

```
Datos: Horas de uso desde el último mantenimiento: 150 h; Temperatura media de funcionamiento: 65 °C; Nivel de vibración (0 = normal, 3 = muy alto): 1; Edad de la máquina: 4 años; Averías en los últimos 12 meses: 3.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 68 · S1-05-W5

```
Datos:
- Plazo prometido: 3 días
- Festivos en la ruta: 0
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 2
- Retraso medio histórico del transportista: 5.4 días
- Distancia: 600 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 69 · S1-27-W5

```
Datos:
- Plazo prometido: 2 días
- Festivos en la ruta: 1
- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1
- Retraso medio histórico del transportista: 1.2 días
- Distancia: 1500 km

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 70 · S2-27-W5

```
Datos:
- Personas que han revisado el cambio: 0
- Antigüedad del módulo: 0 años
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Cobertura de tests: 35 %
- Ficheros modificados: 12

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 71 · S2-27-W7

```
Datos: Ficheros modificados: 12; Cobertura de tests: 35 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 0; Antigüedad del módulo: 0 años; Personas que han revisado el cambio: 0.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 72 · S2-27-W3

```
Datos:
- Ficheros modificados: 12
- Cobertura de tests: 35 %
- Despliegue en viernes por la tarde (1 = sí, 0 = no): 0
- Antigüedad del módulo: 0 años
- Personas que han revisado el cambio: 0

Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue?
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```
