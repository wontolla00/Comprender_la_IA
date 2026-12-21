# Registro de cambios del manual: v250 → v251 (20/12/2026)

Trabajo de revisión de apéndices y referencias, sin cambios de estructura. Informes de cada bloque en `taller/Informe_revision_*.md`; cada propuesta se aplicó solo tras aprobación del autor.

## Bloques revisados y commits
- Guía de costes A.1–A.3 (0418–0424): informe `2a96358`, aplicado M1–M8 `da1d8da`. Precios de lista releídos el 20/12/2026; filas obsoletas (Fable 5.1, Argon 2/10) corregidas; «0,1× en gpt-6.1-sol» era 0,05×; remisión de A.3 a §5.7c.
- Autoevaluaciones (0425–0429): informe `9e8eb59`, aplicado N1–N3 `dba3936`. La rúbrica C1.3 citaba un recuadro inexistente; ahora enlaza a §20.2.
- Índice de conceptos y glosario (0430–0431): informe `fbb2a21`, aplicado O1–O6 `e9f16f4`. El índice decía «30 secciones» y listaba 38; ahora 43. Corrección propia: la marca atribuida a §12.5b es de §12.6.
- Equivalencias y referencias rápidas (0432–0439): informe `6b51bc4`, aplicado P1–P5 `ea37249`. Tres remisiones erróneas.
- Referencias técnicas (0444–0449): informe `962bf57`, aplicado Q1–Q7 `1c383c1`. KuzuDB archivado; Jina Reranker v3 con licencia CC-BY-NC-4.0; ColBERTv2 NAACL 2022.
- Apéndice D (0456–0460): informe `d2068ae`, aplicado R1–R6 `68c71ce`. Razonamiento facturado como salida; Estonia es un acuerdo sin fecha.

## Pruebas (resultado)
- test_cifras, test_accesibilidad (695 th con scope), test_remisiones (33/0), test_resultados_capitulo (0), test_cajas_caducidad (0), test_fragmentos_equilibrados (0): OK.
- test_completo contra v189: 1087 ids, 0 problemas.
- menciones_movidas: 1 fallo preexistente (§2.4b), sin cambios.
- test_volatil: falló al principio por 23 textos de v189 reescritos a propósito (guía de costes y apéndices); añadidos al EDITADOS (# v251, prefijos de 80 caracteres); OK con 6460 textos.
- test_reensamblado: la baseline cambió por las ediciones; regenerada.

## Pendiente (no incluido)
- Verificaciones a nivel de resumen (WebSearch/WebFetch): precios de Google y DeepSeek, KuzuDB/LadybugDB (un mantenedor en un foro), Jina (18 idiomas), D.1 (fuentes secundarias).
- Sin contrastar: «93 idiomas» de Jina, BGE en CPU, documentación en español de PropertyGraphIndex, traducciones de Hugging Face, comunidad LangChain, +39–67 % de MTP.
- Contradicción abierta: créditos gratuitos de Hugging Face; nombre «GPT-6.2» frente a «gpt-6.3-astra» en un resumen de la página de precios de OpenAI.
- Índice temático interactivo (0452): widget sin texto estático, no revisado.

## Verificaciones posteriores (20/12/2026)
Aplicadas S1–S8 de `Informe_verificaciones_pendientes_v251.md`: 0369 (HF sin créditos gratuitos), 0419/0422 (GPT-6.3 Astra, fila gpt-6.1-terra, Flash-Lite verificado, DeepSeek-flash = V4.1-Flash-1214), 0414 (licencias contrastadas), 0445 (autores Late Chunking, latencia BGE), 0446 (LadybugDB/RyuGraph), 0447 (langchain-classic), 0460 (MTP con fuente), 0449 (recursos en español). v251 regenerada con estos cambios.

Fuentes del Cap. 20 y OWASP: aplicadas T1-T4 y T6 (0380, 0382, 0396) y la frase del estudio de 10 minutos en 0382. v251 regenerada.

Evaluaciones fechadas de 9.1/9.5: aplicadas U1-U3 (0211 y 0215 volátiles). v251 regenerada.

Fechas del Cap. 13: aplicadas V1-V3 (0310 y 0312; el matiz de ganchos está en 0312, no en 0313). v251 regenerada.

## Pendientes consolidados tras v251 (20/12/2026)
- Cap. 13: el 21 % a 95 % de 0304 está confirmado por el blog del 3/06/2026; la deriva de ~95 % a ~65 % solo por citas de terceros (no vista en el texto del blog). Rabanser/Kapoor, Zhang, LangChain y Ziftci et al. confirmados a nivel de resumen. Sin verificar: Lab RT «99,4 % Mistral-7B» (marcada), Qwen3.6 MMLU (marcada), cifras propias y caso 4 de 0312, y la recomendación de Microsoft de no usar un gancho como única salvaguarda.
- NumLeak (#94): HECHO en v251 (W1, fila «Contaminación del benchmark» de §13.2b, 0293).
- Cap. 10: residuos; Cap. 9: B13 y título de §9.1 (ARC-AGI-3); DeepSeek-V4 fecha e identificador.
- 0475: cifras de FACTS Grounding (necesita captura o PDF de David); afiliaciones «Axiom, Amherst y Barnard» sin verificar.
- Cap. 21: textos originales de las demás páginas volátiles de OWASP sin leer entrada por entrada.
- Índice temático interactivo 0452 (widget) sin revisar; prueba visual del widget 9.9 pendiente.
- Ejercicio 7.5 (RAGAS) sin ejecutar; C20 (dividir Cap. 6) y decisión de dividir el Cap. 5; decisión sobre mover §11.5b / tabla 0266.
- CLAUDE.md: línea «Pendientes de veille abiertos» del Cap. 8 por actualizar.
- v252 (archivar v251) y push de v251: no solicitados.
