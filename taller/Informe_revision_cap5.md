# Informe de revisión del Cap. 5 (cómo funciona un LLM por dentro) — 16/12/2026

Estado a 16/12/2026: informe redactado en solo lectura; después aplicado por tandas: **tanda 1 → v220, tanda 2 → v221, tanda 3 (puntos 13–15) → v222** (ver `Registro_manual_v219_a_v220.md`, `v220_a_v221.md`, `v221_a_v222.md`). Pendiente de decisión del autor: puntos 12 (mover cajas de §5.2) y 16 (dividir el capítulo).
Base: `index.html` v219. Texto del capítulo extraído del HTML construido (≈ 20.000 palabras visibles, sin el código de los ejemplos), leído de principio a fin. Fragmentos: `0103`–`0128` en `manual/src/frag/` y `0124`–`0127` (+ §5.7g) en `manual/src/volatil/modelos/`. Fuentes consultadas el 16/12/2026 con una herramienta de lectura web que resume; lo que solo se vio en el resumen de una página está marcado.

No se han tocado las secciones ★ (§5.5e, la nota del autor de §5.7b, el concepto «el precio de la sorpresa» de §5.7d).

## Veredicto
El capítulo cumple lo que promete en el núcleo (§5.0–5.7) y tiene mucho material sólido y bien fuente-dado (Orca, vLLM, Chinchilla, DeepSeek-V3 node-limited routing, Qwen3-30B-A3B, aritmética de H100). Pero tiene **cuatro errores técnicos que contradicen las fuentes primarias** (Mixtral, Qwen/YaRN, outliers de cuantización, LongBench v2), **una afirmación repetida en cuatro sitios que contradice lo medido en §4.3** (temperatura 0), y **varias cifras sin fuente ni fecha**. Estructuralmente sigue siendo el capítulo más denso del manual (índice 0,78; el salto de volumen de 3× ya señalado en `densidad-capitulos.md`).

## A. Errores confirmados contra la fuente primaria

**A1. Mixtral 8×7B no usa ventana deslizante.** La tabla de §5.2b.4 dice «GQA + SWA + MoE» y §5.5c lista «Mistral 7B/8×7B» entre los modelos con SWA. El `config.json` de Mixtral-8x7B-v0.1 en Hugging Face dice `sliding_window: null`, `max_position_embeddings: 32768`, `num_key_value_heads: 8`: atención densa con GQA y 32K. (Fragmentos 0104, 0117, y la fila de Mixtral en `volatil/modelos/0124`.)

**A2. Qwen 2.5 y YaRN.** La tabla de §5.5d.4 dice «Qwen 2.5: 32K → 128K, fine-tuning "incorporado en el preentrenamiento"». La ficha oficial de Qwen2.5 dice lo contrario: el `config.json` entregado es de 32.768 tokens y YaRN es un bloque `rope_scaling` (`type: yarn`, `factor: 4.0`) que se añade **en inferencia** para pasar de 32.768 a 131.072; vLLM solo soporta YaRN estático, de modo que puede afectar a textos cortos. (Fragmento 0120.)

**A3. Los «outliers» de cuantización están en las activaciones, no en los pesos.** §5.7c.2b dice «aproximadamente el 0,1 % de las dimensiones ocultas concentra valores hasta 20 veces mayores que el resto de la matriz de pesos (Dettmers et al.)». El paper (LLM.int8(), arXiv 2208.07339, leído el texto) los sitúa en **los estados ocultos durante la inferencia**: magnitudes hasta 20× mayores en ~25 % de las capas, ≈ 0,1 % de las dimensiones de característica, concentradas en unas pocas (≤ 7). Releído el 16/12/2026 (texto completo, §1, §4.1, tabla 4): «hasta 20×» es la cifra del paper (una segunda opinión externa dio «50–100×»; no aparece en lo que leí y no se adopta). Matiz: el «25 % de las capas» es el umbral de definición de outlier; a partir de 6,7B afectan al 100 % de las capas y se concentran en ≤ 7 dimensiones (≈ 0,1–0,2 % de 4.096). El objeto («matriz de pesos») es lo que está mal. Es lo que explica por qué AWQ se llama *activation-aware*. (`volatil/modelos/0125`.) Además «se diferencian únicamente en en qué punto» tiene una errata («en en»).

