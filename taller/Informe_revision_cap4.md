# Informe de revisión del Cap. 4 (trazabilidad) — 11/12/2026

Estado: **solo lectura y verificación; el manual NO se ha tocado.** Propuestas pendientes de aprobación del autor (se aplicarían como v215).
Fragmentos revisados: 0083–0095 (§4.1–§4.7b, widget de §4.6, recuadros, caso con fecha, lección del mundo real). Se verificó contra fuentes el 11/12/2026.

## A. Errores o afirmaciones que ya no se sostienen

**A1. §4.7b «Un caso con fecha: cómo escala Anthropic el marcado en Claude» está desactualizado (el más importante).**
El texto, redactado el 20/08/2026 y «no reverificado en octubre», dice que ningún modelo Claude seleccionable cumple la condición posterior al 2 de agosto, que los anteriores recibirán marcado «en algún momento» sin fecha, que la API de detección «no existe todavía» y que el despliegue es global. A 11/12/2026 la página de soporte de Anthropic (support.claude.com, «How Claude marks AI-generated content», «Updated this week», sin fecha de publicación) dice:
- Modelos posteriores al 2/08/2026 marcan desde el lanzamiento, y **se añadió soporte a modelos anteriores** (lista actual: Fable 5.2/5.1/5, Mythos 5.2/5.1/5, Opus 5.5…3, Sonnet 5.5…4.5, Haiku 5.5/4.5). Sin fechas de la adaptación.
- **Detección:** no hay API pública; hay una *private preview* para organizaciones elegibles (reguladores, fuerzas de seguridad, medios, verificadores, investigadores, educación, sociedad civil UE) y empresas seleccionadas, más un «Claude Content Checker» gratuito para credenciales de contenido en archivos.
- Algunos modelos (marcados con daga) pueden no mostrar la marca de texto si `temperature`, `top_p` o `top_k` no son los valores por defecto.
- Se aplica en todo el mundo.
Consecuencia: la frase «mientras dure esta ventana, todo lo que Claude genera queda sin marcar y sin forma de comprobarlo» es **falsa a hoy**. Propuesta: reescribir el recuadro con fecha de verificación (11/12/2026), conservando solo la mecánica estable (marca débil en texto factual, C2PA frágil) y marcando lo demás como estado a fecha. Mover el recuadro a una página volátil si no lo está (hoy está en el frag 0095, no en `volatil/`) y comprobar que `test_volatil` lo cubra. Ojo con el CLAUDE.md del repo: la propia redacción cita a Claude, así que conviene afirmar solo lo que dice la página oficial.

**A2. §4.7 «certificados del orden de 300 $/año» y «lista muy corta» — sin fuente y probablemente obsoleto.**
No encontré fuente para 300 $/año. Lo verificable: el programa de conformidad de C2PA exige que el producto pase la conformidad para obtener certificado de una CA de la Trust List; **las tarifas las fijan las CA** (FAQ de C2PA). SSL.com ofrece desde mayo/junio de 2026 un *Free Tier*: un certificado de nivel 1, válido un año, con 10.000 sellos de tiempo/año, para productos con registro de conformidad. Propuesta: retirar la cifra, y decir que el coste lo fija cada CA, que existe al menos una oferta gratuita (SSL.com, 2026) y que el verdadero filtro es la conformidad del producto, no el precio. La tesis del «portero» puede mantenerse reformulada (el portero es la conformidad, no el dinero) y marcarse como lectura del autor.

**A3. §4.3 «GPT-4 de enero y GPT-4 de septiembre pueden comportarse de forma diferente» — sin fuente.** Hay fuente buena y no citada: Chen, Zaharia y Zou, «How is ChatGPT's behavior changing over time?» (arXiv:2307.09009, v3 31/10/2023): comparan GPT-4 de marzo y junio de 2023; p. ej. identificación de primos 84 % → 51 %. Propuesta: sustituir «enero/septiembre» (ejemplo inventado) por «marzo/junio de 2023» con esa cita y el matiz de que es una sola tarea y un solo periodo.

