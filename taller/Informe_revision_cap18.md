# Informe de revisión · Cap. 18 «La transición: plan de 6 meses» (0363–0367, widget 46-p6m-weeks.js) — 19/12/2026

Método: cada referencia «Cap. X.Y» del navegador de semanas se comparó con los encabezados del index.html generado (v248). Estado: propuestas pendientes de aprobación; nada aplicado.

## Verificado
- Existen y coinciden con el tema: 3.1–3.3, 4.x, 5.1–5.7.7, 6.1–6.6, 7.1–7.2, 8.4–8.4c (zero-shot y few-shot), 9.1–9.9, 10.1–10.4, 10.7–10.8, 11, 12.x, 13.1–13.6, 14.x, 15.1–15.3, 16.x, 19.x, 20.x. «Módulo 4-5» para S19–S24 es correcto (Cap. 19 = Módulo 4; Cap. 20 = Módulo 5).
- o3-mini: retirado de la API de OpenAI el 23/10/2026 (fuente secundaria que cita la página oficial de deprecaciones; verificación a nivel de resumen). o3 se retira el 11/12/2026.

## Errores en el widget
- B1 (S2, sesión 2): «Cap. 1.5-1.6 — vectorstores y modelos de embedding»: 1.5 es el ejercicio práctico y no existe 1.6 (solo 1.6b, prerrequisito de LoRA/RAFT).
- B2 (S4, sesión 2): «el AI Act en 5 minutos»: el AI Act en cinco minutos es 16.1; en Cap. 4 es §4.5.
- B3 (S4, sesión 1): «3.4-3.6 métricas»: 3.5 es el pipeline de evaluación continua, 3.6 calidad del corpus y 3.7 umbrales y guardarraíles.
- B4 (S10, sesión 3): «o3-mini o DeepSeek-R1 via API»: o3-mini ya no existe en la API.
- B5 (S11, sesión 2): «Cap. 10.4-10.6 — multi-agente, memoria, frameworks»: 10.4 es arquitecturas, 10.5 patrón sándwich para agentes, 10.6 trazabilidad; los frameworks están en 10.8 (S12).
- B6 (S17, sesión 2): «15.4-15.6 — CI/CD, optimización de costes, herramientas»: los costes están en 15.4b/15.4c; 15.5 es gestión de índices.
- B7 (S12, sesión 3): «métricas del Cap. 10.6»: 10.6 es trazabilidad, no métricas de evaluación.

## Texto
- C1 (0363): el caso del ingeniero con 6 años es construido; marcarlo «caso ilustrativo».
- C2 (0364): el recuadro «Una señal de alerta» repite casi literalmente el párrafo anterior (densidad). Proponer fusionarlos.

## Aplicado (19/12/2026)
B1–B7 en `46-p6m-weeks.js` (B1: S2 reorganizada en 1.2-1.3 / 1.4 / ejercicio 1.5); C1 en 0363 («Caso ilustrativo:»); C2 en 0364 (se elimina la frase repetida del recuadro). Sin regenerar index.html: se incorporará en la v249 (Caps. 17–19).