**A4. LongBench v2.** §5.5b dice que, «recogido en el AI Index Report 2026 de Stanford», los expertos humanos obtuvieron 53,7 % en 15 minutos y «el mejor modelo alcanzó 57,7 %». Según el abstract del paper (arXiv 2412.15204, dic. 2024/ene. 2025): humanos 53,7 %; el mejor modelo **en respuesta directa 50,1 %**; **o1-preview, con razonamiento largo, 57,7 %**. Son resultados de hace dos años (modelos de 2024). Contrastado el 16/12/2026: el capítulo 2 del AI Index 2026 sí recoge 57,7 % (mejor modelo, sin nombrarlo) frente a 53,7 % humano, citando a Bai et al. 2025; la atribución del manual al AI Index no es un error, pero no distingue respuesta directa de razonamiento largo ni cita la fuente primaria. Con modelos de 2026 el argumento («margen estrecho») puede haber cambiado. §5.5e.1 remite a este recuadro. (Fragmento 0116.)

**A5. MLA y el «5–13×».** §5.2b.4, §5.5c y el glosario dicen que MLA reduce la caché KV «5–13×» frente a «MHA estándar». El abstract de DeepSeek-V2 (arXiv 2405.04434) dice **−93,3 % frente a DeepSeek 67B** (≈ 15×), y DeepSeek 67B no es MHA estándar (usa GQA). La cifra «5–13×» no tiene fuente. Además el recuadro de §5.5c hace «KV = d × n_heads = 4096 × 32 = 131K por token» (aritmética que no corresponde: la caché guarda K y V, 2 × n_cabezas × d_cabeza por capa). (Fragmentos 0104, 0117, 0119.)

**A6. QLoRA.** §5.7.4 dice «puede hacerse en GPU de 24GB» y «fine-tuning de modelos de 7B–70B». El abstract de QLoRA (arXiv 2305.14314) dice **65B en una sola GPU de 48 GB**; no da cifra para 24 GB. (Fragmento 0123.)

**A7. Ollama y FlashAttention: la sospecha no se confirma.** Comprobé la FAQ de Ollama: «usa Flash Attention automáticamente cuando el backend y los dispositivos lo soportan» (y `OLLAMA_FLASH_ATTENTION=1/0` lo fuerza o apaga). El manual acierta en eso. Lo único discutible es «no es algo que configures — está en el modelo o no está»: es una propiedad del motor, no del modelo (existe `OLLAMA_FLASH_ATTENTION`, y `attn_implementation` en transformers). Menor.

**A8. DeepSeek-V4: fecha e identificador.** El paper existe con ese título y las cifras de §5.5c/§5.7d (27 % de los FLOPs por token y 10 % de la caché KV frente a V3.2 a 1M de tokens) coinciden con el abstract, pero la página devuelve fecha de envío 2026-04-26 mientras el identificador `2606.19348` apunta a junio de 2026, y el manual dice «abril 2026» en §5.7d y «2026» en §5.5c. Hay que releer el identificador en vivo. Las cifras son de la variante **V4-Pro**, no de «DeepSeek-V4» a secas. (`volatil/modelos/0126`, 0117.)

## B. Errores probables que NO he podido cerrar (hay que verlos antes de tocar)
- **Llama 3 «128K»** (tabla 5.2b.4 y §5.5d): por lo que sé, Llama 3 de abril de 2024 tenía 8K y los 128K llegaron con Llama 3.1; verificar en la ficha de Meta. **GPT-2 «2K»** en la misma tabla: GPT-2 tenía 1.024 (GPT-3, 2.048); verificar.
- **Mistral 7B «capas alternas, algunas SWA y otras globales»** (§5.5c): según el abstract usa SWA y GQA, pero no dice si alterna; mi lectura es que alterna Gemma 2 (como dice la propia tabla) y que Mistral 7B aplica SWA en todas las capas. Leer §2 del paper.
- **Destilación** (§5.7c.3): el texto explica la destilación por *soft targets*, pero sus ejemplos no encajan: por lo que sé, las R1-distill se obtienen por fine-tuning sobre muestras generadas por R1 (la página que consulté no lo confirma) y Phi-3 se entrena con datos web filtrados y sintéticos; «teacher: GPT-4» no tiene fuente; «rinde como un 7B de 2023» tampoco.
- **KV de la tabla de §5.5c.1** (4K → 0,5 GB; 1M → ~120 GB): corresponden a un modelo de 8B con GQA de 8 grupos (128 KB/token, cálculo propio con las dimensiones de Llama 3 8B), no a «MHA estándar» (Llama 2 7B con MHA: 512 KB/token, 2 GB a 4K). La columna «Solución» (GQA → GQA+SWA → MLA) mezcla el problema y el remedio. El frase «doblas el contexto, cuadruplicas el cómputo **y la memoria**» solo vale para la matriz de atención sin FlashAttention; la caché KV es lineal (como muestra la propia tabla). Las razones ×64/×1.024/×62.500 sí cuadran (comprobado).
- **§5.7e, Groq:** la tabla presenta «LPU (Groq)» sin matiz; en diciembre de 2025 Nvidia anunció con Groq un acuerdo de licencia no exclusiva (≈ 20.000 M$ según prensa). Solo vi titulares; añadir nota fechada tras leer la fuente primaria. La frase «la NPU y la LPU los meten [los pesos] directamente en el chip» es cierta para la LPU, no para las NPU de portátil/móvil, que leen de la DRAM compartida.
- **TRL (§5.7.7):** el manual recomienda `DataCollatorForCompletionOnlyLM` «en 2025». La página actual de TRL describe `completion_only_loss` y `assistant_only_loss` en `SFTConfig` y no menciona ese colador. Actualizar con fecha y comprobar contra el código. No he ejecutado el ejemplo 05 (necesita GPU y descarga de modelos).

