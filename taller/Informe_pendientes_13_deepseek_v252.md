# Informe — blog de Anthropic (0304), ganchos de Microsoft (0312) y fecha de DeepSeek-V4
Fecha: 21/12/2026. Solo lectura; propuestas X1 y X2 a la espera de aprobación. Lecturas con WebFetch/WebSearch (resumen).

## 1. Blog de Anthropic, 3/06/2026 (0304) — CONFIRMADO
«How Anthropic enables self-service data analytics with Claude» (firmado por Josh Cherry, Clement Peng, Johanne Jiao, Justin Leder y Chen Chang). Confirmados en el texto del blog: «didn't exceed 21% on our evals» sin skills; «consistently above 95% in aggregate» y «regularly around 99% in certain domains» con skills; deriva de la precisión offline «from ~95% at launch to ~65% over a month» antes de tratar el mantenimiento como un problema de ingeniería. El resumen no daba el texto literal de «están mal en semanas»; el sentido (los documentos van mal en semanas) coincide.
Matiz (X1): la introducción del blog da dos cifras: «95 % de las consultas de analítica empresarial automatizadas» y «~95 % de precisión en conjunto» (páginas ES y FR de Anthropic, InfoQ). La salvedad del manual («el 95 % de su introducción es la cuota de consultas automatizadas, no una precisión») omite la segunda.

## 2. Ganchos de Copilot Studio (0312) — CONFIRMADO, con fuente primaria
Blog técnico de Microsoft (microsoft.github.io/mcscatblog, «Hooks in Copilot Studio»): publicado el 12/10/2026, actualizado el 6/11/2026; vista previa pública para agentes con el arnés de GitHub Copilot. Falla abierto: «if a hook errors, times out, or returns an unreadable response, execution continues with default behavior»; recomienda aplicar las reglas esenciales de forma independiente en la herramienta o el servicio subyacente; no menciona interruptor de fallo cerrado. La fecha del 6/10/2026 de Towards AI (fuente secundaria) no coincide con la entrada del blog (12/10/2026). Es un blog técnico, no documentación de producto. No confundir con los ganchos de Azure SRE Agent (learn.microsoft.com; `failMode` allow o block, otro producto).

## 3. DeepSeek-V4 — fecha e identificador
- Lanzamiento de la vista previa: 24/04/2026 (noticia de la API de DeepSeek y ficha del modelo); modelo Pro 1,6 T (49 B activos) y Flash 284 B (13 B activos), 1 M de contexto.
- Informe técnico: arXiv 2606.19348, título «DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence»; la ficha de arXiv da v1 de 2026-04-26 y Hugging Face «Published on Apr 26»; la propia noticia de DeepSeek enlaza el ID 2606.19348. La discrepancia del prefijo 2606 (junio) con el envío de abril no se resuelve con lo leído.
- El manual no cita el identificador y dice «abril 2026» en §5.7d (0126): correcto. Sin cambios. Si se cita el informe: «arXiv 2606.19348, v1 de 26/04/2026 según la ficha».

## Propuestas
- X1 (0304): sustituir «y el «95 %» de su introducción es la cuota de consultas automatizadas, no una precisión» por «y su introducción da dos cifras distintas: el 95 % de las consultas automatizadas y ~95 % de precisión en conjunto».
- X2 (0312): sustituir «La documentación de Microsoft sobre ganchos (Hooks in Copilot Studio, vista previa pública anunciada el 6/10/2026 según una fuente secundaria)» por «El blog técnico de Microsoft sobre ganchos (Hooks in Copilot Studio, 12/10/2026, actualizado el 6/11/2026; vista previa pública para agentes con el arnés de GitHub Copilot)».
