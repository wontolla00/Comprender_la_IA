# Informe de revisión — Cap. 14 «Supervisión humana y gobernanza operativa» (19/12/2026)

Alcance: fragmentos 0314–0324 (0316 es solo JS; 0317 es la tabla de paradigmas). Sin cambios aplicados todavía; todo pendiente de decisión del autor.

## Verificado (nivel resumen/abstract)
- Parasuraman y Manzey, Human Factors 52(3):381–410 (2010): existe. Abstract: el sesgo de automatización aparece con ayudas imperfectas, en novatos y expertos, y «no puede prevenirse con formación ni instrucciones». NO confirmado a nivel abstract: que «crece con la fiabilidad percibida».
- Skitka, Mosier y Burdick (2000, Int. J. Human-Computer Studies): estudian si la rendición de cuentas social reduce los errores de omisión y comisión; resultado en la línea de lo citado. NO confirmado: el detalle de la manipulación («justificar estrategia y resultado»). En el estudio con pilotos (Mosier et al.) la manipulación experimental no tuvo efecto significativo; solo la responsabilidad interiorizada se asoció a más verificación.
- MIT CISR, «Designing Decision Rights for AI», Research Briefing XXVI-6, 18/06/2026 (Sebastian, Weill, Haskamp, vom Brocke): confirmado, incl. 30 entrevistas con 27 directivos de nueve empresas y One NZ (>50 agentes). La discrepancia texto/figura no se ha podido comprobar.
- Kroll, Smart, Geiger, Jacobs, «Unsafe at any AUC», HDSR 8(3) 2026 (DOI 10.1162/99608f92.91b8834f; arXiv:2607.14353, 15/07/2026): confirmado.
- Fernandes et al., arXiv:2609.31095, «Confident, Not Wiser» (25/09/2026): N=366, Human-alone vs Human+AI, confianza discrimina peor con IA, DK en ambos grupos, diferencia controlada inconclusa: coincide. NO confirmados los 40 ítems ni +7,22 / 0,66→0,78 / 0,07 vs 0,40 (solo abstract).
- Elish (2019) y Thompson (1980): conocidos; no releídos en esta pasada.
- Uber/Tempe: la conductora fue acusada de homicidio por negligencia y el 28/07/2023 se declaró culpable de puesta en peligro (endangerment), con 3 años de libertad vigilada; la fiscalía dijo en marzo de 2019 que Uber no era penalmente responsable (AP/Reuters/NPR). La NTSB citó también la desactivación del frenado automático de emergencia y la dependencia de la conductora.
- HITL/HOTL/HIC: terminología del grupo de expertos de la UE (HLEG, Directrices éticas para una IA fiable, 08/04/2019). Su HOTL = intervención en el ciclo de diseño y monitorización del funcionamiento.
- AI Act art. 14: supervisión efectiva por personas físicas; 14(4)(b) exige que el supervisor pueda ser consciente del sesgo de automatización; 14(5) (dos personas) solo para identificación biométrica remota. Fechas de aplicación (2/12/2027 Anexo III, 2/8/2028 Anexo I según una fuente secundaria): comprobar en Cap. 16.
- Monitorización de empleados (Francia): CSE informado y consultado antes (C. trabajo L2312-38), información individual (L1222-4), proporcionalidad (L1121-1); el consentimiento del empleado rara vez es base válida (WP29 2/2017, CNIL).
- NO localizado: «MATOS IA (CC BY 4.0)» (0322; ya marcado no verificado en el Cap. 12). Sin verificar: hilo de LinkedIn (sep. 2026, 0319) y post de noviembre de 2026 (0322).

