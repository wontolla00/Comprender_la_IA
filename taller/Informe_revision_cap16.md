# Informe de revisión — Cap. 16 «AI Act en la práctica» (19/12/2026)

Alcance: volatil/ai-act (00_s45, 01_intro, 16.1–16.7, 16.6b, 21.11, R.4), fragmentos 0340 y 0353 (+ laboratorio de errores del Módulo 3), widget `45-act16cuerpo.js`. No se ha editado el texto.

## Verificado (resumen de páginas, no el texto consolidado)
- Reglamento (UE) 2026/1744: DOUE 24/07/2026, en vigor 27/07/2026. Anexo III: 02/12/2027; Anexo I: 02/08/2028 (EUR-Lex y cinco fuentes secundarias coincidentes).
- Art. 50(2): prórroga hasta 02/12/2026 para sistemas generativos ya en el mercado (nuevo art. 111(4)). Dos nuevas prohibiciones del art. 5 desde 02/12/2026.
- Art. 4 reformulado (medidas de apoyo; no garantiza un nivel concreto). Nuevo art. 4 bis en el DOUE en español («4a» en inglés) para tratar categorías especiales con fines de sesgo; art. 10(5) suprimido.
- Data Act: aplicable 12/09/2025; tarifas de cambio prohibidas por completo desde 12/01/2027 (art. 29).
- EO 14110 (2023) revocada por EO 14179 (23/01/2025); EO de 11/12/2025 sobre marco nacional (preemption estatal).
- Reino Unido: sin ley específica de IA; AISI = AI Security Institute; comisión parlamentaria recomienda un AI Safety and Security Bill (18/11/2026).

## Errores
A1 16.5 (0349): «antes de agosto 2026» obsoleto; multas 35 M€/7 % atribuidas a todo el AI Act (es el tier de prácticas prohibidas; 15 M€/3 % para la mayoría).
A2 16.3 (0347) y widget: alfabetización «obligatoria desde feb 2025» sin la reformulación del Omnibus.
A3 16.3: «los logs deben incluir inputs, outputs y metadatos» (art. 12 pide eventos adecuados a la finalidad; no especifica esos campos salvo biometría). Sin verificar en la sesión: lectura del reglamento.
A4 §4.5 (00_s45): fechas del 02/12/2026 ya pasadas (tiempo verbal). [CORREGIDO tras leer el DOUE en español: el artículo se llama «Artículo 4 bis»; «4a» es la numeración de la versión inglesa. El manual estaba bien.]
A5 16.6 (0350): fila «Executive Order on AI (EEUU, 2023)» derogada.
A6 16.6: «UK AI Safety Framework» (nombre no oficial; AISI renombrado; «★ previsión ★ previsión» duplicado).
A7 16.6: NIST «exigido en contratos federales» / «Fortune 500»: sin fuente.
A8 16.6b (0351): «fases hasta enero/septiembre de 2027»: la prohibición total es 12/01/2027; sept. 2027 es el cap. IV (cláusulas abusivas).
A9 16.7 (0352): DIR 0,8/1,25 es la regla de los cuatro quintos (EEUU), no un umbral del AI Act; «Obligatorio» sobredimensionado; «2027+» ambiental sin fuente.
A10 0353: «detección de proxies obligatoria… no puede cumplir el art. 9»: sobreafirmación; «el LLM no introduce proxies» también.
A11 0353 Caso 3-4: «Meta señala bien» sin referente; «revisión de la clasificación AI Act» (la clasificación depende del uso, no del nivel de supervisión; recomendación de inversión no es per se Anexo III 5(b)).
A12 Widget: «sanidad» como dominio del Anexo III; biometría en tiempo real sin excepciones del art. 5; TRANS «2 dic 2026» ya pasada.
A13 Intro (01_cap16_intro): «Última verificación: junio 2026».

## No verificado
Mensaje de error de Pinecone (Caso 3-3); plazos GPAI (modelos anteriores a 02/08/2025: hasta 02/08/2027; potestad sancionadora desde 02/08/2026) — conocimiento del reglamento, no contrastado aquí.

## Verificaciones adicionales (19/12/2026, artificialintelligenceact.eu, resumen de página)
- Art. 12: obliga a registrar eventos para identificar riesgos (art. 79(1)), vigilancia poscomercialización (art. 72) y vigilancia de la operación (art. 26(5)). Entradas solo en el apartado 3(c) (Anexo III 1(a), biometría); las salidas no se especifican. → A3 confirmado.
- Art. 26(4): datos de entrada pertinentes y representativos solo «en la medida en que el deployer ejerza control». Art. 26(6): logs «al menos seis meses», salvo otra norma. Art. 26(9): usar la información del art. 13 para la AIPD. Correctos en el manual.
- Art. 111(3): modelos GPAI anteriores a 02/08/2025 → 02/08/2027. Art. 111(4): art. 50(2), sistemas anteriores a 02/08/2026 → 02/12/2026.
- Art. 113: art. 101 EXCLUIDO de la aplicación del 02/08/2025; se aplica desde 02/08/2026. → A14: §21.11 pone «Aplica desde 02/08/2025» con sanción del art. 101; las obligaciones sí, la sanción no.
- Art. 99: 35 M€/7 % solo art. 5; 15 M€/3 % arts. 16, 22–26 (25(2) y (4)), 31, 33, 34 y 50; 7,5 M€/1 % información engañosa. Art. 101: 15 M€/3 % (GPAI).
- Art. 73: 15 días general; 2 días (infracción generalizada); 10 días (muerte). §21.11 correcto («plazos más cortos»). «El deployer informa al proveedor»: no confirmado en la página del art. 73 (corresponde al art. 26(5), no leído).
- Art. 5: identificación biométrica remota en tiempo real prohibida a autoridades policiales en espacios públicos, con tres excepciones; nuevas prohibiciones (ba) intimidad sin consentimiento y (bb) CSAM desde 02/12/2026 (art. 113(a)). → widget q1 demasiado amplio (A12).
- Anexo III: sanidad NO es área general; solo 5(a) prestaciones públicas (incl. asistencia sanitaria), 5(c) seguros de vida y salud, 5(d) triaje de emergencias. Ámbitos omitidos en el widget: biometría, servicios esenciales, procesos democráticos. 5(b) = solvencia crediticia (el Caso 3-2 es correcto).
- Art. 25(1)(a)–(c) y 25(4): el manual los describe bien; matiz: 25(4) no se aplica a herramientas de código abierto gratuitas (salvo modelos GPAI).
- Pinecone: el mensaje «Vector dimension 1536 does not match the dimension of the index N» (HTTP 400, code 3) está documentado en foros de la comunidad; «Query vector dimension…» para consultas. Correcto como ejemplo.