## C. Contradicciones internas
**C1. Temperatura 0 «siempre la misma alucinación, con perfecta consistencia».** Aparece en §5.4 (0112), en el cap. 0 (0023, dos veces; 0031 y §0.4.6) y §5.5b dice «hace la respuesta determinista… de forma reproducible» (0116) y, en la tabla de la misma sección, «alta variabilidad incluso a temperatura 0». §4.3 (v215) ya documenta lo contrario (He y Thinking Machines: 80 salidas distintas en 1.000 repeticiones a T = 0); ver también el recuadro de volatilidad medida de §4.3 (v219). Es la corrección con más alcance: toca cuatro fragmentos y dos capítulos.
**C2. «Sesgo posicional inherente a la arquitectura» (§5.5b) frente a la nota de actualización, que dice «No lo es [una propiedad invariante de la arquitectura]».** Y en el propio párrafo se dice que es un sesgo aprendido del corpus. Se contradice en tres frases.
**C3. «Hay que diseñarlo con dos precauciones»** (nota de §5.5b): solo hay una precaución (repeticiones); el segundo punto es una regla de lectura del resultado. Falta una o sobra la cuenta.
**C4. Objetivos y Resultado.** El tercer objetivo dice «Comparar SFT, LoRA y RLHF…» y RLHF no se trata en el capítulo (está en §9.6); tampoco aparece en el recuadro «Resultado». El mapa dice «tres niveles» y lista cinco grupos.
**C5. LoRA «1–10 % de parámetros entrenables»** (tabla de §5.7.4) frente al ejemplo del recuadro siguiente (16 M → 64 K, ≈ 0,4 %).
**C6. §5.7.2 («500 ejemplos son suficientes») frente a §5.7f.2** (pocos cientos de ejemplos «reproducen el error de Gopher en miniatura»). La analogía con Gopher (reparto de cómputo) no es un resultado sobre sobreajuste; es una heurística del autor presentada como derivada de las leyes de escalado.
**C7. «La sección 5.5 explica que Llama 3 tiene 128K… tabla de contextos de la sección 5.5»** (§5.5d): §5.5 nombra GPT-4o, Claude 3.7 y Gemini 1.5 Pro; Llama 3 no sale, y la tabla es de longitudes, no de modelos.

