# Informe de revisión — Cap. 15 «MLOps para sistemas RAG» (19/12/2026)

Alcance: frag 0325–0339 y volátil precios-costes (§15.4b, §15.4c) y herramientas (§15.6). Sin cambios aplicados; todo pendiente de decisión del autor.

## Verificado (nivel resumen)
- Aritmética de Meridian (0325): 8.000 consultas/día × 30 × 4.000 tokens = 960 M tokens × 2,5 €/M = 2.400 €; 2.400+250+600+1.200 = 4.450 € ≈ 4.500 €; ingeniería 1.800/4.450 = 40,4 % > 35 %. Correcto.
- SASE (0325): Gartner, «SASE/SSE Platforms Must Adapt to Secure the Rise of Agentic AI and (NHI) Non-Human Identity Access», 04/12/2025 (el título real lleva «(NHI)»); la tesis «clase de usuario nueva» la atribuye Fierce Network a Gartner. Cisco: ADK (modos monitor/enforce; el plugin ADK arranca en monitor por defecto) y middleware LangChain (fail_open=True por defecto, enforce por defecto); en cambio la integración Cisco de NeMo Guardrails tiene fail_open=false por defecto. Palo Alto Prisma AIRS 3.0, 23/03/2026, AI Agent Gateway en vista previa limitada: correcto.
- CacheWeaver (arXiv 2606.19667, v2 04/09/2026): 20–33 % TTFT mediano, 97,5 % de la ganancia oráculo; sin cifra de calidad. LazyAttention (2606.04302, 03/06/2026): 1,37× TTFT, 1,40× throughput vs Block-Attention con distribuciones sesgadas. Mooncake (blog vLLM 06/05/2026): 3,8×, 46× TTFT P50, 8,6× latencia, acierto 1,7→92,2 %, >95 % de 12 a 60 GB200: correcto; matiz: las trazas son 610 trazas de SWE-bench Pro generadas con Codex y GPT-5.4 (no «reales» de producción) y el escalado a 60 GPUs usa un conjunto sintético. llm-d: sandbox CNCF (24/03/2026), fundado por Red Hat, Google Cloud, IBM Research, CoreWeave y NVIDIA: correcto.
- Embeddings: ada-002 = 1536 dimensiones; text-embedding-3-large = 3072 por defecto (reducible con `dimensions`); OpenAI declaró en 2024 que no deprecaba ada-002.
- Prompt caching (docs de diciembre 2026): Anthropic: lectura 0,1× (0,05× en Opus 5.5 y Sonnet 5.5), escritura 1,25× (5 min) o 2× (1 h), TTL 5 min renovable, mínimo 512 tokens en los modelos 5.5 (1.024 en Sonnet 5). OpenAI: GPT-5.6 y posteriores 0,1× lectura (0,05× en la familia GPT-6.x citada), mínimo 1.024 tokens visibles, escritura 1,25× (30 min por defecto) o 2,5× (12 h); modelos anteriores sin cargo de escritura. Google: la página de caching no da descuento ni TTL ni precio de almacenamiento (no verificado). Resultado: la tabla de §15.4b (GPT-4o ≈50 %, Anthropic ≈90 %, mínimos 1.024) está desfasada, y la frase «Anthropic y OpenAI cobran la escritura por encima del precio de entrada» solo vale para GPT-5.6 y posteriores.
- No verificado: tabla OpenRouter (agosto 2026), Gemini 3.7 Flash, calculadora de TCO.

