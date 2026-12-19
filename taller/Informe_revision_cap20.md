# Informe de revisión · Cap. 20 «Consecuencias epistemológicas» y §20.x DocLang (0378–0386) — 19/12/2026

Verificación web a nivel de resumen. Estado: propuestas pendientes de aprobación; nada aplicado. Los bloques «Concepto del autor», «★ Propuesta del autor» y «★ Debate abierto» no se tocan sin aprobación expresa.

## Verificado
- ARC-AGI-3: lanzado el 25/03/2026; el artículo (arXiv 2603.24621, v2 17/04/2026) afirma que los humanos resuelven el 100 % de los entornos y que los sistemas de frontera puntúan por debajo del 1 % (Gemini 3.1 Pro 0,37 %, GPT-5.4 0,26 %, Claude Opus 4.6 0,25 %). Es obra de la ARC Prize Foundation; Chollet es cofundador y diseñador.
- Dahmani y Bohbot 2020 (Sci Rep 10:6310): existe; mayor uso de GPS se asocia a peor memoria espacial en navegación autoguiada y, en la muestra longitudinal, a un declive más acusado de la memoria espacial dependiente del hipocampo.
- Klopfer / Shein (CACM, 2024): experimento de aula con Fortran, ChatGPT / Code Llama / Google; el grupo ChatGPT «no recordaba nada y todos fallaron», mitad del grupo de Code Llama aprobó, todo el grupo de Google aprobó. Coincide con el manual, incluida la cautela (anécdota de una entrevista).
- Dell'Acqua et al.: 758 consultores de BCG; +12,2 % de subtareas, ~25 % más rápido; fuera de la frontera, −19 puntos porcentuales de acierto. Publicado en Organization Science (marzo de 2026, doi 10.1287/orsc.2025.21838).
- DocLang: existe. El 9/06/2026 la LF AI & Data Foundation anunció el DocLang Specification Working Group, fundado por IBM, NVIDIA y Red Hat con ABBYY y HumanSignal como contribuyentes.
- Remisiones internas: §6.3b, §7.3, §9.6 («La preferencia fabricada»), §13.10.2 y §14.2b existen.

