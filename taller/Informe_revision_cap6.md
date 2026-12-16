# Informe de revisión · Capítulo 6 «Búsqueda vectorial avanzada» (manual v223)

Fecha: 16/12/2026 · Texto leído entero (≈21.900 palabras de contenido; 143.486 caracteres extraídos) · Fuentes primarias consultadas el mismo día.
Estado: **solo propuestas. Nada aplicado.** Las secciones marcadas ★ (6.6b, 6.12.3, 6.13.4, 6.13.6) son del autor: aquí solo se señalan.

## 1. Veredicto

El capítulo tiene buenas piezas (6.2–6.5b: método, ejemplo de métricas recalculado a mano y correcto; 6.6b es el núcleo original; 6.11–6.13 cierran bien el hilo de la memoria). Los problemas se concentran en tres sitios:

1. **Cifras de papers que no coinciden con la fuente** (MeMo 6.11.3, LightRAG 6.8, «67 % vs 32 %» en 6.7.1). Son los hallazgos más serios: un lector que abra el paper no las encontrará.
2. **Una caja del Cap. 5 colgada en la cabecera del Cap. 6** (fragmento `0129`).
3. **Datos de la sección volátil 6.10 desactualizados** (Ollama ya no usa 2.048 por defecto).

Además: una referencia nunca presentada («Daly», 6.13), un artículo del AI Act inexistente en un ejemplo (6.2), notas de proceso en texto de lector, y densidad (≈37 % del capítulo, 6.11–6.13 y ejercicio, trata memoria, no recuperación).

## 2. Qué se verificó y qué no

**Verificado en fuente primaria (hoy):**
- Calderon et al., «Empty Shelves or Lost Keys?» (arXiv 2602.14080; ICML 2026, PMLR v306): ≈4 M de respuestas, 13 LLM, codificación 95–98 % en GPT-5 y Gemini-3. Coincide.
- Graph-R1 (arXiv 2507.21892; ICML 2026, PMLR v306): F1 7B = 57,82 (Tabla 2) frente a 57,28 (texto §5.2). El manual ya declara las dos cifras. Correcto.
- DocLang: anunciado 9/06/2026 por LF AI & Data; IBM, NVIDIA y Red Hat fundadores del grupo; ABBYY y HumanSignal contribuidoras; controles de gobernanza (privacidad, extracción, entrenamiento); se apoya en Docling. Coincide. Matiz: el gobierno es bajo el modelo de la Joint Development Foundation.
- MeMo arXiv 2605.15156 (enviado 14/05/2026): HippoRAG2 cae 11,55 % de 0N a 2N en BrowseComp-Plus (62,33→50,78); fusión de modelos −11,04 y −19,11 puntos. Estas cifras coinciden.
- Lattice (HF `erikkaum/lattice-retrieval`): 512 d, int4, 7,94 MB, −1,1 % relativo en NDCG@10 frente al fp32 de 1.024 d; solo inglés. Coinciden las cifras.
- Cálculo propio: 10 M × 768 d × 4 B = 30,7 GB (el «31 GB» de §6.4 corresponde a 768 d; el texto no lo dice); a 4 bits ≈ 3,8 GB.
- Ejemplo de métricas de §6.5 (P@5 0,40; R@5 0,67; RR 0,50; DCG 1,13; nDCG 0,53 y 0,77): recalculado, correcto.
- Cifras de laboratorio propio de §6.3 (ms-marco-MiniLM 89–90 %, español 75,7–78,4 %, 16 puntos, empate de bge-reranker-v2-m3 a 20–25× de latencia): están en `taller/Registro_manual_v72_a_v73.md`; el hueco de 42 puntos (§6.5a) en `Registro_manual_v65_a_v66.md`; las pruebas del 08/12/2026 con MiniLM en español (§6.x) en `Registro_evaluacion_recuperacion_chunking.md`.
- Las 30 remisiones «§» del capítulo existen todas (comprobado contra los encabezados de `index.html`). Los atributos HTML de los fragmentos 0129–0182 están bien formados (no hay botones rotos como en 0116).

**No verificado (declarado):** Van Stijn y Wensley (2005); «más del 50 % de texto duplicado» en notas clínicas; MCAS 0,6°→2,5°; reversal curse Oasis/Boardwalk; LangChain OpenWiki (agosto 2026; el manual ya lo declara no verificable); Kimi Agent Swarm (ídem); RAPTOR (Sarthi et al., arXiv 2401.18059, citado de memoria; y «TreeIndex en LlamaIndex», que no es RAPTOR: el paquete se llama RaptorPack, por comprobar); README de LightRAG (modelos recomendados); coste 0,8–5 USD/1.000 págs. y +150–400 ms de GraphRAG; tablas de «ganancia típica».

## 3. Hallazgos y propuestas

Prioridad: **A** error factual o rotura · **B** coherencia/fuente · **C** densidad/estilo.

