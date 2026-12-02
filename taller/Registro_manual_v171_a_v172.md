# Registro v171 → v172 (¿uno o varios agentes?, §10.2; §10.3; errata)

## Qué cambió
- `index.html`: nota `s102-cuando-varios-2026-12` en §10.2, tras la nota de los cinco workflows y antes de 10.2b; párrafo nuevo en §10.3 tras el aviso «Antes de leer esta fórmula»; corrección de una celda de la tabla de anti-patrones; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-12-02 (a)` y correcciones a `2026-11-30 (b)`) y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v171 en `archivo/`.
- Origen: el post de la entrada `2026-11-30 (b)` (Observar, CI-MA-1 condicionado a leer los primarios). Se fue a los seis primarios y se leyeron enteros. Ningún post se cita.

## Verificado (PDF leídos)
- OpenAI, guía de agentes (34 p.): maximizar primero un solo agente; criterios de división (lógica con muchas ramas; herramientas numerosas o solapadas).
- Anthropic, «Building multi-agent systems: when and how to use them» (23/01/2026; versión francesa de 22 p. y página web): tres casos (contexto, paralelismo, especialización), 3–10× tokens, división por contexto y no por tipo de trabajo, subagente verificador y «victoria precoz».
- Anthropic, «How we built our multi-agent research system» (13 p.): ~15× tokens frente a un chat; el uso de tokens explica el 80 % de la varianza en BrowseComp; mal encaje con contexto compartido o muchas dependencias.
- Kim et al., arXiv 2512.08296 v3 (44 p.; texto completo, tablas del apéndice solo en cifras): 260 configuraciones, presupuesto igualado; de +80,8 % a −70,0 %; umbral de ~45 %; amplificación de errores 1,0 / 4,4 / 5,1 / 7,8 / 17,2, no significativa tras controlar (p = 0,658); el umbral es el resultado más robusto (p = 0,004 con errores agrupados; p de Holm = 0,018).
- Tran y Kiela, arXiv 2604.02460 v2 (27 p.): a igual presupuesto de razonamiento, un solo agente iguala o supera; el multiagente compite con el contexto degradado; artefactos en el control de presupuesto por API.
- Jwalapuram et al., arXiv 2606.13003 v2: los multiagente automáticos rara vez superan a un solo agente con autoconsistencia (hasta ~10× de coste); la orquestación determinista diseñada por expertos sube a GPT-5 de 57,0 % a 96,5 % en su benchmark sintético; el verificador favorece las primeras respuestas.

## Sin verificar
- Las cifras de Anthropic son de pruebas internas, sin metodología; no hay dato propio que las respalde.
- Las figuras de Kim et al. (solo se leyeron los números de las tablas y el texto): no se comprobó ninguna contra el código ni los datos del repositorio de los autores.
- La página web de Anthropic se leyó resumida por una herramienta y se contrastó con el PDF francés; el texto incluye menciones posteriores a la fecha de publicación (Opus 4.5, agentes gestionados), así que la página se ha editado desde enero.
- Que «el multiagente rinde por el cómputo extra» es una lectura del manual a partir de Tran y Kiela y Jwalapuram; ninguna fuente lo demuestra para todos los casos.

## Decisiones
- Nota en §10.2, junto a la tabla que decía «con mucha precaución» sin criterios; el párrafo de §10.3 solo añade la medida, sin tocar la fórmula ni su advertencia.
- **Errata** de la tabla de anti-patrones: «latencia y coste» pasa a «tokens y coste», con la latencia aparte y sin cifra. Escrita en CHANGELOG, no en silencio.
- El criterio resultante (contexto primero, presupuesto igual, flujo determinista antes que enjambre) se marca como lectura del manual.
- Sin nombrar proyectos propios (el repositorio es público). Lo que afecta a Auditra va en notas privadas.
- Sin push.

## Correcciones a la entrada del Triaje `2026-11-30 (b)` (aplicadas en el mismo turno)
- arXiv 2606.13003: la entrada daba como contenido principal «las comparaciones rara vez controlan el presupuesto». Es cierto como afirmación de su introducción, pero su aportación propia es otra (evaluación sistemática frente a autoconsistencia y diagnóstico en un benchmark sintético).
- arXiv 2512.08296: el estudio completo (v3) usa 260 configuraciones; la cifra de 180 que daba la entrada aparece en el pie de la figura de costes, donde cuenta solo los cuatro benchmarks con coste completo, así que no era errónea para ese subconjunto pero no describe el estudio. El rango «39–70 %» no es de las tareas secuenciales en general, sino la degradación de los sistemas multiagente en PlanCraft (de −39,1 % a −70,0 %).
