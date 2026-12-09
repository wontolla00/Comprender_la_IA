# Registro v204 → v205 (09/12/2026)

**Qué se hizo.** Parte del `taller/Informe_revision_cap3.md` que no requería decisión (A4–A7). Aprobado por el autor («resuelve los problemas sobre los cuales no haya que tomar ninguna decisión»). v204 queda en `archivo/Comprender_la_IA_2026_v204.html`.

**Texto retirado (literal) y nuevo.**
- §3.4, tabla: `Answer Relevance (RAGAS)` → `Answer Relevance (RAGAS; en su documentación actual, Response Relevancy)`. `¿El retrieval recuperó los documentos relevantes?` → `¿El contexto recuperado respalda lo que dice la respuesta de referencia?`, y a «Para diagnosticar…» se añade `Necesita una referencia (tu golden dataset de §3.3).` Fila nueva: Context Precision, `¿Lo recuperado es pertinente, o trae ruido?`.
- §3.4, simulador: aviso `Valores ilustrativos inventados, no medidos: los colores y los avisos del simulador usan umbrales del autor, no de RAGAS (que no recomienda ninguno).` En `10-rgs-bars.js`: `🔴 Alucinación detectada` → `🔴 Posible alucinación`; `el LLM está generando desde su memoria de entrenamiento, no desde el contexto. El problema NO está en el retrieval — está en el modelo o en el prompt.` → afirmaciones sin soporte en el contexto, con causas posibles (modelo, prompt, contexto, evaluador); `El problema está en el embedding o en el chunking, no en el LLM.` → `Es probable que el problema esté en la recuperación (embedding, chunking, cobertura), no en el LLM.` **No se tocaron los números de umbral** (A3 pendiente).
- §3.1b: `los clasificadores modernos (y los scores de confianza que devuelven muchos pipelines de IA) tienden a la sobreconfianza — dicen 90 y aciertan 75.` → redes modernas «suelen estar mal calibradas» (Guo, Pleiss, Sun y Weinberger, ICML 2017, arXiv:1706.04599), ejemplo del score 90/75 rotulado como inventado, y aclaración de que los LLM no se tratan aquí.
- §3.3: `50 pares bien construidos son más valiosos que 500 generados automáticamente.` → `En la experiencia del autor, …` + margen de error de ±13 puntos con 50 preguntas.

**Verificado.** Nombres y definiciones de RAGAS (docs.ragas.io, copia del 09/12/2026); Guo et al. 2017 (copia del 12/10/2026); margen de Wilson: calculado el 09/12/2026 (n = 50, p = 0,5, 95 %: ±13,4; n = 20: ±20,1, consistente con el ±20 de §2.6).

**No verificado.** La definición de Context Precision en RAGAS (la fila nueva es genérica a propósito). Que «Posible alucinación» sea el rótulo ideal. El informe decía ±14 puntos para n = 50: el cálculo da ±13; se usó 13.

**Comprobado.** Pruebas de contenido y `test_completo` (1.083 ids) en verde; Chromium: el simulador muestra el aviso y la fila nueva, el diagnóstico cambia al mover los deslizadores, sin errores de página.

**Fallos.** `test_volatil` exigió declarar dos textos editados (§3.1b y la celda de Context Recall); el primer estado del simulador seguía rotulando «Alucinación detectada» y se cambió tras verlo en el navegador. Hash del baseline actualizado.