| # | Pri. | Dónde | Hallazgo | Propuesta |
|---|---|---|---|---|
| 1 | A | frag `0129` (final de 5.7g → cabecera Cap. 6) | La caja «Un caso real con números: poda + destilación + MTP» está **después** de la cabecera del Cap. 6, pero habla de 5.7b–5.7d. Dice «dos meses de antigüedad» (ahora ≈6). Sin fuente visible. | Moverla al final de §5.7d (Cap. 5). Cambiar «dos meses…» por «(junio de 2026)». **Necesito la fuente** (ficha del modelo) para citarla; si no, etiquetarla «caso no verificado». |
| 2 | A | 6.11.3 MEMO | Nombre real: **MeMo** («MeMo: Memory as a Model», Quek et al., arXiv 2605.15156). NarrativeQA: MeMo 53,58 con Gemini-3-Flash (el manual dice «Gemini-Flash 2.0») y **26,85 ± 0,39** con Qwen2.5-32B-I (el manual dice 38,52, que no aparece). HippoRAG2: 23,21 (Gemini) / 21,39 (Qwen). «RAG estándar ~18–22 %»: el paper da NV-Embed-V2 20,59 (Qwen) / 26,62 (Gemini). «+30 % sobre GraphRAG en NarrativeQA»: no hay fila GraphRAG en lo leído. Generador: Qwen2.5-32B-Instruct (el manual: qwen2.5:14b, que es el MEMORY). Protocolo: 3 etapas (Grounding, Entity identification, Answer seeking and synthesis), no 4. GPU-h 240+180: son de BrowseComp-Plus (NarrativeQA: 200 + 150). Fusión: −11,04 y −19,11 **puntos**, no %. | Reescribir 6.11.3 con las cifras de la tabla del paper indicando el Executive de cada barra; quitar «+30 % sobre GraphRAG» salvo que se localice; corregir generador, etapas, nombre y «puntos». Misma corrección en el checkpoint (pregunta 2) y en el glosario. |
| 3 | A | 6.8 y 6.8.2 LightRAG | «+35 % / +37 % / +35 %» no está en el paper (Guo et al., arXiv 2410.05779): reporta **tasas de victoria**: 61–84 % frente a NaiveRAG/RQ-RAG/HyDE y **49–54 % frente a GraphRAG en comprehensiveness (empate técnico)**. «global = community summaries» es incorrecto: LightRAG **no usa comunidades**; usa palabras clave de bajo y alto nivel (modos del paper: low-level, high-level, hybrid + naive; `mix` es de la implementación, por comprobar en el repositorio). La tabla 6.8.1 dice «sin community summarization» y luego el modo global «community summaries pre-calculados»: se contradicen. | Reescribir el párrafo de resultados con win-rates y el empate con GraphRAG; corregir la descripción de `global`; revisar `mix` y la recomendación ≥32B/32K contra el README. |
| 4 | A | 6.7.1 ③ | «Supera a RAG vectorial en comprehensiveness (67 % vs 32 %)» atribuido a GraphRAG: 67,6/32,4 es **LightRAG frente a NaiveRAG en Agricultura**. Edge et al. (GraphRAG) dan 72–83 % (de memoria; verificar). | Sustituir por el dato correcto con su fuente. |
| 5 | A | 6.10.1 | «Ollama usa por defecto 2.048»: la documentación actual da **4k (<24 GiB VRAM), 32k (24–48 GiB), 256k (≥48 GiB)**. La brecha «16×» pasa a 8× (32.768/4.096). Además «+7 GB de RAM a 32K» para un 7B parece sobreestimado: Qwen2.5-7B (28 capas, 4 cabezas KV, 128 d) ≈ 57 KB/token → ≈1,9 GB a 32K en fp16. | Actualizar la fila «defecto», el «16×» y la tabla (ya marcada «revisión pendiente»); la columna de RAM, como estimación no medida o medirla. |
| 6 | B | 6.13.4 y 6.13.6 | «La arquitectura/modelo de Daly» se cita tres veces y **no se presenta nunca** en el manual (solo aparece en `0181`). | Necesito la referencia (autor, año, enlace) para añadirla en 6.13.4. |
| 7 | B | 6.2 (widget «Art. 6(2)(b) AI Act») | El Art. 6(2) del AI Act no tiene apartado (b). Es solo un ejemplo léxico, pero es una cita jurídica falsa. | Sustituir por una cita existente (propuesta «Art. 6(3)(b)»; confirmar con el texto oficial al aplicar). |
| 8 | B | 6.3 tabla de rerankers | «Jina Reranker v3 … 89 idiomas»: la ficha lista **93 idiomas, 24 de entrenamiento, MIRACL sobre 18**. «Excelente en español técnico» y «Jina v3 suele superar» sin fuente; «BGE ~500 ms/20 docs en CPU» tampoco. | «93 idiomas listados (24 de entrenamiento)» con enlace; suprimir «suele superar»; latencia como orientativa. |
| 9 | B | 6.3b MMR | `MMRPostprocessor(threshold=0.7)` en LlamaIndex: no lo he localizado; la documentación muestra `vector_store_query_mode="mmr"` con `mmr_threshold`. «λ=0,7 estándar» y «3–4× el pool» sin fuente. | Corregir la API (verificar al aplicar); λ y pool como puntos de partida orientativos. |
| 10 | B | 6.10b Lattice | «reproducido y verificado de forma independiente en agosto de 2026» y «12 tareas BEIR»: la ficha **no** dice quién lo reprodujo, ni fecha, ni número de tareas. Las cifras de tamaño y pérdida sí coinciden. | «Según la ficha del propio proyecto» con enlace; quitar «verificado de forma independiente» y «12 tareas». |
| 11 | B | 6.7.1 ② y 6.9 | PageIndex oficial: índice en árbol **sin vectores; un LLM razona sobre el árbol**. El manual describe «scoring por título + texto con keywords» y un router con peso ×3: es una **implementación propia**. `max_token_num_each_node` no aparece en el README actual. | Declarar que 6.7.1 ②/6.9.1 describen la implementación del autor inspirada en PageIndex; comprobar el parámetro en el repositorio. |
| 12 | B | 6.6 widget «Nivel 0 = comunidades de bajo nivel» | En GraphRAG el nivel 0 es la partición raíz (la más gruesa). Parece invertido (por comprobar). | Verificar en la documentación de GraphRAG y corregir. |
| 13 | B | 6.4 Turbovec | «31 GB → ~4 GB» sin la dimensión; «FAISS gana en algunos casos» sin fuente. | Añadir «(768 d, float32)»; citar la fuente o suavizar. |
| 14 | B | 6.6 / 6.7.1 / 6.9.3 | «0,8–5 USD/1.000 págs.» y «+150–400 ms» sin fuente. Umbral de modelo: «≥32B», «<14B insuficiente» y «≥14B» (árbol 6.9.3) no concuerdan. | Orientativo o con fuente; unificar umbral. |
| 15 | B | 6.5 tabla vs aviso | HitRate@5 «>0,85» en la tabla y «inferior a 0,80» en el aviso; sin fuente. | Unificar y etiquetar como regla orientativa (comprobar el HTML al aplicar). |
| 16 | B | 6.x código | «RRF es alternativa más robusta» sin fuente (Cormack et al. 2009 sí la apoya); las etiquetas «BM25 debería ganar / embedding debería ganar» no se han ejecutado aquí (requiere descargar el modelo). Las pruebas del autor (08/12/2026) sí están registradas. | Citar Cormack et al. 2009 o suavizar; conviene ejecutar el ejercicio una vez y anotar la salida real. |
| 17 | B | 6.2 widget, 6.11.6, 6.11.7 | Notas de proceso en texto de lector: «Manual distingue:», «Manual: RRF declarado más robusto…», «Código ejemplo del manual usa ponderada…»; 6.11.6 («no se ha podido confirmar…») y 6.11.7 («en este mismo proyecto»). | Reescribir como texto neutro o mover al CHANGELOG. |
| 18 | C | 6.12.3 y 6.13.6 | El paralelo ERP / historia clínica / MCAS aparece **dos veces** (ambas ★). | Completo en uno y en el otro una frase con remisión. Decides tú (secciones ★). |
| 19 | C | frag `0176` | Navegación «← Anterior Cap. 5» en medio del capítulo (entre 6.x y 6.13): residuo de cuando el ejercicio cerraba el capítulo. El ejercicio se llama «6.x». | Mover la navegación al final de 6.13.7 y numerar el ejercicio (p. ej. 6.14). Los tests detectarían remisiones rotas. |
| 20 | C | Estructura | Un solo objetivo para ≈21.900 palabras. Reparto: 6.1–6.5b ≈ 5.850 · 6.6–6.10b ≈ 8.800 · 6.11–6.13 + ejercicio ≈ 8.100. | Como en el Cap. 5: decidir la división (recuperación / grafos / memoria) al terminar la revisión completa. Mientras tanto, objetivos por bloque. |
| 21 | C | 6.5a | Párrafo de ≈450 palabras sobre el techo del oráculo. | Recortar a la mitad conservando la cifra y la advertencia del compresor. |

## 4. Orden sugerido de aplicación

- **v224 (A):** 1, 2, 3, 4, 5 (con las correcciones de glosario/checkpoint que arrastran).
- **v225 (B):** 6–17 (6 depende de la referencia de Daly; 1, de la fuente de la caja).
- **Con tu decisión:** 18 (★), 19–21.

Pendientes de otros capítulos: Arts. 19 y 26 del AI Act (Cap. 16); cajas de 5.2 (al llegar al Cap. 10); división de capítulos; apéndice: Cap. 9 §9.1 (#73), Cap. 10 (MAF, #112), Cap. 13 §13.2b (#94).

## 5. Salvedades de esta revisión

- MeMo, LightRAG, Lattice, Jina y PageIndex se contrastaron con el texto devuelto por la herramienta de lectura de páginas (copias en caché), no con el PDF abierto por mí. Al aplicar el cambio 2 conviene volver a mirar las cifras de MeMo en el PDF; «+30 % sobre GraphRAG» queda como «no localizado», no como «inexistente».
- El 11,55 % de MeMo es de BrowseComp-Plus (2N), no de NarrativeQA; el manual lo presenta dentro del bloque de NarrativeQA.