## Contraste con el texto oficial (DOUE L 24.7.2026, versión ES, 41 págs., aportado por David el 19/12/2026)
Confirmado: fecha del Reglamento (8/07/2026), publicación 24/07/2026, entrada en vigor a los tres días (art. 4 y cons. 46); arts. 113(c) (02/12/2027 Anexo III; 02/08/2028 Anexo I), 111(4) (art. 50(2) hasta 02/12/2026), 5(1)(b bis)/(b ter) y 5(1 bis)/(1 ter) desde 02/12/2026; art. 4 reescrito («adoptarán medidas para apoyar la promoción de la alfabetización… no exige garantizar un nivel específico»); art. 4 bis (apdos. 1 y 2, sin obligación de detectar sesgos); art. 10(5) suprimido; Anexo III no modificado; art. 12 no modificado; art. 111(2) mantiene 02/08/2030 para autoridades públicas; art. 99(4)(d bis) y 99(6 bis).
Correcciones a mis hallazgos y hallazgos nuevos:
A4 (retirado): el manual dice «Art. 4 bis», que es la denominación oficial en español.
A15 §4.5: «el régimen simplificado de gestión de calidad… cubre ahora a pymes en general y a la nueva categoría de small mid-caps» es inexacto: el art. 63(1) amplía el régimen simplificado de gestión de calidad a todas las pymes (incluidas las emergentes), sin mencionar small mid-caps. Las pequeñas empresas de mediana capitalización se benefician de la documentación técnica simplificada (art. 11), de la proporcionalidad del art. 17(2) y del tope «el menor de» en multas (art. 99(6 bis), apdos. 4 y 5).
A16 §21.11 (Matiz 2026-10): dice que el art. 27(4) «complementa la AIPD: no la sustituye ni se funde automáticamente». Es el texto anterior. El art. 27(4) vigente (Omnibus, art. 1.13) permite al deployer incluir referencias cruzadas a la AIPD o incorporar sus partes pertinentes; el art. 27(5) prevé un cuestionario de la Oficina de IA con esa opción.
A17 §4.5: la cita «apoyen el desarrollo» procede del considerando 8; el artículo dice «apoyar la promoción de la alfabetización».
Matices opcionales: art. 25(2) reformulado (el proveedor inicial deja de ser proveedor; coopera y da documentación, salvo que haya indicado claramente que el sistema no debe transformarse en alto riesgo); art. 25(4) ahora cubre también sistemas y modelos de IA suministrados por terceros; art. 75: la Oficina de IA tiene competencia exclusiva sobre sistemas basados en un modelo GPAI del mismo proveedor o de la misma empresa (con excepciones) y sobre sistemas integrados en VLOP/VLOSE; art. 5(1 bis): la prohibición recae sobre proveedores solo si la generación es finalidad prevista o resultado previsible y reproducible sin salvaguardias razonables, y sobre deployers solo si usan el sistema con ese fin. Plazos de apoyo: directrices Anexo I (01/08/2027), plan de vigilancia poscomercialización (02/09/2027), espacios de prueba (02/08/2027).

## Aplicado (19/12/2026, tras el «si» de David)
A1–A3, A5–A17 aplicadas (A4 retirado: «Art. 4 bis» es la denominación oficial en español). Ficheros: volatil/ai-act 00_s45, 01_intro, 0347, 0349, 0350, 0351, 0352, 0401; frag 0353; widget 45-act16cuerpo.js. Pruebas: fragmentos equilibrados 0 problemas; remisiones 33 / 0 problemas; sintaxis JS del widget correcta.
Pendiente: art. 26(5) (el deployer informa al proveedor) sin contrastar; §21.11 sigue diciendo «el deployer informa al proveedor».

## Cierre del pendiente art. 26(5) (19/12/2026, DOUE L 12.7.2024, ES, 144 págs., aportado por David)
Art. 26(5) (texto original 2024/1689): el deployer vigila el funcionamiento; si detecta un incidente grave informa «inmediatamente… en primer lugar, al proveedor y, a continuación, al importador o distribuidor y a la autoridad de vigilancia del mercado»; si no logra contactar con el proveedor, se aplica el art. 73 mutatis mutandis. → La frase de §21.11 «el deployer informa al proveedor» es correcta. También confirmados en el texto original: 26(4) (datos de entrada, en la medida en que ejerza el control), 26(6) (logs al menos seis meses, salvo otra norma, en particular de protección de datos), 26(9) (art. 13 para la AIPD), y 26(7) (el empleador informa a representantes y trabajadores antes de usar un sistema de alto riesgo en el lugar de trabajo; relevante para el Cap. 14.7, CSE).
Nota: el PDF es el texto original, no el consolidado; las modificaciones del Omnibus se contrastaron aparte con el DOUE 2026/1744.
