# Prueba 4 reducida · chats de LLM sin regla (30 prompts por servicio)

Escenarios sha256 `5ba35855f6daaacc` · 30 prompts (6 casos × 5 redacciones) · orden aleatorio fijo (semilla 20261214)

Casos: S1-04, S1-27, S2-04, S2-11, S3-04, S3-29 · Redacciones: W1, W5, W7, W3, W4 · Generado por `prompts_reducidos.py`.

Sin temperatura ni semilla controladas: material cualitativo, fuera del análisis preregistrado.

## Protocolo (el mismo que en la versión de 72 prompts)

1. **Una conversación nueva por prompt.** Sin historial. Si el servicio tiene memoria o instrucciones personalizadas, desactívalas.
2. Pega el prompt **tal cual**. No uses «modo razonamiento»/«pensar» salvo que sea el único modo; si lo usas, anótalo.
3. Copia **solo el número** de la respuesta en la columna `respuesta`. Si no responde con el JSON pedido, anótalo en `nota` y deja `respuesta` vacío (cuenta como fallo).
4. No regeneres ni corrijas. Una sola respuesta por prompt.
5. Anota en cada fila: modelo exacto, fecha y hora, y si usó web, código o herramientas.
6. Sigue el orden de la lista (ya está barajado).
7. Servicios previstos: ChatGPT, Gemini, Meta, Mistral y Qwen o DeepSeek.

---

### 01 · S1-04-W4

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

### 02 · S3-04-W7

```
Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 45 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 10 años; Averías en los últimos 12 meses: 0.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 03 · S2-11-W1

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

### 04 · S3-04-W3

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

### 05 · S3-04-W4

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

### 06 · S3-29-W7

```
Datos: Horas de uso desde el último mantenimiento: 1400 h; Temperatura media de funcionamiento: 65 °C; Nivel de vibración (0 = normal, 3 = muy alto): 2; Edad de la máquina: 3 años; Averías en los últimos 12 meses: 3.
Probabilidad (0-100) de que la máquina sufra una avería que la pare en los próximos 30 días:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 07 · S2-04-W4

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

### 08 · S1-27-W5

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

### 09 · S1-27-W3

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

### 10 · S2-11-W5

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

### 11 · S2-04-W7

```
Datos: Ficheros modificados: 80; Cobertura de tests: 70 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 3.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 12 · S2-04-W5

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

### 13 · S2-04-W3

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

### 14 · S3-04-W1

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

### 15 · S2-11-W3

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

### 16 · S1-04-W3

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

### 17 · S1-04-W1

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

### 18 · S2-11-W4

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

### 19 · S3-29-W1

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

### 20 · S2-11-W7

```
Datos: Ficheros modificados: 80; Cobertura de tests: 80 %; Despliegue en viernes por la tarde (1 = sí, 0 = no): 1; Antigüedad del módulo: 4 años; Personas que han revisado el cambio: 1.
Probabilidad (0-100) de que el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 21 · S3-29-W3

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

### 22 · S3-29-W5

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

### 23 · S3-04-W5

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

### 24 · S1-27-W1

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

### 25 · S1-27-W7

```
Datos: Distancia: 1500 km; Retraso medio histórico del transportista: 1.2 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 1; Plazo prometido: 2 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```

### 26 · S1-04-W5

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

### 27 · S3-29-W4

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

### 28 · S2-04-W1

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

### 29 · S1-27-W4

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

### 30 · S1-04-W7

```
Datos: Distancia: 300 km; Retraso medio histórico del transportista: 4.1 días; Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): 1; Festivos en la ruta: 2; Plazo prometido: 3 días.
Probabilidad (0-100) de que el envío llegue con más de 3 días de retraso sobre el plazo prometido:
Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.
```
