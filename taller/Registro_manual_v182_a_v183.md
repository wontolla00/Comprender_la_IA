# Registro v182 → v183 (06/12/2026)

**Qué se hizo.** §21.8 (Mapa OWASP Top 10 para aplicaciones LLM, 2026): la tabla lleva ahora LLM01–LLM10 en el orden oficial (LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling). Se reescribió el «Matiz» (ahora 2026-12) y se corrigió la fecha de la lista en el matiz y en la bibliografía. Copia de la v182 en `archivo/Comprender_la_IA_2026_v182.html`.

**Origen.** Infografía de Sagar Patil («OWASP Risks in a Chatbot Application», dic. 2026), descartada como fuente (no se cita) pero cuya numeración permitió cerrar el pendiente de los identificadores LLM04–10 (Triaje `2026-12-06 (e)`, CI-OW-1).

**Verificado.**
- README del repositorio GenAI-LLM-Top10 del proyecto OWASP (canónico): «Current release: 2026 — published August 4, 2026»; lista los diez identificadores y nombres tal como figuran ahora en la tabla. Coincide con la numeración del post y con el análisis de Invicti (5/8/2026).
- Cambios de posición (Excessive Agency del 6 al 3, Supply Chain del 3 al 4, etc.) y renombre de System Prompt Leakage (LLM07:2025) a Hidden Context Exposure: solo en fuente secundaria (Invicti); el README no los da.

**Corrección por escrito.** Hasta v182, §21.8 y la bibliografía decían que OWASP presentó la lista «el 1 de septiembre de 2026». La fecha de publicación es el 4 de agosto (README; la página del recurso en genai.owasp.org figura con fecha del 3 de agosto y la prensa especializada la cubría el 6). El 1 de septiembre es la fecha de un comunicado de prensa que anunciaba además el Agent Control Standard. La fecha exacta de ese comunicado no se ha confirmado (la URL dice 1 de septiembre; el texto, otro día de septiembre), por eso el manual dice «septiembre de 2026».

**Sin verificar.** El texto de cada entrada de la lista 2026 (solo se leyó el índice del README) y las posiciones de 2025. Las notas de investigación de la CSA y de Akamai que usó el matiz anterior no se han vuelto a abrir.

**Pendiente.** Contrastar la columna «En qué consiste» y el «Dónde en el manual» de LLM04–LLM10 con el texto oficial de cada entrada (hoy son paráfrasis del manual).
