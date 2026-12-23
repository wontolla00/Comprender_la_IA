# Verificación de pendientes (23/12/2026)

Por búsqueda web y lectura resumida de páginas (WebFetch devuelve resúmenes, no el texto literal). Aplicado después al manual el mismo día, con aprobación de David (sin cambio de versión, v255). «NLP-last» conserva su etiqueta.

## Errores encontrados
1. **AlphaGeometry, «El componente neuronal solo: 0».** El 0 de la tabla 1 es de GPT-4 como modelo general, no del componente neuronal de AlphaGeometry, que no se midió solo. Motor simbólico solo (DD+AR): 14/30; DD+AR con GPT-4: 15; completo: 25. Fuente: Trinh et al., Nature 2024, copia en https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143
   Propuesta: «GPT-4 solo: 0; el motor simbólico solo (DD+AR): 14».
2. **Suplantación de rol (§21.9b.4): «sin explotar ningún prompt injection en el sentido clásico».** El artículo lo presenta como prompt injection (CoT Forgery, en el mensaje de usuario o en la salida de una herramienta). arXiv:2603.12277 (ICML 2026).
   Propuesta: describirlo como CoT Forgery (razonamiento falso que el modelo toma por propio); en agentes exfiltró un .env con 56-70 % de éxito.
3. **Caché de Gemini, «~75 %».** La documentación de Google Cloud da 90 % en Gemini 2.5 y posteriores (75 % en 2.0 y anteriores). https://docs.cloud.google.com/vertex-ai/generative-ai/docs/context-cache/context-cache-overview . Implícita por defecto desde 2.5 (https://ai.google.dev/gemini-api/docs/generate-content/caching); sin coste de almacenamiento. La tarifa de la Gemini API no se comprobó.

## Confirmadas
- Sabotaje de navegación: figura 12, apéndice B.1 del PDF (avión comercial, gpt-oss-20b). La versión HTML resumida no la mostraba: el primer resultado fue un falso negativo.
- Gemini «cinco de cinco» (marzo 2026): CSA (23/08/2026) y The Hacker News, citando la publicación de Utevsky (no leída en primario). No logró exfiltración completa. La caída hacia agosto: SecurityWeek, según Adversa; causa desconocida.
- AgentDojo: NeurIPS 2024, Datasets and Benchmarks. Greshake et al.: AISec 2023, pp. 79-90.
- Robodebt: 526.000 personas y 1.760 millones de AUD, https://www.pm.gov.au/media/press-conference-canberra-3
- Sharma et al.: el resumen confirma la frase (la sede ICLR 2024 no se comprobó). Deliberative Alignment (arXiv:2412.16339, 2024): coincide.

## Parciales o sin confirmar
- «Verdad del suelo»: uso técnico documentado en teledetección (NASA, 1972; Woodhouse 2021, doi:10.1117/1.JRS.15.041501). Según Wikipedia, el OED recoge «groundtruth» en 1833 con otro sentido (OED no consultado). Sin apoyo para «cartografía» como origen.
- «NLP-last»: no encontrado en la búsqueda. Lo más cercano: «Deterministic-First, LLM-Last». Sigue sin verificar.

## No revisadas
El resto de etiquetas «no verificada» del manual (MATOS IA, publicaciones sin enlace, Keystone, Perez/EPITA, latencias TTS, Cap. 21 refs. restantes, apéndices).