**A4. §4.3 «incluso con temperatura 0, el hardware paralelo introduce no-determinismo residual» — causa mal atribuida. (LEÍDO el original completo, 11/12/2026.)**
He, H. y Thinking Machines Lab, «Defeating Nondeterminism in LLM Inference», Thinking Machines Lab: Connectionism, 10/09/2025 (doi 10.64434/tml.20250910). Lo que dice el artículo:
- La hipótesis «concurrencia + coma flotante» (orden de llegada de hilos, sumas atómicas) **no** explica el fenómeno: en el paso hacia delante típico de un LLM «no hay una sola suma atómica», y el propio paso hacia delante es determinista de ejecución en ejecución (*run-to-run deterministic*).
- La causa es la **falta de invarianza al tamaño del lote** (*batch invariance*): los núcleos (RMSNorm, multiplicación de matrices, atención) cambian la estrategia de reducción según el tamaño del lote, y el tamaño del lote depende de la carga del servidor, que es impredecible para el usuario. Textual: «the primary reason nearly all LLM inference endpoints are nondeterministic is that the load (and thus batch-size) nondeterministically varies». No es exclusivo de GPU: también ocurre en CPU y TPU.
- Medición: Qwen3-235B-A22B-Instruct-2507, prompt «Tell me about Richard Feynman», 1.000 completions a temperatura 0 con 1.000 tokens: **80 completions distintas**, la más frecuente 78 veces; idénticas durante los primeros 102 tokens; en el token 103, 992 generan «Queens, New York» y 8 «New York City». Con sus núcleos invariantes al lote, las 1.000 son idénticas.
- Coste: en su servidor de prueba (Qwen3-8B, 1.000 secuencias de 90–110 tokens) 26 s con vLLM por defecto, 55 s con la versión determinista sin optimizar y 42 s con atención mejorada. Es una demostración (vLLM con FlexAttention), no una configuración de producción de proveedores.
Propuesta de redacción para §4.3: «Incluso con temperatura 0 las API no son deterministas en la práctica: el resultado de tu petición depende del tamaño del lote con que se procesó, que varía con la carga del servidor (He y Thinking Machines Lab, 10/09/2025; con 1.000 repeticiones del mismo prompt obtuvieron 80 salidas distintas en un modelo de 235 B). Es una propiedad del servicio, no un error tuyo ni del hardware.» Consecuencia de diseño que ya sostiene el capítulo: registrar la salida, no confiar en reproducirla.

## B. Verificado: se mantiene

- **Pitenin (arXiv:2608.07069), nota «Matiz (2026-10)» de §4.3: las cifras son correctas.** 96 consultas, 2.208 respuestas, siete días, cuatro sistemas. Jaccard misma consulta 0,45 Gemini / 0,40 Perplexity / 0,29 OpenAI / 0,22 Claude (=0,22–0,45 ✔). Claude tenía el presupuesto limitado a dos búsquedas y lo agotaba en el 97,6 % de las ejecuciones ✔. Retest a dos semanas, 144 ejecuciones, Jaccard agrupado 0,375, comparable a la repetición del mismo día ✔. OR 1,70 → 0,84 tras corregir el emparejamiento de nombres ✔ (nulo, p ajustada 0,25). *Mejora opcional:* el artículo declara que el estudio fue financiado y realizado por Norly, empresa que vende herramientas de visibilidad en IA para hostelería, y que el diseño estaba preregistrado; conviene añadirlo en una línea (transparencia de fuente). Ojo: la cifra «top-20 Jaccard 0,33–0,54» del resumen es entre motores, no misma consulta; el manual usa la correcta.
- **Liang et al. (Patterns 2023), §4.7:** más de la mitad de los ensayos TOEFL (91, de un foro chino) clasificados como IA: tasa media de falsos positivos 61,2–61,3 % con siete detectores; el 97,8 % fue marcado por al menos un detector; redacciones de 8.º curso de EE. UU. casi sin error; menor perplejidad en los marcados. ✔ Opcional: añadir «91 ensayos, siete detectores, 61 %» para cumplir el no-sobreclaim (cifra + fuente), y matizar que es una muestra pequeña de un único foro (2023).
- **Marca de agua menos eficaz en texto factual:** la documentación de Google (SynthID Text) lo dice textualmente («less effective on factual responses, as there is less opportunity to augment generation without decreasing accuracy») ✔. Se puede citar esa página en vez de dejar la afirmación sin fuente.
- **RAND:** existe el comentario «Overpromising on Digital Provenance and Security» (junio 2025) que argumenta que C2PA depende del cumplimiento extremo a extremo y que el contenido puede quedar con credenciales inválidas o ausentes ✔. El manual dice «análisis de RAND» sin enlace: añadir título, año y URL.
- **Anexo III del AI Act (§4.6 y widget):** empleo (4(a)), solvencia crediticia (5(b), con exclusión de detección de fraude), justicia (8(a)), aplicación de la ley (6) ✔. Consecuencia para el widget de §4.6: ver C1.
- Caso «180 casos/hora» (Cap. 14.2): coincide con el fragmento del Cap. 14 (0324); la referencia cruzada es coherente.

## C. Pendientes y observaciones menores

