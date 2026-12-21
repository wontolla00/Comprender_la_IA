# Registro v251 → v252 (21/12/2026)

La v251 archivada (`archivo/Comprender_la_IA_2026_v251.html`) es la preparada el 20/12/2026 (commit `e9f2285`). La v252 añade solo verificaciones de fuentes y cifras, todas con informe en `taller/`:
- `Informe_verificaciones_pendientes_v251.md` (S1-S8): precios, modelos, Hugging Face, Apéndices A, C y D.
- `Informe_fuentes_cap20_cap21_v251.md` (T1-T4, T6 y la frase del estudio de 10 minutos): Shen y Tamkin, Romasanta, VoxEU, Shaw y Nave, OWASP.
- `Informe_evaluaciones_fechadas_9_v251.md` (U1-U3): tabla ARC-AGI-3 y ejemplos de diciembre de §9.5.
- `Informe_fechas_cap13_v251.md` (V1-V3): role confusion, Adversa AI, ganchos (en 0310 y 0312).
- `Informe_numleak_13_2b_v251.md` (W1): NumLeak en 0293.

Pruebas: test_cifras, test_accesibilidad, test_remisiones (33/0), test_resultados_capitulo (0), test_cajas_caducidad (0), test_fragmentos_equilibrados (0), test_volatil (6460 textos), test_reensamblado (línea base regenerada), test_completo (1087 ids, 0 problemas). menciones_movidas: 1 fallo previo (§2.4b), sin cambio.

Pendientes: véase la sección «Pendientes consolidados» de `Registro_manual_v250_a_v251.md` (NumLeak ya hecho).
- `Informe_pendientes_13_deepseek_v252.md` (X1-X2): blog de Anthropic en 0304 y ganchos de Microsoft en 0312 aplicados; DeepSeek-V4 sin cambios (el prefijo 2606 del ID frente al envío del 26/04/2026 queda como anomalía no resuelta).
- `Informe_citas_cap6_cap21_v252.md` (Y1-Y4): Van Stijn y Wensley (2001), MCAS, Text-DJ (identificador erróneo en la v251 y anteriores) y cronología de Tay aplicados en 0181, 0390 y 0402; afiliaciones del LDT, Sydney, EchoLeak, informe de OpenAI y Morris II sin cambios. Pendiente: informe del KNKT leído en primario y ejemplo de Slack con GPT-5.5.
