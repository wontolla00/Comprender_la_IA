# Informe de revisión — Apéndice D, notas de campo (0456–0460, volatil 0458 y 0459)
Fecha: 20/12/2026. Solo lectura; propuestas R1–R6 a la espera de aprobación. Verificación a nivel de resumen (WebSearch). El índice temático interactivo (0452) y los scripts (0450, 0453, 0455) no tienen texto estático que revisar.

## Verificado
- D.2 Estonia: el 17/06/2026 la junta asesora Eesti.ai acordó avanzar hacia identidades digitales para agentes («AI ID codes», «AI-isikukood»); el primer ministro Kristen Michal lo respaldó (valitsus.ee 17/06/2026; ERR; The Register 18/06/2026; CSO 17/06/2026). Es un plan: Decrypt indica que no dio fecha de inicio ni detalle de responsabilidad. «Caducidad» y el formato «ee-agent:xxx» del manual no aparecen en las fuentes consultadas.
- D.1: OpenAI, Anthropic y Google facturan los tokens de razonamiento como salida a la tarifa de salida, sin precio separado (comunidad OpenAI; aifreeapi; beri.net 24/11/2026; IntuitionLabs 5/9/2026, secundarias). La fórmula del manual con price_thinking separado induce a error. Ejemplo oficial citado por beri.net: 1.186 tokens de salida, 1.024 de razonamiento (86 %).
- D.3 MTP: un commit de transformers añade soporte de inferencia MTP para DeepSeek-V3 y GLM-4 MoE; las capas MTP estaban «previamente ocultas por _keys_to_ignore_on_load_unexpected». El ejemplo describe una situación que ya tiene soporte opt-in (use_mtp). Cifra +39–67 % no verificada.
## No verificado
- «Práctica de facturación activa desde mayo 2026»; «tokens_thinking puede ser 5–30× tokens_out»; «un SLM con 32 pasos puede costar más que un 70B»; umbrales 0,10 / 5 % / 3 % / 2,5× / 0,7 / 0,05 (criterio del autor); «auditorías Q3 2026 (ia_cost_auditor)» (evidencia propia, no contrastable aquí).
## Fechas caducadas
- «antes de diciembre 2026» (0457 subtítulo y checklist D.3) y el aviso de 0457 que describe el proceso de división del apéndice («no se han revisado»): nota de proceso en texto del lector.
