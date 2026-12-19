# Informe de revisión · Cap. 21 «Ciberseguridad de LLM» (0387–0398, 0395a; páginas volátiles y §21.11–21.12 solo en lectura) — 19/12/2026

Verificación web a nivel de resumen. Estado: propuestas pendientes de aprobación; nada aplicado.

## Verificado
- Shida, Imai y Kansa (Aladdin Security), arXiv:2604.02652 (3/04/2026, 7 pp., aceptado en JSAI 2026): ASR de gpt-oss-20b de 14,3 % con métodos individuales a 71,4 % con el ataque combinado; un solo modelo.
- Lin et al., «Figure it Out / LLMs can be Dangerous Reasoners: Analyzing-based Jailbreak» (arXiv:2407.16205, v6 de 18/06/2025): ASR 82,1 % sobre GPT-4o-2024-11-20 (Tabla 1, texto), con la partición Harmful Behaviors de AdvBench (520 instrucciones) y GPT-4o como juez.
- Remisiones del capítulo a §10.9.3, §10.10, §12, §13.13 y §15 existen (test_remisiones: 0 problemas).

## Errores y propuestas
- G1 (0389, recuadro Shida et al.): «probaron tres técnicas de alineamiento contra ataques simples y compuestos» y «razonamiento en cadena + reformulación + contexto falso» no corresponden al artículo. El estudio ataca un modelo con alineamiento deliberativo y jerarquía de instrucciones mediante «compound jailbreaks» que combinan técnicas de ataque; según el resumen secundario consultado, la combinación fusiona estructura contrastiva, persona de autoridad y autoevaluación, y funciona en 5 de 7 categorías. Proponer: «Estudio de Shida et al. (2026, arXiv:2604.02652), sobre gpt-oss-20b: combinaron varias técnicas de jailbreak que el modelo resistía por separado. Con el mejor método individual, 14,3 % de ASR; con la combinación, 71,4 %». Y suprimir el detalle de «razonamiento en cadena + reformulación + contexto falso» (no verificado). Pendiente: leer el PDF para confirmar la composición exacta.
- G2 (0389, «Referencia empírica»): «GPT-4o sin mitigación: 82,1 % con ABJ. Mistral-7B: 99,4 %». El 82,1 % es correcto pero hay que decir modelo, conjunto y fuente: «ABJ sobre AdvBench (520 instrucciones), GPT-4o-2024-11-20: 82,1 % (Lin et al., arXiv:2407.16205 v6)»; añadir la referencia a §21.12. La cifra «Mistral-7B 99,4 %» no aparece en el artículo (no se menciona Mistral-7B): retirarla o marcarla «no verificada». Es el pendiente de 0266/0279.
- G3 (0389, objetivos de ASR y FRR): los umbrales por criticidad (<40 %, <20 %, <5 %) y por sector (<12 %, <5 %, <8 %) no llevan marca; §21.10 sí dice «objetivo del autor, no es un estándar». Proponer la misma marca en §21.1.
- G4 (0390, Caso 2, Sydney): se titula «ABJ por razonamiento sostenido» y su vector es «ABJ sostenido». ABJ es el nombre de un ataque concreto (Lin et al., 2024) posterior al incidente (febrero de 2023): no se puede decir que Sydney fuera ABJ. Proponer «jailbreak conversacional prolongado (rol acumulativo y presión emocional)» y quitar «(ABJ)» del título; mantener la advertencia sobre la cifra del 82,1 %. Es el barrido ABJ/ReDPJ pendiente.

## Sin releer hoy (conocidas, con referencia en §21.12)
Greshake et al. 2023, Hines et al. 2024, Willison 2023/2025, Debenedetti et al. 2024/2025, Beurer-Kellner et al. 2025, Invariant Labs 2025, Cohen et al. 2024; páginas volátiles (EchoLeak, matiz de autorreplicación, AEPD, OWASP 2026) con su propia fecha de comprobación y marca «revisión pendiente».

