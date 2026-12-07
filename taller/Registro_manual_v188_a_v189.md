# Registro v188 → v189 (07/12/2026)

**Qué se hizo.** Nota `s88-cache-ambito-2026-12` en §8.8, detrás del caso de la negación. Copia de la v188 en `archivo/Comprender_la_IA_2026_v188.html`.

**Verificado.**
- Fallo en HyperRAG reproducido con dobles de prueba antes de corregirlo: tres de los casos nuevos fallaban (otro usuario y consulta sin sesión; tras borrar la memoria; respuesta genérica servida a un turno con memoria).
- Tras la corrección: `pytest hyperrag/tests`, 1168 pasan y 1 omitido.
- HTML: el balance de etiquetas, los ids duplicados y los enlaces internos rotos son los mismos antes y después.

**No verificado.** Ningún modelo real ni las pantallas. El fallo exigía la memoria activada (viene apagada) y la misma instancia del motor; no consta que haya ocurrido con usuarios reales.

**Sin fuente externa.** Las cuatro preguntas finales son razonamiento de diseño y así se marcan en el texto. El post que motivó la revisión no se cita (Triaje `2026-12-07 (a)`).