## Propuestas
- F1 (0382, GPS): «menor activación del hipocampo (Dahmani & Bohbot, 2020)». El estudio es conductual (tareas de navegación virtual), sin neuroimagen. Proponer «peor memoria espacial en navegación sin ayuda, y un declive mayor en quienes más usaron GPS durante el seguimiento (memoria espacial que depende del hipocampo)». La frase «cuando el GPS falla, la desorientación es mayor en los habituales» es una paráfrasis sin fuente: sustituir por «navegación autoguiada sin GPS».
- F2 (0382, Dell'Acqua): «un 19% menos» → «19 puntos porcentuales menos»; añadir la versión publicada (Organization Science, 2026) junto al documento de trabajo WP 24-013.
- F3 (0380, ARC-AGI-3): «(Chollet, marzo 2026)» → «ARC Prize Foundation, marzo 2026»; «frente al 100 % de los evaluadores humanos» → «frente a un 100 % de entornos resueltos por humanos»; añadir «fecha de corte: marzo 2026; comprobar la tabla vigente». Esto afecta a un bloque «Concepto del autor»: solo la redacción factual, no la hipótesis.
- F4 (0386, DocLang): la sección nunca dice qué es DocLang ni de dónde procede. Proponer una frase con fuente tras el primer párrafo: «DocLang es una especificación abierta de documento “nativo para IA”, impulsada desde junio de 2026 por un grupo de trabajo de la LF AI & Data (IBM, NVIDIA, Red Hat; ABBYY y HumanSignal contribuyen); aún está en desarrollo». Es un bloque «★ Debate abierto»: requiere aprobación expresa.
- F5 (0386, tabla de «tres instancias documentadas»): solo la fila de Boeing 737 MAX lleva fuente (JATR, 2019); ERP y la tercera fila no la llevan, y «Cuando la FAA pidió el razonamiento, Boeing entregó requisitos» no está en el JATR tal como se cita. Proponer: marcar ERP y la tercera fila como «ilustración del autor» y citar el JATR solo para lo que contiene, o retirar la frase de la FAA («no verificada»). Pendiente: leer el JATR si se quiere mantener.
- F6 (0378): «2 capítulos + glosario» y «glosario extendido de 60+ términos»: el Módulo 5 contiene un solo capítulo (20) y el glosario tiene 111 términos. Proponer «1 capítulo + glosario» y «111 términos».

## Pendientes de fuente original (sin resolver)
- Romasanta, Thomas y Levina (HBR, marzo de 2026): ya marcado en el manual como contrastado solo con Fortune.
- Rundell (The Guardian, 8/08/2026), Strömberg, Lei y Wu (CEPR DP 21577), Shaw y Nave (SSRN 6097646), Shen y Tamkin (arXiv 2601.20245), Parra-Moyano et al. (IMD / HBR, julio de 2025): ya con matices de fuente en el texto; no se han releído hoy.
- §20.5 y §20.6: casos «auditados» y «conteo sin método» (agosto de 2026) son material propio del autor; no se pueden verificar externamente.

## Aplicado (19/12/2026)
F1, F2, F3 y F6 aplicadas en 0382, 0380 y 0378. F5: se marcan como «no verificada» las filas de historia clínica electrónica y Boeing en 0386 (la fila ERP ya lo estaba). F4 aplicada tras aprobación expresa del autor (18:07): frase con la fuente de la LF AI & Data en el primer párrafo de 0386. Sin regenerar index.html.

## F5, segunda pasada: tabla «tres instancias» de §20.x (19/12/2026, tras subir el autor el PDF del JATR)
Método: JATR leído en texto extraído del PDF original (Final_JATR_Submittal_to_FAA_Oct_2019.pdf); JAMA Netw Open y Van Stijn y Wensley a nivel de resumen web.
- Boeing 737 MAX: el JATR documenta F4.2-A y F4.2-B (p. 24: descripción de MCAS fragmentada en varios documentos y no visible de forma directa a la FAA), F4.3-A (pp. 24-25: «The FHA information that is delivered to the FAA is the FHA summary»; los detalles y supuestos importantes quedan en hojas de coordinación internas de Boeing), O8.4-A (p. 39: los supuestos de las hojas de coordinación «are not directly visible to system-level requirements») y F1.1-E (p. 8: énfasis en cumplir requisitos individuales sin apreciar las razones de seguridad). No contiene que la FAA pidiera el razonamiento y Boeing entregara requisitos, ni que «no hubiera campo para la duda». F6.12-A (p. 35): supuestos de Boeing «not warranted».
- Historia clínica electrónica: la cifra existe y es mejor que la del texto: Steinkamp, Kantrowitz y Airan-Javia, JAMA Netw Open 2022;5(9):e2233348: el 50,1 % de las palabras de 104 millones de notas (Penn Medicine, 2015-2020) estaba duplicado de notas previas del mismo paciente; 33 % en 2015 y 54,2 % en 2020. El periodo «2009–2018» del encabezado no coincide con el del estudio; la frase «el médico dejó de escribir la duda» es interpretación del autor, no un hallazgo del estudio.
- ERP: Van Stijn y Wensley (2005), «ERP's best practices and change: an organizational memory mismatch approach», ECIS 2005, existe. No sostiene que «solo consultores podían leer el sistema»; sí documenta desajustes entre la memoria del ERP y la de la organización, trabajos alternativos sin documentar y la excusa principal «the ERP system said so» (caso Electro).
Estado: reescritura de las tres filas propuesta al autor; pendiente de aprobación expresa (bloque ★ Debate abierto).

Aplicado (19/12/2026, 18:11, aprobación expresa del autor): las tres filas de la tabla de 0386 reescritas según lo anterior; se retira la marca «cita no verificada» del ERP (verificación a nivel de resumen) y la del JATR (leído en el PDF original).