## Aplicado (19/12/2026, tras «si»)
- G1 (0389): recuadro Shida reescrito (técnicas de jailbreak combinadas; mejor método individual 14,3 % → combinado 71,4 %; «un modelo, una configuración»); retirado el detalle no verificado de la composición.
- G2 (0389): «ABJ sobre AdvBench (520 instrucciones), GPT-4o-2024-11-20: 82,1 % (Lin et al., arXiv:2407.16205)». Hallazgo: el artículo se titula en v7 (24/08/2026) «Reasoning as a Weapon: Adaptive Dual-Path Jailbreak Attack on Large Language Models» y el método pasa a llamarse ReDPJ (la v6 lo llamaba ABJ); la cifra 82,1 % se mantiene. Mistral-7B 99,4 % retirada (no aparece en el artículo). Referencia añadida a §21.12.
- G3 (0389): objetivos de ASR marcados «criterio del autor, no un estándar».
- G4 (0390): Sydney = «jailbreak conversacional prolongado»; sin «ABJ» en título y vector; remisión a §21.1 corregida.
- Pendiente (barrido ABJ/ReDPJ): 0266 y 0310a ya dicen ReDPJ/v7; revisar 0279, 0431, glosario y Cap. 9.6 por coherencia de nombre.

## Barrido ABJ/ReDPJ (aplicado) y relectura de citas §21.4–§21.7 (19/12/2026, resumen web)
Aplicado: 0218 (quiz 2: «ABJ + reformulación + contexto falso» → «varias técnicas de jailbreak combinadas», mismo error que G1); 0431 glosario ASR (82,1 % con «ABJ/ReDPJ», Lin et al., GPT-4o-2024-11-20). 0279 y 0310 ya eran coherentes.

Verificado: Greshake et al. (arXiv:2302.12173, 23/02/2023; Bing Chat y completado de código con GPT-4); Hines et al. (arXiv:2403.14720, 20/03/2024; ASR de >50 % a <2 %); Willison trifecta (16/06/2025; los tres componentes coinciden) y Dual LLM (25/04/2023); CaMeL (arXiv:2503.18813, 24/03/2025; 77 % de tareas de AgentDojo con seguridad demostrable frente a 84 % sin defensa); AgentDojo (arXiv:2406.13352, 19/06/2024; 97 tareas, 629 casos); Beurer-Kellner et al. (arXiv:2506.08837, 10/06/2025; seis patrones, Dual LLM atribuido a Willison); Invariant Labs: tool poisoning (01/04/2025, ejemplo ~/.ssh/id_rsa) y GitHub MCP (26/05/2025, issue público → repo privado → PR público).

Propuestas pendientes:
- H1 (0389 y glosario 0431:382): JailbreakBench son 100 comportamientos alineados con las políticas de uso de OpenAI (Chao et al., arXiv:2404.01318); la página no dice que se clasifiquen por vector de ataque (directo, ABJ, multi-turn, multimodal), ni fija «temperatura 0, 0,7 y 1,0; tres repeticiones». Proponer: «100 comportamientos estandarizados» y presentar el protocolo de temperaturas como el recomendado por el autor. Pendiente de confirmar leyendo el PDF del artículo.
- H2 (0402 §21.12): las referencias dicen «AISec '23» (Greshake) y «NeurIPS Datasets and Benchmarks» (AgentDojo); las páginas arXiv consultadas no nombran sede. Proponer marcar la sede como «no verificada» o confirmarla con las actas.

## Aplicado H1 y H2 (19/12/2026)
H1: 0389 y glosario 0431 → «100 comportamientos estandarizados» (alineados con las políticas de OpenAI); protocolo de temperaturas marcado como recomendación del autor; eliminada la clasificación por vector y las «tres repeticiones» como rasgo del benchmark. H2: sedes AISec '23 y NeurIPS D&B marcadas «no verificada» en §21.12.