- **C1. Widget de §4.6 (`11-vr46w72.js`):** clasifica «Selección de personal (screening CV)» como riesgo **medio** y «Scoring de crédito básico (pre-filtro)» como medio. Con el Anexo III ambos son **alto riesgo** (empleo 4(a); solvencia 5(b)). La matriz del manual mide verificabilidad/reversibilidad, no categoría legal, así que no es un error de lógica, pero el lector puede leer «medio» como «no regulado». Propuesta: añadir en el detalle una nota «Ojo: nivel de control ≠ categoría legal; ambos casos figuran en el Anexo III del AI Act (alto riesgo)» o mover esos dos casos. Decisión del autor.
- **C2. §4.5 «Es el GDPR del dato, pero para los modelos»:** analogía floja (el AI Act no es una norma de protección de datos y el GDPR sigue aplicando). Propuesta: «Es un marco de producto y de procesos, no de datos personales; el RGPD sigue aplicándose en paralelo».
- **C3. §4.5, registros (Arts. 12, 19, 26):** el texto del capítulo cita el requisito de registro; no se verificó contra el articulado ni contra el Digital Omnibus (jul. 2026). Se dejó sin cambios; verificar junto a la página volátil `ai-act` cuando se trate el Cap. 16.
- **C4. §4.7b, afirmación «Art. 12 y Art. 15 exigen documentar métricas de rendimiento»:** el Art. 12 trata del registro de eventos (logging) y el Art. 15 de exactitud, robustez y ciberseguridad (declaración de niveles de exactitud en las instrucciones de uso). Está formulado de forma algo amplia; convendría ajustar: «Art. 12 (registro de eventos) y Art. 15 (niveles de exactitud declarados)». Sin verificar con el texto oficial en esta sesión.
- **C5. Objetivo del Cap. (0083):** dice «5 puntos de pérdida de linaje» pero el cuerpo enseña una cadena de 5 elementos, no 5 puntos de pérdida identificados como tales. Propuesta: o numerar explícitamente los 5 puntos en §4.1/§4.2 o reformular el objetivo.
- **C6. §4.4 (catálogo de campos):** sin fuente. Es una propuesta de diseño; si es del autor, etiquetarla como ★ Propuesta del autor o citar el estándar de referencia (p. ej. model cards / OpenLineage) si procede.
- **C7. Caso 1-3 (Lab. de errores):** usa `text-embedding-ada-002` como «modelo inglés general». OpenAI no lo describe así: su anuncio de enero de 2024 da MIRACL 31,4 % (ada-002) → 44,0 % (3-small), y 3-large 54,9 %. Mejor decir «modelo con rendimiento multilingüe bajo (MIRACL 31,4 %, OpenAI, 25/01/2024)». Además, hoy el ejemplo sugiere un modelo que ya no es el recomendado. Los números del caso (Recall@5 0,72 / 0,05) son ilustrativos: etiquetarlos como tales («caso ilustrativo, cifras inventadas») si no lo están ya.
- **C8. Casos del Lab. 1-1…1-4:** Faithfulness 0,91 / 0,88 y Recall@5 0,72 → 0,05 son cifras de casos sintéticos; confirmar que el recuadro dice que son ilustrativos. Los resultados medidos de este proyecto (Belebele, faithfulness con descomposición, calibración, v212–v214) podrían enlazarse desde el Caso 1-3 (embedding multilingüe: MiniLM 0,526 MRR@10 en español frente a 0,929 de e5-base) como evidencia real, ya documentada en §2.4b.

## D. Sin verificar (se deja como está, sin tocar)

- Detalles del Digital Omnibus y del Art. 50 más allá del recuadro A1.
- «Deployer/proveedor» en §4.5 (el texto remite a §16.2; coherente con el AI Act pero no releído en el articulado).
- Código Text-to-SQL de §4.7b: no ejecutado en esta sesión (requiere Ollama en el host). Es ejecutable en teoría; el punto de seguridad (solo SELECT, límite de filas) está descrito pero **el código de ejemplo no lo aplica** (ejecuta cualquier SQL). Propuesta: añadir una comprobación mínima (`sql.lstrip().lower().startswith("select")`, conexión de solo lectura) o decir explícitamente que es ilustrativo.

## E. Lo que está bien

- Marcas de agua y C2PA: la mecánica general y la distinción entre procedencia y veracidad.
- La sección «Procedencia declarada» (§4.7b) está correctamente etiquetada como ★ Propuesta del autor y referenciada a §2.5.4 y §13.6.
- La nota Pitenin es un buen ejemplo de no-sobreclaim (límites explícitos).

## F. Plan propuesto (v215), si el autor aprueba

1. A1 (reescribir caso con fecha, fecha de verificación 11/12/2026) — prioridad alta.
2. A2, A3, A4 (retirar 300 $, citar Chen et al., corregir causa del no-determinismo tras leer a Thinking Machines).
3. B opcional (Norly, cifras de Liang, enlace RAND y Google SynthID).
4. C1, C2, C4, C5, C7 (retoques cortos).
5. Sin cambios: D.
Procedimiento: copia de la versión anterior a `archivo/`, subir `edicion.json`, CHANGELOG, README, `taller/Registro_manual_v214_a_v215.md`, build con permiso de borrado, tests, commit local. Sin push.
