# Juicio de pertinencia del apéndice de actualizaciones — 2026-12-16

Manual evaluado: *Comprender la IA* v219 (rev. diciembre 2026). Entradas juzgadas: **158** (una por artículo). Esto es una **propuesta**: no se ha tocado `manual/src` ni el manual vivo.

**Criterio:** el manual ya se considera denso, así que se exige que la entrada (1) no esté cubierta, (2) tenga un ancla concreta y (3) se pueda verificar en la fuente. Lo demás es SIN ACCIÓN.

| Veredicto | Entradas |
|---|---|
| CORRECCIÓN | 1 |
| AMPLIACIÓN | 5 |
| OBSERVAR | 19 |
| SIN ACCIÓN | 133 |

**Cruce con el Triaje (hecho).** Se buscó cada fuente propuesta en `Triaje_fuentes_externas_2026.md`. #73 (ARC-AGI-3), #94 (NumLeak), #112 (Energy per Successful Goal) y #3/#17/#24 (Microsoft Agent Framework) **no figuran**. #77 y #100 sí estaban cubiertos (incidente OpenAI/HF cerrado el 2026-11-07; CI-HB-1 hecho en v169) y se rebajaron. Esto resuelve la duda de las cifras: los 1.200 agentes/≈700/70.000 provienen del blog de METR, ya cotejado.

