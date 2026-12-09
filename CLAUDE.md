# Comprender la IA (repo git del manual) — memoria de proyecto

Manual técnico autocontenido en **un único HTML** (`index.html`, ~2,9 MB), edición 2026, versión actual en `README.md` y `CHANGELOG.md` (v142 a 30/10/2026). Remoto: `github.com/wontolla00/Comprender_la_IA`. No es software: es el «tercer corpus» del conjunto literario; ver el `CLAUDE.md` de `Obra completa` para las convenciones generales.

## Leer primero
1. `CHANGELOG.md` (la entrada más reciente = estado).
2. `taller/Registro_manual_vNNN_a_vMMM.md` de la última versión (decisiones, verificaciones, qué quedó pendiente).
3. `README.md` (estructura de capítulos; las notas de proceso no van en el texto del alumno, van al CHANGELOG).

## Convenciones
- **Desde v190 `index.html` (raíz) es un archivo GENERADO**: no se edita a mano. La fuente es `manual/src` (fragmentos); se regenera con `python -I manual/dist.py --publicar` (también crea `dist/web/`, versión modular, no versionada). Las pruebas comparan contra `archivo/Comprender_la_IA_2026_v189.html`. Antes de editar texto, lee `manual/informes/` y el CHANGELOG (entrada v190).
- `index.html` es el vigente. Las versiones superadas van a `archivo/Comprender_la_IA_2026_vNNN.html`. Cada cambio de versión: copia la anterior a `archivo/`, sube la versión, añade entrada al `CHANGELOG.md` y un `taller/Registro_manual_vX_a_vY.md`.
- Las secciones **★ Propuesta del autor** son conceptos originales: no las presentes como estándar ni las mezcles con documentación de terceros.
- **No-sobreclaim**: toda cifra, cita o caso externo lleva fuente y fecha; si no se puede verificar, se retira o se marca como hipótesis (el manual documenta la taxonomía de «cita fabricada, cita invertida, conteo sin método»: no incurras en ella).
- El HTML es grande: edita por secciones con búsquedas exactas; no reescribas el archivo entero ni reconstruyas contenido desde una lectura truncada. Comprueba después que el HTML sigue abriendo y que el índice/enlaces internos siguen válidos.
- Nunca publiques (push) sin que el autor lo pida; comprueba antes que no hay material privado en el commit.

## Flujo automático: de un artículo, post o fuente a un cambio en el manual (desde v190)
Cuando el análisis de una fuente implique modificar el manual, hazlo de principio a fin sin que el autor tenga que recordar el proceso. El autor no ejecuta nada: tú haces los commits, los scripts y las comprobaciones.
1. **Triaje.** Entrada en `taller/Triaje_fuentes_externas_2026.md` (fecha, fuente leída en primario, decisión: Integrar / Integrar en pequeño / Observar / Descartar, identificador CI-XX-n) y línea en «Pendientes de veille abiertos» de este archivo. No-sobreclaim: cifras, citas y casos con fuente y fecha; lo no verificable se retira o se marca como hipótesis.
2. **Dónde editar.** Nunca en `index.html` (generado). Edita el fragmento de `manual/src/frag/` (núcleo estable) o la pieza de `manual/src/volatil/<tema>/` si el contenido caduca rápido (precios, modelos, AI Act, herramientas, casos de ciberseguridad, multimodales). Si dudas dónde va, aplica el criterio de las cajas de caducidad (`manual/informes/f5-cajas-caducidad.md`) y pregunta solo si es una decisión de contenido del autor. Edita por búsquedas exactas; no reescribas texto del autor ni las secciones ★ Propuesta del autor.
3. **Versión.** Cada cambio de contenido sube versión (v191, v192…): copia el `index.html` vigente a `archivo/Comprender_la_IA_2026_vNNN.html` ANTES de regenerar; sube `manual/src/edicion.json` y la tabla del `README.md`.
4. **Generar.** `python -I manual/dist.py --publicar` (crea `dist/web/`, `dist/manual-completo.html` y copia el archivo único a `index.html`).
5. **Comprobar** (todas en verde; si falla algo, corrige o registra el mal resultado, nunca lo ocultes): `python3 -I tests/<x>.py` para test_volatil, test_cifras, menciones_movidas, test_reensamblado, test_accesibilidad, test_cajas_caducidad, test_fragmentos_equilibrados, test_resultados_capitulo, test_remisiones, y `tests/test_completo.py index.html archivo/Comprender_la_IA_2026_v189.html`. Si el cambio altera el ensamblado o el CSS de forma intencionada, regenera la referencia `tests/baseline/index.f5.sha256` (comando en `manual/informes/f6-pendientes.md`) y dilo en el CHANGELOG. Comprueba en navegador cuando el cambio sea visual o añada widgets.
6. **Registro.** Entrada en `CHANGELOG.md` y `taller/Registro_manual_vANT_a_vNUEVA.md` con qué se hizo, qué se verificó, qué NO se verificó y los malos resultados (el autor los quiere consignados para posibles artículos).
7. **Commit** en una rama o en `main` según el tamaño; un commit por paso lógico, con los trailers de atribución. **Nunca `git push` sin que el autor lo pida**; antes de cualquier push, comprueba que no hay material privado en los commits.
8. **Cierre.** Resume en pocas líneas qué cambió y qué decisión, si la hay, queda en manos del autor. Si el contenido modificado es volátil, indica que se ve en la página del lector solo tras publicar `index.html` (revisar Settings → Pages: no se halló configuración de despliegue).