## A. Errores y matices de hechos
- A1 0318: «tasa de atención efectiva < 1 %»: 2 de 200 = 1 % → «≈ 1 %».
- A2 0315 (HITL): «AI Act obligatorio para sistemas de alto riesgo» sobreestima; el art. 14 exige supervisión efectiva, no revisión de cada output; la doble verificación del 14(5) es solo biometría remota.
- A3 0322: «MATOS IA (CC BY 4.0)» → marcar «atribución no verificada».
- A4 0324: «consentimiento informado del usuario» → información individual + consulta previa al CSE + proporcionalidad; el consentimiento del empleado no suele ser base válida.
- A5 0324: «A/B natural entre proveedores» → comparación observacional (cada usuario elige proveedor según la tarea).
- A6 0319: Uber: sustituir «el desenlace final no consta» por el desenlace documentado (declaración de culpabilidad 28/07/2023, 3 años de libertad vigilada).
- A7 0319: P&M «crece con la fiabilidad percibida» → «tiende a aparecer con sistemas muy fiables pero imperfectos»; añadir su conclusión «no se previene con formación ni instrucciones». Skitka: marcar que el detalle de la manipulación no está verificado.
- A8 0319: Kroll et al.: añadir arXiv:2607.14353.
- A9 0324: erratas «flagged.La» (falta espacio) y «todas las rechazos».

## B. Sin fuente / orientativo (marcar como «umbral orientativo del autor»)
0318: FP < 20 %, >70 % aceptación ciega, >40 % en 6 meses; 0319: 2 %; 0321: «primeras 10 consultas»; 0323: >15 %, >25 %, >20 %. Hilo LinkedIn (0319) y post (0322): «no verificada» o eliminar. Cifras de Fernandes: añadir «cifras tomadas del abstract».

## C. Estructura y contradicciones
- C1 Paradigmas: el widget de 0315 lista HITL/HOTL/supervisión estadística y la tabla 0317 HITL/HOTL/human-in-command, ambos «tres paradigmas». Propuesta: la tabla pasa a «Terminología del HLEG (2019)» y se aclara que HIC es principio mínimo y la tercera forma operativa es la estadística.
- C2 0319: bloque «Regla operativa: rechazo cero» duplicado (h3 + recuadro verde, luego el mismo título y recuadro). Eliminar el primero; quitar la nota de proceso «Promovido de propuesta del autor».
- C3 0319: trilema de la causación de agente (≈330 palabras): conclusión metafísica presentada como hecho («única asignación que el tipo de cosa que es un LLM permite»). Opciones: (a) mantener marcado ★ Debate abierto y rebajar la conclusión; (b) mover a apéndice. Enlaza con el C3 del Cap. 13 (§13.12): §14.2 no tiene sección de antropomorfismo, así que ese destino no existe.
- C4 0323/0324 «14.x»/«14.y»: renombrar a 14.6 y 14.7 (glosario 0431 menciona los términos; sin ids propios en 0323).
- C5 0320 (14.3): «un número» de confianza sin calibración → «cuantificado y calibrado (con su fiabilidad histórica)».
- C6 0314: el objetivo promete «flujo de notificación» por tipo de fallo; 14.4 solo da disparador/detección/acción. Ajustar el objetivo.
- C7 0322 y 0319: añadir referencia a art. 14(4)(b) en el recuadro de automation bias (una frase).

## Decisiones pendientes del autor
0319 es ★ Propuesta: toda edición ahí (A6, A7, A8, B, C2, C3) requiere «sí» explícito. 0318 contiene un «Concepto del autor» (Modo Oráculo/Sonda/Engagement): B y «★ nuevo» (nota de proceso) requieren «sí».

## Aplicado el 19/12/2026 (aprobado por el autor)
A1–A9 (salvo la errata «flagged.La», que era solo artefacto de lectura: el texto lleva <br>), B (marcas «umbral orientativo del autor», «no verificada»), C1, C2, C4 (14.x→14.6, 14.y→14.7; glosario 0431 actualizado), C5, C6 y C7 (art. 14(4)(b) en el recuadro de automation bias, 0318). C3 con la opción (a): bloque del trilema en 0319 rotulado «posición del autor, debate abierto» y conclusión rebajada; la filosofía de §13.12 se queda donde está. Nota de proceso «Promovido de propuesta del autor…» eliminada de 0319 y bloque «Regla operativa» duplicado fusionado. Pendiente: el bloque ★ nuevo de 0318 se quitó por ser nota de proceso.
