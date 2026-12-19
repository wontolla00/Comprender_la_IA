# Informe de revisión — Cap. 12 «Arquitectura híbrida en producción» (18/12/2026)

Fragmentos 0275–0290 (principio organizador, §12.1–12.5, 12.4b/12.4c, 12.x PII, §12.6 observabilidad). Nada editado todavía: cada punto espera «sí» del autor. §12.6 (0290) son ≈3.200 palabras, un tercio del capítulo.

## A. Errores y fuentes (contrastadas el 18/12/2026)
- A1 Air Canada (0275, 0276 y, del Cap. 11, 0273): el chatbot dijo que se podía pedir con carácter retroactivo la tarifa por fallecimiento; la tarifa existía, lo inexistente era la retroactividad. Moffatt v. Air Canada, 2024 BCCRT 149, 14/02/2024 (decisión en civilresolutionbc.ca): 650,88 CAD de daños + intereses + 125 CAD de tasas = 812,02 CAD (CBC, CTV, National Post). El tribunal rechazó que el chatbot fuera «una entidad legal separada». Texto actual: «tarifa… que no existía en la política real», «políticas de reembolso inexistentes», «cumplir lo prometido por su bot».
- A2 «Formulado por Meta AI en análisis comparativo de modelos (2025)» (0275): no localizado. El enfoque es el «factor de trabajo» de la seguridad clásica; aplicado a jailbreaks en arXiv:2606.11409 (jun. 2026, evaluación consciente del cómputo). Atribución a Meta AI: no verificada.
- A3 0279, tabla: «Mistral-7B ~99,4 % · LLaMA-3-8B ~98,4 %» repite la cifra sin fuente de 0266 (marcada «no verificada» ahí).
- A4 0279, checkpoint P1: «ASR = 82 % con vector ABJ… ABJ explota reasoning tokens intermedios». Mismo error que Cap. 9 A1 / Cap. 11 A8: el 82,1 % es ReDPJ (GPT-4o-2024-11-20), el artículo no probó modelos de razonamiento.
- A5 §12.3: pseudocódigo incoherente (Decision declarada con aprobado/razon/score; el código usa estado/regla/valor/umbral/importe_aprobado); `None <= 0` falla si el LLM devuelve null para importe; `deudas_actuales` nunca se valida y decidir_credito la usa. El recuadro «seguro aunque el LLM alucine» sobreafirma: la validación de rango no detecta un ingreso plausible pero erróneo.
- A6 §12.4: el circuit breaker de ejemplo no se cierra nunca, abre con una sola muestra, y solo cuenta excepciones.
- A7 0286: «50x–200x más caro, 10–20x más lento» y latencias/costes del widget 0284: órdenes de magnitud del autor sin fuente.
- A8 0290: «deterministic_validation_passed: El campo del AI Act»: el AI Act no define ese campo (Arts. 13 y 14 sí exigen transparencia y supervisión humana); es diseño del manual.
- A9 0290: «Un LLM no “sabe” que es incierto» es más fuerte que la evidencia; lo defendible es que la confianza verbalizada no es una probabilidad calibrada.
- A10 Erratas: «Tratatarlos», «via RLHF».
- A11 0286, Rastogi: es Rastogi y Saravia, «Small Heads, Strong Decisions», arXiv:2611.15592, enviado 12/11/2026, v5 del 02/12/2026; confirma: complejidad de la cabeza sin efecto en dominio (Qwen3-0.6B 81,3–82,0 %), un prompt para todas las preguntas = misma precisión con inferencia 1,6× más rápida (y entrenamiento 2,5×), tamaño del modelo base pesa más (0,6B→4B: +4 puntos en dominio, +11 fuera). Laya (github.com/NandhaKishorM/laya): Apache-2.0, ModernBERT-large (421M) en los checkpoints ingleses, usa el mismo protocolo HTTP que la API de TypeSafe Jev; no declara afiliación.
- A12 0290, «MATOS IA (CC BY 4.0)»: marco no localizado en búsqueda; la escala E1–E4 con niveles de evidencia aparece en otros trabajos (p. ej. arXiv:2606.10173), no atribuida a MATOS. Atribución: no verificada. Tampoco verificados en esta pasada: Keystone Project (working paper), Perez/EPITA (Jev), término «NLP-last», IBM Enforcement Tracking (el texto ya dice «fuentes verificadas»).

## B. Verificado sin cambios
Vec2Text 92 % en 32 tokens (Morris et al., EMNLP 2023), OWASP LLM08:2025, CJEU C-413/23 P (04/09/2025), considerando 26 RGPD, dictamen 05/2014, precios de caché de Anthropic (fechados 30/10/2026), Arts. 13-14 y 9 del AI Act.

## C. Estructura
- C1: «12.x La PII…» sin número definitivo; propuesta 12.5b (alias de ancla `cap12x` se conserva; referencias «12.x» en 0431 y 0436).
- C2: el «Resultado de este capítulo» y la «Lección del mundo real» están antes de §12.6 y el resultado ya habla de §12.6: moverlos al final del capítulo (fragmento nuevo 0290a, orden.txt).
- C3: §12.6 es el 35 % del capítulo; candidato a trasladar la escala E0–E4 + caso IBM (≈700 palabras) a §13.14 (decidir al revisar Cap. 13).
- C4: «Cardinalidad variable» (0286, ≈420 palabras) condensable a ≈190 sin perder fuentes.

## Aplicado (19/12/2026)
Puntos 1-12 y C1-C4: Air Canada (0273/0275/0276), Meta AI sustituido por factor de trabajo, Q1 del checkpoint reescrita (ReDPJ), pseudocodigo 12.3 y recuadro, limites del circuit breaker, estimaciones del autor etiquetadas, campo DecisionRecord, confianza verbalizada, erratas, Rastogi/Saravia v5, MATOS/Keystone/Perez/NLP-last marcados no verificados, 12.x -> 12.5b (glosario 0431 y 0436), Resultado y Leccion movidos a 0290a, Cardinalidad variable condensada (~420 -> ~230 palabras). Pendiente: E0-E4 + caso IBM (~700 palabras) a decidir en la revision del Cap. 13. test_fragmentos_equilibrados: 0 problemas.