## D. Cifras y casos sin fuente ni fecha (regla de no-sobreclaim)
- §5.5, §5.5c, §5.5d: ventanas de «GPT-4o 128K, Claude 3.7 200K, Gemini 1.5 Pro 1M» sin fecha (modelos de 2024–25 en un manual de diciembre de 2026).
- §5.5b: umbrales 32K/80K, columna «modelos 2025-2026 (Gemini 2.0, Claude 3.7, GPT-4o)»; la propia nota admite que no se ha reverificado con modelos de octubre de 2026. «NIAH evolucionado» no tiene referencia. «Corpus estático pequeño (<50K tokens)»: heurística sin marcar.
- §5.2: «cada cabeza especializada en detectar relaciones sintácticas, semánticas, de referencia, temporales» (sobreclaim: las cabezas se solapan y no tienen un reparto limpio). El recuadro *intent-first* cita una «corriente reciente» sin nombre ni fuente.
- §5.2b.5: «vLLM… hasta 24× throughput» sin decir frente a qué (§5.7d sí lo dice: frente a Hugging Face Transformers).
- §5.7.2: «learning rate 10–1000× menor», «500 ejemplos son suficientes».
- §5.7.3: la distribución «aproximadamente 18 %… de un mes 62 %» es inventada y no se rotula como ilustrativa.
- §5.7.5: «el fine-tuning es la única forma fiable de fijar el comportamiento lingüístico» (sobreclaim: prompt de sistema, ejemplos y salida estructurada también lo fijan).
- §5.7.7: «responderá el doble de veces…», «más de 500 ejemplos, mejora muy notable»; «3 sesiones» (¿épocas?).
- §5.7c.2: columna «Calidad vs bf16» (97–99 %, 85–90 %…) sin fuente ni modelo.
- §5.7e: «hasta 14× de mejora en TTFT… primeros despliegues documentados» sin fuente.
- §5.7f.1: «~20:1 como referencia rápida para juzgar un modelo pequeño y potente» omite que los modelos actuales se entrenan muy por encima de Chinchilla a propósito para abaratar la inferencia (p. ej. Llama 3 8B con 15 billones de tokens, cifra de memoria, sin verificar). Sin esa salvedad la regla puede inducir a error.

## E. Estructura y dificultad
- 20.869 palabras (3× el Cap. 4), 876 palabras por H2, 24 tablas, 15 interactivos, índice de densidad 0,78 (el mayor), según `densidad-capitulos.md` v193.
- El núcleo (§5.0–5.7) son ≈ 4.300 palabras. El **bloque de infraestructura (§5.7d + §5.7e + §5.7g) son ≈ 6.800 (un tercio)** y ya está marcado «Avanzado · Infraestructura»; §5.7d sola ≈ 4.400.
- §5.2 tiene 1.327 palabras y de ellas ≈ 600–700 son las cajas sobre «contexto» (tres altitudes, *intent-first*), que no explican el mecanismo de atención y encajan mejor como recuadro del Cap. 10 o del glosario.
- Mapa del capítulo: «núcleo 5.1–5.7» pero 5.0 también se lee; los grupos del mapa no coinciden con «tres niveles».

## F. Remisiones
Las 21 remisiones salientes (§…) resuelven a un encabezado existente; las 10 entrantes desde otros capítulos (§5.2, 5.2b, 5.5, 5.5b–e, 5.5e.1, 5.7c, 5.7d) también (comprobado por script contra los encabezados del `index.html`). Defectos de forma: «(ver 5.2 más abajo)» en la tabla de las tres altitudes (autorremisión ambigua), «Cap. 5.1-5.7» en §5.7f.2 (debe ser §5.7), y las referencias a §8.7b y §10.9.6 de la nota de §5.5b están en texto plano mientras §13.14.6 es un enlace.

## G. Texto y forma
- **Barras invertidas visibles**: la opción 2 del checkpoint muestra literalmente `Fenómeno \"lost in the middle\"` (0116).
- Erratas: «Inclines» → «Inclinas» (§5.7.3), «Reservalo» → «Resérvalo» (§5.7.6), «sobreajusta: muchos» (punto y coma, §5.7f.2), «en en qué» (§5.7c.2b), «el frase».
- **Notas de proceso en texto del alumno** (según vuestra regla, van al CHANGELOG): «Patrón ya visto en este manual con la cuantización… las variantes concretas quedan fuera hasta que se revisan explícitamente» y «Origen: un post divulgativo… leídos con una herramienta de lectura web que resume» (§5.7d, `volatil/modelos/0126`); «Ninguna… está implementada en HyperRAG» se repite tres veces.

## H. Propuestas
Las agrupo en tandas pequeñas, una versión y un commit por tanda.

