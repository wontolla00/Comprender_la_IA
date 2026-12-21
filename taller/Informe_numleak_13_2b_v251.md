# Informe — NumLeak (#94) para §13.2b, fila «Contaminación del benchmark»
Fecha: 21/12/2026. Solo lectura; propuesta W1 a la espera de aprobación. Lecturas con WebFetch (resumen): ficha arXiv y HTML v1 (texto visible hasta el carácter 100000 de 413973).

## Fuente
- «NumLeak: Public Numeric Benchmarks as Latent Labels in Foundation Models», Anany Kotawala (Princeton University), arXiv 2605.30393, cs.LG; única versión v1, 28/05/2026 (el apéndice del ai-monitor la fechaba el 2026-06-01, fecha de recogida). La ficha de arXiv indica aceptación en el taller MemFM de ICML 2026; el HTML leído no lo confirma. Es un preprint, no un artículo revisado en revista.

## Cifras comprobadas
- Rendimiento mensual del mercado (Mkt-RF, Fama-French), muestra de 40 meses (fechas no vistas): correlación de Pearson agrupada 0,97–0,99 en 3 semillas; por modelo, Opus 4.7 = 0,99 y Sonnet 4.6 = 0,97.
- Otras series (desempleo de EE. UU., IPC, temperatura NOAA): «fidelidad comparable» sin valores de r en lo leído. El apéndice del ai-monitor generalizaba a «series públicas» con r = 0,97–0,99: el rango es de Mkt-RF.
- Señal de «sentimiento» pedida solo por fecha, con Sonnet: r = 0,74 frente al Mkt-RF real; al descontar el Mkt-RF que el propio modelo recordaba, r = 0,02. La especificación exacta de la regresión no se vio.
- Conjunto de meses recientes (2025-2026): tasa de respuesta 21-57 %; r ≈ 0,99 en los meses respondidos.
- Defensa de una línea en el prompt de sistema: bloquea el 99,8 % de un conjunto de ataques de un solo turno no adaptativos (no se usa en el manual).

## Límites declarados por el autor
Producción observacional, fijada a fechas de consulta e identificadores de modelo; el estudio de caja blanca usa Qwen-2.5-1.5B y «no puede fijar» el mecanismo en modelos de frontera; ataques no adaptativos y un solo juez LLM.

## Propuesta W1 (0293, fila «Contaminación del benchmark», tercera columna)
Añadir tras «…porque el modelo conoce el test.»: «Con datos numéricos fechados ocurre igual: en un preprint de mayo de 2026 (Kotawala, arXiv 2605.30393; observacional y de un solo autor), dos modelos de frontera reproducían los rendimientos mensuales del mercado con r = 0,97–0,99, y una señal de «sentimiento» pedida solo por fecha (r = 0,74 con el dato real) caía a r = 0,02 al descontar lo que el modelo recordaba: una evaluación con datos públicos fechados puede medir memoria, no habilidad.»
Sin cambios en la columna 4 («Evaluar con ejemplos propios y recientes…»), que ya recoge la medida.
