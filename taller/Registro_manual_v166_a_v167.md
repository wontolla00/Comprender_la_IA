# Registro v166 → v167 (ejecución duradera en §10.4b)

## Qué cambió
- `index.html`: nota `s104b-duradera-2026-11` al final de §10.4b, antes de 10.4c; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-11-29 (d)`) y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v166 en `archivo/`.
- Origen: capa 7 («ejecución duradera») del post «Building AI Agents in 2026: The Ultimate Stack», que el autor pidió explorar a fondo. El post no se cita.

## Verificado
- Artículo de Kiran Prakash (Thoughtworks, martinfowler.com, 10/11/2026), leído vía WebFetch (resumen del fetch, no el texto íntegro): definición, reintentos al-menos-una-vez con clave de idempotencia constante, repetición con código nuevo sobre registro antiguo (versionado), coste de repetición creciente, y lo que NO resuelve (registro = lo visto, no lo ocurrido; memoria e inyección de prompt).
- Preprint arXiv 2610.03140 (fragmento de búsqueda): relanzar una tarea de LLM muestrea otra salida y puede repetir efectos externos; el orquestador debería registrar salidas del LLM y de herramientas.
- Documentación de LangGraph (WebFetch): los almacenes en memoria se pierden al reiniciar; en producción, uno persistente.

## Sin verificar
- La página de LangGraph sobre ejecución duradera no se pudo leer en detalle (el fetch solo devolvió lo de checkpointers): determinismo, tareas y modos de durabilidad no se citan.
- El FAQ del proveedor (Diagrid) sobre cuándo NO usarla es fuente interesada; la fila «normalmente no» lo dice así. No se leyó entero.
- La afirmación de Temporal de que un checkpoint no es ejecución duradera se menciona solo como afirmación de proveedor.
- El manual no se leyó entero: se contrastó con §10.4b, §10.7 y búsquedas de idempotencia/reintentos (una sola mención de idempotencia, en la tabla de niveles).

## Decisiones
- Sin cifras del artículo (reintentos, tiempos de despertar): son de un ejemplo concreto y no se contrastaron.
- No se nombra ningún proyecto propio ni se recomienda ningún runtime.
- Sin push.