| # | Propuesta | Toca texto del autor | Dónde |
|---|---|---|---|
| **Tanda 1 — correcciones factuales verificadas** | | | |
| 1 | Mixtral 8×7B: «GQA + MoE, atención densa, 32K»; quitar de la lista de SWA de §5.5c | Dos celdas y una línea | 0104, 0117, `volatil/0124` |
| 2 | Qwen 2.5/YaRN: «YaRN se activa en inferencia (`rope_scaling`, factor 4); el modelo se entrega en 32K» (vale para Qwen2.5 estándar; Qwen2.5-1M sí tuvo entrenamiento de contexto largo, no mezclar) | Una celda | 0120 |
| 3 | Outliers: «en las activaciones (hidden states)» en lugar de «matriz de pesos»; errata «en en» | Una frase | `volatil/0125` |
| 4 | LongBench v2: citar a Bai et al. (vía AI Index 2026), fechar (dic. 2024), distinguir 50,1 % directo / 57,7 % con razonamiento, y comprobar el leaderboard actual antes de conservar el argumento | Un recuadro | 0116 |
| 5 | MLA: sustituir «5–13×» por el dato primario (−93,3 % ≈ 14,9× frente a DeepSeek 67B, del sistema V2 completo, no una ablación aislada de MLA) y corregir el cálculo del recuadro | Tres sitios | 0104, 0117, 0119 |
| 6 | QLoRA: «65B en una GPU de 48 GB» (y LoRA: sustituir «1–10 %» por la cifra del abstract original, 10.000× menos parámetros entrenables en GPT-3 175B ≈ 0,01 %, con modelo y fecha; el ejemplo 16 M → 64 K del recuadro queda coherente) | Dos celdas | 0123 |
| 7 | Temperatura 0: «tiende a repetir el mismo error y es reproducible solo si el servidor lo garantiza (§4.3)»; revisar los cuatro fragmentos | Cuatro párrafos en dos capítulos | 0112, 0116, Cap. 0 (0023, 0031) |
| 8 | Barras invertidas y erratas de §G | No | 0116, 0123, 0128, `volatil/0125` |
| **Tanda 2 — tras leer las fuentes que faltan** | | | |
| 9 | Llama 3/GPT-2 en la tabla; Mistral SWA; destilación (ejemplos); KV de §5.5c.1; Groq; TRL y fecha; DeepSeek-V4 (identificador, V4-Pro) | Varias celdas | 0104, 0117, `volatil/0125`–`0127` |
| 10 | Fechar o retirar las ventanas de contexto de §5.5/5.5c/5.5d; etiquetar como ilustrativas las distribuciones de §5.7.3; poner fuente o «regla del autor» a las cifras de §D | Varias frases | 0113, 0117, 0120, 0123, 0125 |
| 11 | §5.7f.1: añadir una frase sobre el sobreentrenamiento deliberado más allá de Chinchilla (con fuente primaria), y rotular como heurística las analogías con fine-tuning y RAFT | Un párrafo | 0128 |
| **Tanda 3 — decisiones de estructura (suyas)** | | | |
| 12 | Mover las cajas de «contexto» de §5.2 al glosario o al Cap. 10 | Sí, ≈ 650 palabras | 0103 |
| 13 | Quitar RLHF del tercer objetivo o añadir un párrafo con remisión a §9.6; corregir «tres niveles» | Dos frases | 0098–0102 |
| 14 | Resolver «dos precauciones» y la contradicción «inherente a la arquitectura» (C2, C3) | Dos frases | 0116 |
| 15 | Notas de proceso de §5.7d al CHANGELOG | Dos párrafos | `volatil/0126` |
| 16 | Decidir si el Cap. 5 se divide (propuesta ya recogida en `densidad-capitulos.md`: capítulo puente o partir en dos) | Sí | — |

## I. Qué se verificó, qué no
**Verificado contra fuente primaria el 16/12/2026** (páginas leídas por una herramienta que resume): `config.json` de Mixtral-8x7B; ficha de Qwen2.5; abstract de LongBench v2; LLM.int8() (texto); abstract de DeepSeek-V2, de QLoRA y de DeepSeek-V4; FAQ de Ollama; página de TRL. **Cálculos propios:** razones cuadráticas de §5.5c, KV por token de Llama 2 7B y Llama 3 8B, H100 (295 ops/byte, ≈ 24 y ≈ 48 tok/s), 335 GB de DeepSeek-V3 a 4 bits, 61 GB de Qwen3-30B-A3B. Las demás cifras de §5.7f y §5.7g que cité como correctas (Chinchilla, Orca, vLLM, Qwen3-30B-A3B, node-limited routing) las contrasté con lo que sé, no con una lectura nueva.
**No verificado:** lo listado en la parte B; las fuentes de §5.7g no se han releído en esta pasada; el ejemplo 05 no se ha ejecutado; los widgets (simuladores e interactivos) no se han leído ni probado, ni su contenido en JS.
**Límite de la lectura:** el texto del capítulo se extrajo del HTML; las enciclopedias y simuladores viven en JS y quedaron fuera.

## J. Pendientes del apéndice del ai-monitor
Ninguno de los 6 cambios propuestos el 16/12/2026 cae en el Cap. 5 (van a los Caps. 9, 10 y 13; ver `Juicio_apendice_ai-monitor_2026-12-16.md`).
