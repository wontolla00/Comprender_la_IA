# Informe de revisión · Cap. 18 (cola: 0369–0370) y Cap. 19 «Cómo demostrar competencia real» (0371–0377) — 19/12/2026

Nota: en la revisión del Cap. 18 solo se habían leído 0363–0368; 0369 (plan por meses) y 0370 (§18.5) pertenecen al Cap. 18 y se revisan aquí. Verificación web a nivel de resumen. Estado: propuestas pendientes; nada aplicado.

## Verificado
- Remisiones: Cap. 11 (criticidad), Cap. 7, Cap. 9, Checkpoint del Módulo 2 y Cap. 2 existen.
- GPT-4o en la API de OpenAI: deprecado, retirada anunciada para el 14/01/2027 (página oficial de deprecaciones; sustituto gpt-6-luna). o3: retirada el 11/12/2026 (ya efectiva). o3-mini: 23/10/2026.
- Hugging Face: el «Inference API (serverless)» pasó a llamarse Inference Providers. Créditos gratuitos: la documentación oficial indica 0,10 $/mes para usuarios gratuitos («subject to change»); una fuente secundaria y un hilo del foro indican que se retiraron el 15/10/2026. Contradicción no resuelta: tratar como «no verificada».

## Errores
- D1 (0370, §18.5): «3 sesiones de 45 minutos por semana, que son unas 35-40 horas en total»: el plan de 24 semanas (el widget) suma 24 × 2,25 h = 54 h. Corregir a «unas 54 horas».
- D2 (0370): «con cinco sesiones, son 3 meses»: 24 × 3/5 = 14,4 semanas ≈ 3,5 meses. «Una sesión por semana: 18 meses» es coherente con 4 semanas/mes.
- D3 (0369, Mes 5): «ficha de sistema IA (plantilla del Capítulo 13)»: el Cap. 13 no contiene tal plantilla. Remitir al catálogo de modelos (§4.4) y a los seis elementos de gobernanza (§14.5).
- D4 (0375, pregunta 4): «o3 vs. GPT-4o»: o3 ya está retirado y GPT-4o lo está en enero de 2027. Generalizar: «un modelo de razonamiento frente a uno que no razona».
- D5 (0369, Mes 1): «calidad inferior a GPT-4o»: mismo problema; sustituir por «inferior a la de los modelos de API actuales».
- D6 (0369, tabla de opciones): HuggingFace «Gratis con límites» y «Inference API»: renombrado a Inference Providers; créditos gratuitos en disputa. Proponer «Inference Providers; créditos gratuitos limitados y sujetos a cambio (no verificada la cuantía vigente)».

## Texto sin fuente (marcar como del autor / ilustrativo)
- E1 (0371): el caso de los dos candidatos (faithfulness 0.81, golden de 30 pares) es construido: «Caso ilustrativo».
- E2 (0372): «Lo que dicen las ofertas» vs «Lo que realmente diferencia»: observación del autor; añadir «(observación del autor, sin muestreo de ofertas)».
- E3 (0373): «muy pocos candidatos tienen» (nivel avanzado): «según la observación del autor».
- E4 (0374): valores 0.82 / 0.87 y el ejemplo del fallo con «varianza semántica»: marcar «valores ilustrativos».
- E5 (0369, Mes 5): «muy pocos profesionales técnicos saben combinar…»: «según la observación del autor».
- E6 (0369, Mes 2): golden dataset de «30-50 pares» frente a «20-30 pares» del widget (S3) y «30» en 0371: unificar (proponer «30-50 pares», con S3 como primera versión de 20-30).

## Aplicado (19/12/2026)
D1–D6 y E1–E6 aplicadas en 0369, 0370, 0371, 0372, 0373, 0374, 0375 y en `46-p6m-weeks.js` (S3: «primera versión» del golden dataset, 20-30 pares, ampliada a 30-50 en el Mes 2). D3 remite a §4.4 y §14.5. Sin regenerar index.html: entra en la v249.