**Límites del juicio.** (1) El Triaje es un log de 4.160 líneas; lo busqué por palabras clave, no lo leí entero. (2) El resumen `resumen_llm` del monitor no es fiable (p. ej. #77 y #94 describen otra cosa), así que he juzgado por título, fuente y, para las 9 candidatas, por lectura de la fuente. (3) La propuesta de #73 toca un *concepto del autor*: decide tú.

## 1. Acciones propuestas (verificadas en la fuente)

### #73 · CORRECCIÓN — ARC-AGI-3 (§9.1, `ca-arc-agi3-limite`)
La tabla del Concepto del autor es de marzo de 2026 (Gemini 3.1 Pro 0,37 %, Claude Opus 4.6 0,25 %, GPT-5.4 ≈ 0 %). Según OpenAI (29 jul 2026), GPT-5.6 Sol pasó de **13,3 %** (arnés oficial) a **38,3 %** en el set público activando *razonamiento retenido* y *compactación del historial*.
Texto sugerido (una frase tras la tabla): «En julio de 2026, OpenAI informó de que dos ajustes de arnés —conservar el razonamiento entre acciones y compactar el historial— llevaban a GPT-5.6 Sol del 13,3 % al 38,3 % en el set público: una parte de la brecha se debía a cómo se ejecuta el modelo, no solo a su arquitectura.»
Implicación: matiza la hipótesis del autor y conecta con §13.15 (el arnés cambia la medida). Si se mantiene la tabla de marzo, conviene fecharla como histórica.
Fuente: https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores

### #94 · AMPLIACIÓN — §13.2b (fila «Contaminación del benchmark»)
Una frase: NumLeak (arXiv 2605.30393, preprint v1) muestra que modelos frontera reproducen series públicas con r = 0,97–0,99, y que una señal «de sentimiento» con r = 0,74 cae a 0,02 al restar el recuerdo del modelo. Moraleja: una evaluación con datos públicos fechados puede medir memoria, no habilidad.
Fuente: https://arxiv.org/abs/2605.30393

### #112 · AMPLIACIÓN — «El coste cuasi-cuadrático de los agentes» / Apéndice D.1
Una frase: Energy per Successful Goal (arXiv 2605.22883) cuenta solo los objetivos correctos; cada intento fallido gasta ≈ la energía de uno completo, y clasificar modelos por energía por objetivo enviado cambió la elección en 6 de 14 rankings. Medir por llamada oculta los reintentos.
Fuente: https://arxiv.org/abs/2605.22883

### #3, #17, #24 · AMPLIACIÓN — «Comparativa de frameworks de agentes»
Microsoft Agent Framework no aparece en el manual (ni Semantic Kernel). Es el sucesor directo de AutoGen y Semantic Kernel (mismos equipos), con .NET, Python y Go (Go en vista previa pública), flujos de trabajo en grafo y gestión de estado. Una fila o una línea basta. Verifica el estado GA en la fuente antes de publicar.
Fuente: https://learn.microsoft.com/en-us/agent-framework/overview/

## 2. Las 158 entradas

### CORRECCIÓN (1)

- **#73** How enabling two settings tripled our scores on the ARC-AGI-3 benchmark — _OpenAI News, 2026-07-29_ — Dato obsoleto en el Concepto del autor ARC-AGI-3 (§9.1): GPT-5.6 Sol sube de 13,3 % a 38,3 % en el set público activando dos ajustes de API (razonamiento retenido + compactación). Decisión del autor.

### AMPLIACIÓN (5)

- **#3** Microsoft Agent Framework: Open-Source AI Agent SDK Ships — _Web: freeainews.com, 2026-12-16_ — Microsoft Agent Framework (sucesor de AutoGen y Semantic Kernel; .NET, Python, Go) no aparece en el manual. Una línea en «Comparativa de frameworks de agentes».
- **#17** Agent Framework documentation | Microsoft Learn — _Web: learn.microsoft.com, 2026-12-16_ — Microsoft Agent Framework (sucesor de AutoGen y Semantic Kernel; .NET, Python, Go) no aparece en el manual. Una línea en «Comparativa de frameworks de agentes».
- **#24** Microsoft Agent Framework Overview | Microsoft Learn — _Web: learn.microsoft.com, 2026-12-16_ — Microsoft Agent Framework (sucesor de AutoGen y Semantic Kernel; .NET, Python, Go) no aparece en el manual. Una línea en «Comparativa de frameworks de agentes».
- **#94** NumLeak: Public Numeric Benchmarks as Latent Labels in Foundation Models — _arXiv LG, 2026-06-01_ — §13.2b ya trata la contaminación del benchmark, pero sin ejemplo cuantificado de memorización en evaluaciones numéricas con fecha (r 0,97–0,99; 0,74→0,02 al eliminar el recuerdo).
- **#112** Energy per Successful Goal: Goal-Level Energy Accounting for Agentic AI Systems — _arXiv AI, 2026-05-25_ — Dato nuevo para «El coste cuasi-cuadrático de los agentes»: cada intento fallido cuesta ≈ un intento completo; medir por llamada esconde los reintentos.

### OBSERVAR (19)

- **#7** SkillRefiner: Offline Skill Refinement from Historical Agent Traces — _arXiv AI, 2026-12-16_ — Agentes que se auto-mejoran (arnés/skills): tema vigente, pero §10.9.8 ya cubre las skills. Sin verificar.
- **#10** Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act — _arXiv AI, 2026-12-16_ — Benchmarks de agentes (fiabilidad / análisis de datos / IT empresarial): candidatos a ejemplo en §13.16 si se confirman; sin verificar en fuente.
- **#19** Chain-of-Thought Reliance does not Guarantee Monitorability — _arXiv AI, 2026-12-16_ — Monitorizabilidad de la CoT (Dilgren y Wiegreffe, preprint v1): más dependencia de la CoT no garantiza monitorizarla. Tema ausente del manual, pero nicho de seguridad; esperar réplica.
- **#27** Teaching Claude why \ Anthropic — _Web: /go/v1/AcF6_iFsELs-ayJ4GAFbp3NMmcT0X8NHmBzueKuehIl85afvO01eP7RTtyPR9qRHaEP81VjL-DVDtTda1huOUMIEClaUmZBfc9OpDYlG6ZTjtF0TqECVFjG0TUqV39Mz_kLgwz8BdRCoN3Qw1KDGN5xWYPQyfJ_z4FHX8GA_pNMuvFo1SQ6N3qsquEJ12r9GtgVjLjEUnHdBjFLXOYPubSS6-0n2PE1ZCw, 2026-12-16_ — Estudios de Anthropic (alineamiento / bienestar). Posible apoyo para capítulos de ética; sin verificar en fuente.
- **#33** Wellbeing and AI use: a study of 2,000 Claude users \ Anthropic — _Web: /go/v1/AcF6_iFsELs-ayJ4GAFbp3NMmcT0X8NHmBzueKueh1-ls8LKunodvEWhJhfH2oGJQ88VmBWtnneFSzNV_AIbXohFJlT0JcAr4JX2Iw21cO2AecLCXZLoIIlaf893c1NgTqoNqgFE-lBkNdm0UP4DKGE-PdPprrztCYqIVqHjEPHV1JvfxmMVAHOMJ0dmxvAF2ydmt5OISJUF_fq2IMucDh0E1PlHBw, 2026-12-16_ — Estudios de Anthropic (alineamiento / bienestar). Posible apoyo para capítulos de ética; sin verificar en fuente.
- **#61** OpenAI cuts prices for two of its AI models as cost worries mount - CNBC — _Web: cnbc.com, 2026-08-01_ — Precios/modelos: actualizar el Apéndice A.2 (consultado 2026-10-23) contra la fuente oficial en la próxima revisión, no desde esta entrada.
- **#74** How GPT-5.6 fuses frontier intelligence with frontier efficiency — _OpenAI News, 2026-07-29_ — Precios/modelos: actualizar el Apéndice A.2 (consultado 2026-10-23) contra la fuente oficial en la próxima revisión, no desde esta entrada.
- **#77** Anatomy of a Frontier Lab Agent Intrusion: A Technical Timeline of the July 2026 Incident — _Hugging Face Blog, 2026-07-27_ — Tras cruzar con el Triaje: el incidente ya está cerrado en §10.10.4 (METR/Redwood + OpenAI; cifras 1.200/700/70.000 cotejadas, entrada 2026-11-07 d). El informe técnico de Hugging Face solo añadiría detalle de credenciales; fuente opcional, sin urgencia.
- **#79** Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents — _arXiv AI, 2026-06-01_ — Agentes que se auto-mejoran (arnés/skills): tema vigente, pero §10.9.8 ya cubre las skills. Sin verificar.
- **#84** When LLMs Learn to Be Consistently Wrong: A Multi-Model Study of Linear Representations of Synthetic Deception — _arXiv LG, 2026-06-01_ — Paper de interpretabilidad/fiabilidad sin ancla clara en el manual; sin verificar.
- **#93** LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis — _arXiv LG, 2026-06-01_ — Benchmarks de agentes (fiabilidad / análisis de datos / IT empresarial): candidatos a ejemplo en §13.16 si se confirman; sin verificar en fuente.
- **#107** OpenAI’s Frontier Governance Framework — _OpenAI News, 2026-05-28_ — Marco de gobernanza de OpenAI: la página lista temas, no compromisos concretos (el detalle está en un PDF no leído).
- **#111** ITBench-AA: Frontier Models Score Below 50% on the First Benchmark for Agentic Enterprise IT Tasks — by Artifi — _Hugging Face Blog, 2026-05-27_ — Benchmarks de agentes (fiabilidad / análisis de datos / IT empresarial): candidatos a ejemplo en §13.16 si se confirman; sin verificar en fuente.
- **#116** When Do LLMs Reason? A Dynamical Systems View via Entropy Phase Transitions — _arXiv LG, 2026-05-25_ — Paper de interpretabilidad/fiabilidad sin ancla clara en el manual; sin verificar.
- **#117** The Deterministic Horizon: Impossibility Results as Design Specifications for Trustworthy AI Systems — _arXiv AI, 2026-05-25_ — Paper de interpretabilidad/fiabilidad sin ancla clara en el manual; sin verificar.
- **#119** EVE-Agent: Evidence-Verifiable Self-Evolving Agents — _arXiv AI, 2026-05-25_ — Agentes que se auto-mejoran (arnés/skills): tema vigente, pero §10.9.8 ya cubre las skills. Sin verificar.
- **#120** Reading Calibrated Uncertainty from Language Model Trajectories — _arXiv LG, 2026-05-25_ — Paper de interpretabilidad/fiabilidad sin ancla clara en el manual; sin verificar.
- **#149** I/O 2026: Welcome to the agentic Gemini era — _Google AI Blog, 2026-05-19_ — Precios/modelos: actualizar el Apéndice A.2 (consultado 2026-10-23) contra la fuente oficial en la próxima revisión, no desde esta entrada.
- **#152** Gemini 3.5: frontier intelligence with action — _Google AI Blog, 2026-05-19_ — Precios/modelos: actualizar el Apéndice A.2 (consultado 2026-10-23) contra la fuente oficial en la próxima revisión, no desde esta entrada.

### SIN ACCIÓN (133)

- **#1** An Evidence-Constrained Multi-Agent Framework Driven by LLM for Auditable Mechanical Design with Closed-Loop D — _arXiv AI, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#2** AI & LLM Benchmarks 2026: Rankings, Scores & Results — _Web: llm-stats.com, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#4** ALL Bench LLM Benchmark Scores & AI Model... | BenchmarkList — _Web: benchmarklist.com, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#5** LLM benchmarks: which leaderboard measures what (2026) — _Web: convika.com, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#6** GitHub - samsepassi/arxiv-paper-curator · GitHub — _Web: github.com, 2026-12-16_ — Repositorio o recurso de herramienta, sin contenido formativo propio.
- **#8** Fast Decisions Like Jev: Dissecting System One Modeling for Multimodal Medical Reasoning — _arXiv AI, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#9** AI Benchmarks and LLM Leaderboards | Vals AI — _Web: vals.ai, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#11** The Microsoft Agent Framework Harness is now released — _Web: devblogs.microsoft.com, 2026-12-16_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#12** The best AI agent frameworks in 2026 - langchain.com — _Web: langchain.com, 2026-12-16_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#13** DeepSeek Harness: Open-Source AI Agent Framework — _Web: deepseek-code.com, 2026-12-16_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#14** The Big Benchmarks Collection - a open-llm-leaderboard Collection — _Web: huggingface.co, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#15** Large Language Models as Graph Computational Solvers via Topology-aware Residual Attention — _arXiv LG, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#16** Google DeepMind Eyes Self-Improving AI in 1 Year [2026] — _Web: /go/v1/AVbGqZrfZAlSayJ4GAHWc3q5SRveWF9CVwDgeofPhYhuy6gE-4HCuQAfZZnbGnYLHfgw7MCVap_isdRGJDgUwPDweF1OaFwT9FxpwFwJv-ZFgnERAvmmK3_3oazwK_1WNg5SwYLOSzdrls5PpDB533cp_6Gr2EoNwEf_CuQjzs777qOncXOHjue7_t9m7w4-aU1laDpMgDo0RPWbjJ4iq6pz_zdDGsIn4Gr229ekHR2HkBXaxAA, 2026-12-16_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#18** Let Solvers Reason and Models Understand: Proof-Obligation-Guided Bridging — _arXiv AI, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#20** Latest AI Model Releases — December 2026 — _Web: aireleasetracker.com, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#21** Google AI announcements from November 2026 - The Keyword — _Web: blog.google, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#22** Google DeepMind Eyes Self-Improving AI in 1 Year [2026] — _Web: shattered.io, 2026-12-16_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#23** Meta's Glimmer Model: Open-Source AI Takes a New Turn — _Web: aineverstops.com, 2026-12-16_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#25** New arXiv paper reframes AI output as representation, not fact — _Web: notatechguy.com, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#26** ArXiv: Research skill for AI agents | Skillpedia — _Web: useskillpedia.com, 2026-12-16_ — Repositorio o recurso de herramienta, sin contenido formativo propio.
- **#28** OPTAgent: From Standalone Solvers to Deployment-Aware Solver Ecosystems — _arXiv AI, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#29** Reasoning Without Generation: Constraint Solving with a Frozen Decision Model and a Symbolic Controller — _arXiv AI, 2026-12-16_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#30** Local LLM Performance Benchmarks | llm-bench.io — _Web: llm-bench.io, 2026-12-16_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#31** Open Source AI is the Path Forward — _Web: about.fb.com, 2026-12-16_ — Explicador de open source / open weights: cubierto en §22.7 y glosario.
- **#32** Did OpenAI Really Solve a Million-Dollar Math Problem? — _The Neuron, 2026-12-16_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#34** AI use is accelerating. So is the gap between companies. — _OpenAI News, 2026-12-15_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#35** Everything That Happened in AI Today (Wednesday, December 16, 2026) — _The Neuron, 2026-12-15_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#36** Everything That Happened in AI Today (Tuesday, December 15, 2026) — _The Neuron, 2026-12-15_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#37** Is insurance the answer? — _OpenAI News, 2026-12-14_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#38** 😸 WATCH: Run More AI with Less Computer?! — _The Neuron, 2026-12-14_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#39** Try your Google AI Ultra plan in eligible coding agents — _Google AI Blog, 2026-12-09_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#40** Import AI 481: AI sub-contractors; a wet lab for AI; and subterfuge during development — _Import AI, 2026-11-16_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#41** Import AI 479: Spacewar; low-latency tasks versus LLMs; Genie 4 — _Import AI, 2026-11-02_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#42** LLM Benchmarks Leaderboard: DeepSeek, Qwen, Llama | Lambda — _Web: lambda.ai, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#43** LLM News Today (July 2026) – AI Model Releases — _Web: llm-stats.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#44** Best Open Source AI Models & LLM Leaderboard (2026) — _Web: lmmarketcap.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#45** GitHub - microsoft/autogen: A programming framework for agentic AI — _Web: github.com, 2026-08-01_ — Repositorio o recurso de herramienta, sin contenido formativo propio.
- **#46** LLM Benchmark Tool: Test AI Models on Your Task | OpenMark — _Web: openmark.ai, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#47** Evaluate and plan your LLMs infrastructure requirements for production... — _Web: rumn.medium.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#48** Trending Papers - Hugging Face — _Web: huggingface.co, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#49** LLM Updates (August 2026) - AI Model Releases & Provider Activity — _Web: lmmarketcap.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#50** Agentic AI News — August 2026 Launches, Models & Research — _Web: agentic.ai, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#51** Best Open Source AI Models in 2026 (Ranked) — _Web: felloai.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#52** What's the difference between closed, open‑source and open-weight AI? A researcher explains | PBS News — _Web: pbs.org, 2026-08-01_ — Explicador de open source / open weights: cubierto en §22.7 y glosario.
- **#53** AI Release Tracker — Every LLM Release Since ChatGPT — _Web: aireleasetracker.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#54** Open-Source AI Explained: What It Means, How It Works, and Why It Matters — _Web: stateofdigitalpublishing.com, 2026-08-01_ — Explicador de open source / open weights: cubierto en §22.7 y glosario.
- **#55** Agent Framework Updates by Microsoft - July 2026 - Releasebot — _Web: releasebot.io, 2026-08-01_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#56** Microsoft Agent Framework | The latest news from the ... — _Web: devblogs.microsoft.com, 2026-08-01_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#57** agent-framework · PyPI — _Web: pypi.org, 2026-08-01_ — Repositorio o recurso de herramienta, sin contenido formativo propio.
- **#58** Release Notes | OpenAI — _Web: openai.com, 2026-08-01_ — Redundante con la línea de Microsoft Agent Framework (#3/#17/#24) o con la comparativa existente; no añade nada propio.
- **#59** An Anthropic Claude AI Model Finds Flaws in Tough-to-Crack Encryption Algorithms - The New York Times — _Web: nytimes.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#60** Anthropic: Claude AI Discovers Cryptographic Flaws — _Web: newkerala.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#62** Claude (AI) - Wikipedia — _Web: en.wikipedia.org, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#63** Policy on the AI Exponential - Anthropic — _Web: anthropic.com, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#64** EU Artificial Intelligence Act | Up-to-date developments and ... — _Web: artificialintelligenceact.eu, 2026-08-01_ — Tracker del AI Act: el manual remite a fuentes oficiales y tiene «AI Act en la práctica».
- **#65** LLM Leaderboard & AI Model Benchmarks — July 2026 | BenchLM.ai — _Web: benchlm.ai, 2026-08-01_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#66** Advancing responsible AI across Europe — _OpenAI News, 2026-07-31_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#67** Everything That Happened in AI Today (Friday, July 31, 2026) — _The Neuron, 2026-07-31_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#68** Building abundant intelligence — _OpenAI News, 2026-07-31_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#69** Après OpenAI, Anthropic révèle que son IA a obtenu un "accès non autorisé" aux systèmes d'autres organisations — _Google News IA, 2026-07-31_ — Prensa sobre el incidente de julio 2026: ya cubierto en §10.10.4 con tres fuentes primarias.
- **#70** Après OpenAI | L’IA d’Anthropic a accédé sans autorisation aux systèmes d’autres organisations - La Presse — _Google News IA, 2026-07-31_ — Prensa sobre el incidente de julio 2026: ya cubierto en §10.10.4 con tres fuentes primarias.
- **#71** How avatarin built a 24/7 retail agent with GPT-Realtime — _OpenAI News, 2026-07-30_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#72** Cyberattaque, vol de données, autonomie totale… face aux progrès de l’IA, Anthropic et OpenAI demandent à l’Ét — _Google News IA, 2026-07-30_ — Prensa sobre el incidente de julio 2026: ya cubierto en §10.10.4 con tres fuentes primarias.
- **#75** IA : des milliers de cadres, dont des dirigeants d’Anthropic et d’OpenAI, demandent au gouvernement américain  — _Google News IA, 2026-07-29_ — Prensa sobre el incidente de julio 2026: ya cubierto en §10.10.4 con tres fuentes primarias.
- **#76** The OlmoEarth Platform: Geospatial inference at planetary scale — _Hugging Face Blog, 2026-07-28_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#78** MAVEN: Improving Generalization in Agentic Tool Calling — _arXiv AI, 2026-06-01_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#80** LLMs Without Deep Neural Networks: New Architecture, Benefits and Case Study — _arXiv LG, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#81** Uncertainty-Aware and Temporally Regulated Expert Advice in Reinforcement Learning for Autonomous Driving — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#82** EHRBench: An Automated and Reliable EHR-based Benchmark for Clinical Decision Making with LLMs — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#83** Healthcare Mechanisms from Policy-as-Code Search under Strategic Provider Response — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#85** PhyDrawGen: Physically Grounded Diagram Generation from Natural Language — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#86** Structure-Induced Information for Rerooting Levin Tree Search — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#87** Welcome NVIDIA Cosmos 3: The First Open Omni-model for Physical AI Reasoning and Action — _Hugging Face Blog, 2026-06-01_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#88** A Novel Evaluation Metric for Unsupervised Learning in AIS-Based Maritime Anomaly Detection: MADQI — _arXiv LG, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#89** Physically Viable World Models: A Case for Query-Conditioned Embodied AI — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#90** Procedural Generation of First Person Shooter Maps using Map-Elites — _arXiv AI, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#91** QASM-Eval: A Dataset to Train and Evaluate LLMs on OpenQASM-3 Beyond Quantum Circuits — _arXiv LG, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#92** Calibrated Preference Learning: The Case of Label Ranking — _arXiv LG, 2026-06-01_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#95** Anthropic Salip OpenAI, la valeur de l'auteur de Claude atteint presque 1 trillion de dollars américains - VOI — _Google News IA, 2026-05-31_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#96** Google’s Gemini co-leads explain what comes next — _The Neuron, 2026-05-30_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#97** Everything That Happened in AI This Weekend (May 29-31, 2026) — _The Neuron, 2026-05-30_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#98** Everyone Is Tokenmaxxing, and the AI Bill Is Coming Due — _The Neuron, 2026-05-30_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#99** AI Agents and Automation for Beginners: Full Livestream Guide with Timestamps — _The Neuron, 2026-05-29_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#100** A shared playbook for trustworthy third party evaluations — _OpenAI News, 2026-05-29_ — Tras cruzar con el Triaje: CI-HB-1 ya está HECHO (v169, nota s1316-harness-2026-11 en §13.16: qué declarar de un arnés). La guía de OpenAI solo refuerza; a lo sumo enlace opcional.
- **#101** Check out real-life AI prototypes from the Futures Lab. — _Google AI Blog, 2026-05-29_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#102** Take our I/O 2026 quiz, vibe coded in Google AI Studio. — _Google AI Blog, 2026-05-29_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#103** Everything That Happened in AI Today (Thursday, May 28, 2026) — _The Neuron, 2026-05-29_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#104** How Endava builds an agentic organization with Codex — _OpenAI News, 2026-05-28_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#105** 😺 LIVE now: Agents for total beginners — _The Neuron, 2026-05-28_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#106** Everything That Happened in AI Today (Wednesday, May 27, 2026) — _The Neuron, 2026-05-28_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#108** 😼 Robinhood gave AI agents wallets — _The Neuron, 2026-05-28_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#109** Building self-improving tax agents with Codex — _OpenAI News, 2026-05-27_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#110** Warp’s big bet on building open source with GPT-5.5 — _OpenAI News, 2026-05-27_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#113** SciAtlas: A Large-Scale Knowledge Graph for Automated Scientific Research — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#114** RMA: an Agentic System for Research-Level Mathematical Problems — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#115** The Readout Shortcut: Positional Number Copying Dominates Arithmetic CoT Readout in Small Language Models — _arXiv LG, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#118** PathCal: State-Aware Reflection-Marker Calibration for Efficient Reasoning — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#121** Tensor Cache: Eviction-conditioned Associative Memory for Transformers — _arXiv LG, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#122** Latent Cache Flow: Model-to-Model Communication Without Text — _arXiv LG, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#123** MedExpMem: Adapting Experience Memory for Differential Diagnosis — _arXiv LG, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#124** ImProver 2: Iteratively Self-Improving LMs for Neurosymbolic Proof Optimization — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#125** Approximate Machine Unlearning through Manifold Representation Forgetting Guided by Self Mode Connectivity — _arXiv LG, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#126** Mediative Fuzzy Logic: From Type-1 Foundations to Type-2, Type-3 and Quantum Extensions — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#127** NeuroNL2LTL: A Neurosymbolic Framework for Natural Language Translation of Linear Temporal Logic — _arXiv AI, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#128** A new, unique AI dataset for animating amateur drawings — _Meta AI Research, 2026-05-25_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#129** Build faster with Buck2: Our open source build system — _Meta AI Research, 2026-05-24_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#130** Introducing Segment Anything: Working toward the first foundation model for image segmentation — _Meta AI Research, 2026-05-24_ — Paper o artículo de nicho sin relación con el alcance del manual (formación aplicada en IA).
- **#131** How generational differences affect consumer attitudes towards ads — _Meta AI Research, 2026-05-24_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#132** Towards Speed-of-Light Text Generation with Nemotron-Labs Diffusion Language Models — _Hugging Face Blog, 2026-05-23_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#133** OpenAI named a Leader in enterprise coding agents by Gartner — _OpenAI News, 2026-05-22_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#134** 😸 OpenAI solved an 80-year math problem by... disproving it — _The Neuron, 2026-05-22_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#135** AGI Is the Wrong Scoreboard. This 7-Level Framework Explains AI Progress Better — _The Neuron, 2026-05-22_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#136** Specialization Beats Scale: A Strategic Variable Most AI Procurement Decisions Overlook — _Hugging Face Blog, 2026-05-22_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#137** Everything That Happened in AI on Wednesday - Thursday, May 20-21, 2026 — _The Neuron, 2026-05-22_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#138** 😺 Meta used staff as AI training data. Then cut them. — _The Neuron, 2026-05-21_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#139** 😺 Watch LIVE NOW: Building AI Voice Agents w/ LiveKit's Ben Cherry — _The Neuron, 2026-05-21_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#140** Est-il possible d'acheter des actions Anthropic (Claude) ? - Cryptoast — _Google News IA, 2026-05-21_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#141** Google I/O 2026 Was About Turning Every Google App Into an Agent — _The Neuron, 2026-05-20_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#142** Everything That Happened in AI Today (Tuesday, May 19, 2026) — _The Neuron, 2026-05-20_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#143** The next phase of OpenAI’s Education for Countries — _OpenAI News, 2026-05-20_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#144** An OpenAI model has disproved a central conjecture in discrete geometry — _OpenAI News, 2026-05-20_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#145** 😺 Google just put agents in everything — _The Neuron, 2026-05-20_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#146** 😺 🎙️ PODCAST: Can AI Solve Math's Biggest Mystery? — _The Neuron, 2026-05-20_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#147** What the Transformer vs. Post-Transformer debate revealed about AI's next architecture — _The Neuron, 2026-05-19_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.
- **#148** I/O 2026 — _Google AI Blog, 2026-05-19_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#150** Advancing content provenance for a safer, more transparent AI ecosystem — _OpenAI News, 2026-05-19_ — Procedencia de contenido: ya existe «El ecosistema técnico de procedencia» (C2PA).
- **#151** How AI Mode is changing the way people search in the U.S. — _Google AI Blog, 2026-05-19_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#153** A new era for AI Search — _Google AI Blog, 2026-05-19_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#154** OlmoEarth v1.1: A more efficient family of Earth observation models — _Hugging Face Blog, 2026-05-19_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#155** PaddleOCR 3.5: Running OCR and Document Parsing Tasks with a Transformers Backend — _Hugging Face Blog, 2026-05-18_ — Sin ancla clara en el manual y de interés marginal para el lector objetivo.
- **#156** The Open Agent Leaderboard — _Hugging Face Blog, 2026-05-18_ — Leaderboard/agregador o noticia que caduca en semanas; el manual evita fijar clasificaciones.
- **#157** OpenAI and Dell partner to bring Codex to hybrid and on-premise enterprise environments — _OpenAI News, 2026-05-18_ — Anuncio de producto o caso de cliente de una empresa: no es contenido de formación.
- **#158** Import AI 457: AI stuxnet; cursed Muon optimizer; and positive alignment — _Import AI, 2026-05-18_ — Boletín o prensa generalista: sin contenido verificable ni ancla en el manual.

---
Numeración #n = posición en `_archivo/trabajo_juicio/entradas_apendice.json` (orden por fecha descendente).