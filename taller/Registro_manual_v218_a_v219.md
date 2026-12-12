# Registro v218 → v219 (12/12/2026)

**Contexto.** Petición del autor: reflejar en el manual, en el capítulo que corresponda, el análisis de estabilidad de una decisión con umbral (resultados, conclusiones y recomendaciones). Datos y detalle: `taller/Registro_evaluacion_recuperacion_chunking.md` (sección «Estabilidad de una decisión agéntica entre sesiones y redacciones») y `taller/datos_evaluacion/` (`resultados_sesiones_qwen2.5_14b_prob.jsonl`, `tabla_sesiones_qwen2.5_14b.md/.csv`).

**Dónde.** §4.3 «El problema de la reproducibilidad» (fragmento 0086), tras el recuadro «Matiz (2026-10)»: es la sección que ya trata la no-reproducibilidad de la salida y la medición repetida. §8.4 (fragmento 0199): una frase de remisión en la métrica de robustez. No se tocó el Cap. 10: la recomendación de banda de escalado se queda en §4.3 para no repartir la misma medición en tres sitios.

**Cambios.**
- 0086: recuadro «🔎 Medición propia (2026-12) · ¿Qué mueve más una decisión con umbral: la sesión o la redacción?» con escenario y método, tres resultados, tabla de un envío (75/45/80/25), lectura, cinco recomendaciones (criterio del autor, no estándar) y límites.
- 0199: párrafo de remisión a §4.3.
- `edicion.json` v219; archivo de la v218 en `archivo/`.

**Verificación de cifras** (recalculadas desde el `.jsonl`): rango medio entre sesiones 1,56 y entre redacciones 26,97 (cociente 17,3; máximo 55); 42 de 48 celdas idénticas; 12 de 432 valores desviados (2,8 %); inglés mínimo o empatado en 12 de 12 envíos; pregunta complementaria máxima o empatada en 10 de 12; con umbral 70, 3 de 12 envíos dependen de la redacción y 0 de 48 celdas son inestables entre sesiones.

**Corrección de una cifra propia.** En el registro y al autor se había dicho «unas 43 veces» (dispersión entre redacciones frente a entre sesiones); ese cociente comparaba un rango (26,97) con una desviación típica (0,62), que no son homogéneos. Comparando rango con rango sale 17,3. El manual usa 17; el registro del taller y el índice se corrigen en el mismo commit.

**No aplicado / límites.** Un modelo, escenario sintético, 9 sesiones en menos de una hora del mismo día; falta otro día y tras reiniciar el servidor; falta el modo `sino` (logprobs) y un control de la hipótesis de la petición anterior. Las redacciones R1 y R2 no son equivalentes en significado exacto, y el texto lo declara. No se publica (push) sin petición del autor.