## Carpeta archivada
La copia antigua `06_Comprender_la_IA` (v113) se archivó el 2026-10-04 en `../_archivo/`. La referencia es esta carpeta. Solo esa copia conserva `taller/_insert_124b_cardinalidad.html`.

## Pendientes de veille abiertos
- **Auditoría externa de la v122 (23/10/2026)**: corregida en v123–v139 (F-01..F-18) (ver `taller/Registro_manual_v122_a_v123.md` … `v138_a_v139.md`). Pendientes abiertos: contrastar con fichas oficiales las fuentes secundarias del Cap. 22 y la fila OpenAI del Apéndice A, IDs OWASP LLM04–10 cuando la lista oficial esté completa, y revisión jurídica externa de §16.2–§16.4. **Decidido (23/10/2026): los ejemplos 05 y 06 se quedan como código en línea dentro del HTML; no se crean `.ipynb` ni botones de Colab.**
- **BitNet (12/10/2026)**: CI-BN-1..3 en la cabecera «Pendientes abiertos» de `taller/Triaje_fuentes_externas_2026.md`. Nada tocado en `index.html`.
- **Medición de agentes (12/10/2026)**: CI-DM-1 HECHO en v122 (§13.2 y §13.7, recuadros «Matiz (2026-10)»). Detalle en `taller/Registro_manual_v121_a_v122.md`.
- **Cómputo en inferencia (12/10/2026)**: CI-IT-1 HECHO en v122 (nueva §9.7b). Primarios leídos el 16/10; detalle en `taller/Registro_manual_v121_a_v122.md`.
- **Bucles y grafos de agentes (12/10/2026)**: CI-FO-1 HECHO en v122 (contexto fresco en §8.8b, evaluador distinto en la salida 1 de §10.4b y tasa de aprovechamiento). «Aristas falsas» ya estaba en §8.8b.
- **Metacognición y asistencia por IA (12/10/2026)**: CI-MC-1 HECHO en v122 (recuadro «Matiz (2026-10)» en §14.2b; preprint exploratorio, sin lenguaje causal).
- **Retropropagación, ejemplo interactivo (12/10/2026)**: CI-BP-1 HECHO en v117 (§0.1.3). Fuente editable en `taller/widget_retropropagacion.html`; detalle en `taller/Registro_manual_v116_a_v117.md`.
- **Caché KV y prefill/decode (12/10/2026)**: HECHO en v118 (§5.7d). Fuente editable en `taller/widget_kv_prefill_decode.html`; detalle en `taller/Registro_manual_v117_a_v118.md`.
- **MCP de punta a punta (14/10/2026)**: CI-MCP-1 y CI-HL-1 HECHOS en v119 (§10.10.1b y línea en §10.9.4). Fuente editable en `taller/widget_mcp_peticion.html`; detalle en `taller/Registro_manual_v118_a_v119.md`.
- **Inyección que se copia (14/10/2026)**: CI-WM-1 HECHO en v120 (fila en §21.5.1 y recuadro «Matiz (2026-10)»). Detalle en `taller/Registro_manual_v119_a_v120.md`.
- **Ganchos de Copilot Studio (15/10/2026)**: CI-HK-1 en la cabecera «Pendientes abiertos» del Triaje (entrada `2026-10-15 (a)`). Baja; «Observar» hasta que salga de preview o haya otra fuente. Nada tocado en `index.html`.
- **Medición reproducible (16/10/2026)**: CI-AV-1 HECHO en v121 (recuadro «Matiz (2026-10)» al final de §4.3). Detalle en `taller/Registro_manual_v120_a_v121.md`.
- **Inference Engineering (30/10/2026)**: CI-IE-1 HECHO en v141 (recuadro «Matiz (2026-10)» en §5.7d: TPOT, goodput, chunked prefill, caché KV en FP8). Detalle en `taller/Registro_manual_v140_a_v141.md`.
- **Gigantics / anonimización (30/10/2026, entrada `(f)`)**: CI-AN-1 HECHO en v142 (recuadro «Enmascarar no es anonimizar» en §12.x, correcciones en §12.x, §14.y, §4.2 y glosario). Detalle en `taller/Registro_manual_v141_a_v142.md`. Pendiente de decisión del autor en Empreinte: EM-AN-2 (NER en la ruta previa a la API).
- **CUDA Graphs y Chawla «ML tradicional vs LLM» (30/10/2026)**: CI-CG-1 HECHO en v141 (CUDA Graphs nombrado en el bloque overhead-bound de §5.7d). Chawla: «Descartar» (entrada `(d)`).
- **Anti-alucinación en RAG (27/11/2026)**: CI-AB-1 ABIERTO, sin aplicar (§13.9: tasa de abstención frente a *silence rate*, diseño de la negativa). Entrada `2026-11-27 (b)` del Triaje; el trabajo de código salió en Empreinte/HyperRAG (EM-AB-1).
- **GraphRAG agéntico con refuerzo (27/11/2026)**: CI-GR-1 HECHO en v164 (nota `s66-graphr1-2026-11` en §6.6). Entrada `2026-11-27 (a)` del Triaje. Detalle en `taller/Registro_manual_v163_a_v164.md`.
- **Métricas de retrieval, ejemplo resuelto (29/11/2026)**: CI-RM-1 HECHO en v165 (nota `s65-ejemplo-2026-11` en §6.5, cifras propias). Entrada `2026-11-29 (a)` del Triaje. Detalle en `taller/Registro_manual_v164_a_v165.md`.
- **Workflows de Anthropic (29/11/2026)**: CI-WF-1 HECHO en v166 (nota `s102-workflows-2026-11` en §10.2). Entrada `2026-11-29 (c)` del Triaje. Detalle en `taller/Registro_manual_v165_a_v166.md`.
- **Ejecución duradera (29/11/2026)**: CI-DX-1 HECHO en v167 (nota `s104b-duradera-2026-11` en §10.4b). Entrada `2026-11-29 (d)` del Triaje. Detalle en `taller/Registro_manual_v166_a_v167.md`.
- **PII en la ingesta (29/11/2026)**: CI-PV-1 HECHO en v168 (nota `cap12x-ingesta-2026-11` en §12.x). Entrada `2026-11-29 (e)` del Triaje. Detalle en `taller/Registro_manual_v167_a_v168.md`.
- **Kosmyna en §20.3 (03/12/2026)**: v182 precisa el estado del preprint y avisa de una cifra circulante («12 % frente a 89 %») no hallada en el texto (CI-KM-1). Detalle en `taller/Registro_manual_v181_a_v182.md`.
- **OWASP LLM en §21.8 (06/12/2026)**: v183 completa los identificadores LLM04–LLM10 contra el README oficial del proyecto, reordena la tabla y corrige la fecha de publicación de la lista (4/8/2026; el 1/9 era el comunicado de prensa) (CI-OW-1). Detalle en `taller/Registro_manual_v182_a_v183.md`.
- **Skills de Uber en §10.9.8 (06/12/2026)**: v184 añade una nota con lo verificado en el blog de ingeniería de Uber sobre evaluación de skills (CI-UB-1). Detalle en `taller/Registro_manual_v183_a_v184.md`.
- **Medir la alucinación en §0.4.6 (06/12/2026)**: v185 añade una nota con cinco pruebas públicas y lo que mide cada una (CI-HB-1). Detalle en `taller/Registro_manual_v184_a_v185.md`.
- **Revisión Cap. 2 (09/12/2026)**: v202–v204 aplican el informe (tabla de similitudes medida, simulador rotulado, Neo4j/Palantir/§2.4b con fuente). Detalle en `taller/Registro_manual_v201_a_v202.md` … `v203_a_v204.md`. Pendientes abiertos: (1) la cardinalidad de Neo4j solo consta en copias del README (23 y 28/10/2026), releer en vivo; (2) las pruebas de Playwright del repo (`test_navegador`, `test_persistencia`, `test_volatil_nav`, `test_volatil_visual`) no corren en el entorno cloud: ejecutarlas en local tras cambios de interfaz; (3) Cap. 3 y siguientes sin revisar.
- **Corrección de la nota de alucinación (07/12/2026)**: v186 corrige AA-Omniscience (v1.1, 3.000 preguntas) y HalluHard (con y sin web). Detalle en `taller/Registro_manual_v185_a_v186.md`.
- **FACTS Grounding en §0.4.6 (07/12/2026)**: v187 añade una fila con las puntuaciones de Kaggle (14/11/2026). Detalle en `taller/Registro_manual_v186_a_v187.md`.
- **Context Rot y RIKER en §0.4.6 (07/12/2026)**: v188 añade Context Rot y matiza RIKER con los datos de Qwen3. Detalle en `taller/Registro_manual_v187_a_v188.md`.
- **Ámbito de la caché semántica (07/12/2026)**: v189 añade en §8.8 la nota `s88-cache-ambito-2026-12` (CI-GW-1). Detalle en `taller/Registro_manual_v188_a_v189.md`.
- **Tablas en móvil (03/12/2026)**: v181 añade una regla de estilo para que las tablas se desplacen dentro de su recuadro en pantallas de hasta 768 px (CI-MV-1). Detalle en `taller/Registro_manual_v180_a_v181.md`.
- **Corrección visual (03/12/2026)**: v180 acorta dos etiquetas de la figura de 11 pasos del Cap. 0 que se solapaban. Detalle en `taller/Registro_manual_v179_a_v180.md`.
- **Modelos de decisión tipada (02/12/2026)**: v179 añade en §12.4b el estudio independiente de Rastogi (CI-JV-1). Detalle en `taller/Registro_manual_v178_a_v179.md`.
- **Corrección de la nota de contexto (02/12/2026)**: v178 reescribe la columna de riesgos y los límites de `s1096-cuatro-maniobras-2026-12` tras la lectura completa de ambos artículos. Detalle en `taller/Registro_manual_v177_a_v178.md`.
- **Ingeniería de contexto (02/12/2026)**: v177 añade en §10.9.6 la nota `s1096-cuatro-maniobras-2026-12` (CI-CE-1). Detalle en `taller/Registro_manual_v176_a_v177.md`.
- **Fuga de datos (02/12/2026)**: v176 añade §13.2b (CI-FL-1) con la nota `cap132b-fuga-2026-12`. Detalle en `taller/Registro_manual_v175_a_v176.md`.
- **Figura-síntesis Cap. 0 (02/12/2026)**: v175 la amplía a 11 pasos (posición y softmax). Detalle en `taller/Registro_manual_v174_a_v175.md`.
- **Familias de redes (02/12/2026)**: v174 añade en §0.1.4 la tabla de arquitecturas previas (nota `s014-familias-2026-12`); cierra la parte opcional de CI-AR-1.
- **Redes recurrentes (02/12/2026)**: CI-AR-1 HECHO en v173 (§0.1.3b con dos ejemplos interactivos y la nota `s013b-recurrentes-2026-12`). Entrada `2026-12-02 (c)` del Triaje. Detalle en `taller/Registro_manual_v172_a_v173.md`.
- **¿Uno o varios agentes? (02/12/2026)**: CI-MA-1 HECHO en v172 (nota `s102-cuando-varios-2026-12` en §10.2, párrafo en §10.3 y errata en la tabla de anti-patrones). Entrada `2026-12-02 (a)` del Triaje. Detalle en `taller/Registro_manual_v171_a_v172.md`.
- **Zona de deformación moral (01/12/2026)**: CI-MC-1 HECHO en v171 (nota `s142b-crumple-2026-12` en §14.2b). Entrada `2026-12-01 (b)` del Triaje. Detalle en `taller/Registro_manual_v170_a_v171.md`.
- **Descargar vs rendirse (01/12/2026)**: CI-CS-1 HECHO en v170 (nota `s203-descarga-2026-12` en §20.3). Entrada `2026-12-01 (a)` del Triaje. Detalle en `taller/Registro_manual_v169_a_v170.md`.
- **Benchmarks de agentes y harness (30/11/2026)**: CI-HB-1 HECHO en v169 (nota `s1316-harness-2026-11` en §13.16). Entrada `2026-11-30 (a)` del Triaje. Detalle en `taller/Registro_manual_v168_a_v169.md`.
- **Código heredado con IA (26/11/2026)**: CI-LG-1 HECHO en v163 (nota `s13152-heredado-2026-11` en §13.15.2). Entrada `2026-11-25 (b)` del Triaje. Detalle en `taller/Registro_manual_v162_a_v163.md`.
- **¿Hace falta un LLM? (26/11/2026)**: CI-LL-1 HECHO en v162 (fila previa en la tabla de §10.2 y nota `s102-sinllm-2026-11`). Entrada `2026-11-26 (b)` del Triaje, «Integrar en pequeño». Detalle en `taller/Registro_manual_v161_a_v162.md`.
- **Métricas de evaluación (25/11/2026)**: CI-ME-1 HECHO en v160 y completado en v161 (nota `s34-similitud-2026-11` en §3.4: BERTScore, METEOR, perplejidad). Entrada `2026-11-25 (a)` del Triaje, «Descartar» como contenido nuevo. Detalle en `taller/Registro_manual_v159_a_v160.md` y `taller/Registro_manual_v160_a_v161.md`.
