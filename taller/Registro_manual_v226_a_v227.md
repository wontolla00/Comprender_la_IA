# Registro v226 → v227 (17/12/2026)

Aplicados los puntos A1–A5 de `Informe_revision_cap7.md` (errores y contradicciones del Cap. 7).

## Qué se hizo
- A1: umbrales de faithfulness reordenados como 0.70 ≤ 0.75 ≤ 0.80 (bloqueo ≤ promedio ≤ alerta). Se eligió corregir la regla y no las cifras, que aparecen también en la tabla de 7.4, en §7.3 y en el Cap. 3.7. Decisión de diseño mía, revisable.
- A2: Fallo 4 del widget de 7.1: Faithfulness en lugar de Context Precision (documentación de RAGAS: Context Precision evalúa si el recuperador ordena los relevantes por encima de los irrelevantes).
- A3: prefixing con contexto sintético con la evidencia de Anthropic; coste retirado.
- A4: remisiones y recuentos («5 pasos del Cap.6.5», «5 pasos»).
- A5: reranking vs. reordenación por posición en la plantilla Meridian y en el árbol; «ya vistos en este capítulo» → §6.3.

## Qué se verificó
- Cifras de Anthropic (35/49/67 %, 50-100 tokens, Claude 3 Haiku) en resultados de búsqueda de la propia página de Anthropic y de prensa técnica; no se leyó la página completa.
- Definición de Context Precision en la documentación actual de RAGAS.

## Mal resultado / error mío
- El informe señalaba «Fallo Tipo 2 (Lost in the Middle)» como incorrecto. Era un falso positivo: el árbol de 7.4 usa su propia numeración de tipos y coincide. Se mantiene el texto.
- Coste de Contextual Retrieval: no se pudo confirmar; se retiró en lugar de sustituirlo.

## Tests
test_volatil (2 textos de v189 declarados en EDITADOS), test_cifras, test_reensamblado (línea base regenerada), test_accesibilidad, test_cajas_caducidad, test_fragmentos_equilibrados, test_resultados_capitulo, test_remisiones (33, 0 problemas), test_completo (1085 ids, 0 problemas). menciones_movidas: 1 preexistente (§2.4b).