## A. Errores y matices
- A1 0325 caso ancla: «no da ningún error» solo es cierto si el modelo nuevo se pidió con `dimensions=1536`; con la dimensión por defecto (3072) el almacén vectorial rechaza la consulta. Añadir la condición y marcar el caso como ilustrativo.
- A2 0325: «Nota: es una regla práctica del autor, no una cifra medida…» no tiene afirmación a la que referirse (la frase con el porcentaje ya no está). Reescribir: «“En buena parte” es una regla práctica del autor…».
- A3 0325 Matiz SASE: título de Gartner con «(NHI)» y fecha 04/12/2025.
- A4 0334 (15.3): «los proveedores actualizan sus modelos sin que lo solicites» y «una actualización del modelo de embedding invalida el índice»: los embeddings se versionan por nombre (cambiar de modelo = nombre nuevo); el riesgo de cambio silencioso es de alias móviles o retiradas. Matizar.
- A5 0326: «silent drift… sin aviso» con la misma matización; «desincronuzan» → «desincronizan».
- A6 0335 (15.4): el bloque está rotulado «Ejecutable» pero los scripts (evaluate_retrieval.py…) no existen y faltan runs-on/checkout: rotular «esquema». Umbrales (0,85/0,70/0,80/0,75/0,85) ilustrativos: indicar que se calibran con el golden dataset; el comentario de faithfulness omite relevancy.
- A7 0337 (§15.4c): Mooncake «trazas agénticas reales de Codex» → trazas generadas con Codex sobre SWE-bench Pro; 60 GPUs con dataset sintético.
- A8 0336 (§15.4b): tabla de descuentos y la frase de escritura de OpenAI: actualizar con los datos de arriba y fecha.

## B. Sin fuente
Umbrales del CI (0335); «5 personas», «35 %», «2,5 €/millón» de Meridian (ilustrativo); Gemini 75 % y «Requires explicit cache creation» (inglés dentro del texto; Google ya hace caching implícito desde Gemini 2.5).

## C. Estructura
- C1 Dos «tres ciclos»: 0326 (corpus/modelo/índice, con ritmos) y 0330 (corpus/modelos/evaluación, pasos). No son contradictorios pero se titulan igual. Rotular 0330 «Procedimiento paso a paso» y aclarar que el tercer ciclo allí es el de evaluación.
- C2 El Matiz de las tres capas de control de un agente (SASE, Cisco, Palo Alto) está al inicio del Cap. 15 y habla de gobernanza (remite a §14.2b y §14.5): su sitio es §14.5 (junto al Matiz del registro de riesgos de agentes).
- C3 El objetivo («rollback definido») no tiene sección de rollback en 15.4; remite a blue/green de 15.1 y 15.5. Añadir remisión.

## Aplicado (19/12/2026, tras el «si» de David)

- 0325: caso ancla marcado como ilustrativo y condicionado a `dimensions=1536`; nota «en buena parte» reescrita; Matiz SASE retirado del inicio del capítulo.
- 0322 (§14.5): Matiz SASE trasladado (título Gartner con «(NHI)», fecha 4/12/2025, remisión ajustada).
- 0326: «desincronizan»; silent drift referido a alias móviles y retiradas.
- 0334: embeddings versionados por nombre; riesgo = cambio, alias móvil o retirada.
- 0330: «Procedimiento paso a paso» para distinguirlo del widget de 0326.
- 0335: bloque YAML rotulado como esquema; umbrales ilustrativos; comentario de relevancy; remisión a §15.1 y §15.5 (rollback).
- 0336: tabla de caching actualizada con la documentación de Anthropic y OpenAI (19/12/2026); Google marcado «no verificada».
- 0337: Mooncake: 610 trazas SWE-bench Pro (Codex/GPT-5.4); escalado a 60 GPUs con conjunto sintético.
- Pruebas: fragmentos equilibrados 0 problemas; remisiones 33 / 0 problemas.

## Aplicado (2) — OpenRouter y calculadora TCO (19/12/2026)
- API de OpenRouter (resumen de página): `google/gemini-3.7-flash` confirmado (0,75 / 0,075 / 0,0417 $ por M); `claude-sonnet-5` no existe, vigente `anthropic/claude-sonnet-5.5` (2,00 / 0,10 / 2,50 $). Tabla de 0336 corregida y fechada.
- Calculadora de 0325: fórmula «30» → «30,42» (coherente con el código); nota de valores ilustrativos y precio único por token.
