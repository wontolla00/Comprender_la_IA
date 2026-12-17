# Informe de revisión del Cap. 7 — Diagnóstico y optimización RAG (17/12/2026)

Alcance: fragmentos `0185`–`0193` (7.1 a 7.4 y ejercicio), ≈ 6.400 palabras. Remisiones «§» comprobadas por `test_remisiones` (33, 0 problemas). Fuentes revisadas hoy: Anthropic (Contextual Retrieval), documentación de RAGAS (Context Precision), arXiv de Self-RAG y de Late Chunking. Cifras del laboratorio (solape 0,45; −5,8/−4,7; −4,2/−1,6; 190 preguntas) ya contrastadas con HyperRAG en v159 (`Registro_manual_v158_a_v159.md`); no se han vuelto a medir.

## A. Errores o contradicciones (proponer corregir)
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| A1 | 7.4, «umbrales de faithfulness» | La relación que se pide mantener («bloqueo ≤ alerta por interacción ≤ promedio agregado») no la cumplen las cifras del propio manual: bloqueo 0,70, alerta por interacción 0,80, promedio semanal 0,75 (0,80 > 0,75). Además la explicación llama «más permisiva» a la alerta, que con 0,80 es más exigente que el bloqueo. | Reescribir la relación para que coincida con las cifras (p. ej. bloqueo 0,70 < promedio 0,75 < alerta 0,80, ordenadas por sensibilidad) o cambiar una cifra. Decide el autor. |
| A2 | 7.1 widget, Fallo 4 | «Mide Context Precision: ¿el modelo usa el contexto correcto o ignora fragmentos relevantes?». En la documentación de RAGAS, Context Precision evalúa si el recuperador ordena los fragmentos relevantes por encima de los irrelevantes. El propio ejercicio del capítulo lo define bien («contexto recuperado es relevante»). | Sustituir en el widget por una métrica que mida uso del contexto (Faithfulness, o la prueba manual del Paso 3 del protocolo) y dejar Context Precision para el ranking. |
| A3 | 7.2, prefixing con contexto sintético | «Coste típico 0,002 USD/chunk; ~200 USD por 100.000 chunks; reduce la tasa de fallo 10-25 %» no tiene fuente. La fuente primaria de la técnica es Contextual Retrieval de Anthropic (sept. 2024): −35 % de recuperaciones fallidas con embeddings contextuales, −49 % con BM25 contextual y −67 % añadiendo reranking, sobre el top-20; contexto de 50-100 tokens generado con Claude 3 Haiku y *prompt caching*. Además, las herramientas citadas no hacen prefixing: `ContextualCompressionRetriever` es compresión y `SemanticChunker` es chunking semántico. | Citar a Anthropic con fecha y sus tres cifras (marcadas «benchmarks de Anthropic»); retirar o etiquetar «orientativo» el coste por chunk; quitar o corregir las dos herramientas. |
| A4 | Objetivo del capítulo; 7.1; 7.4 | «Aplicando los 5 pasos del Cap.6.5»: la remisión apunta al capítulo equivocado (los cinco puntos son los de §7.1). Además hay «cinco puntos de fallo», «cinco pasos», «protocolo en 15 minutos» de 4 pasos y «Árbol de decisión de 5 pasos» (7.4). | Unificar: «los cinco puntos de fallo (§7.1) y el protocolo de cuatro pasos». |
| A5 | 7.4, plantilla Meridian | «Fallo Tipo 2 (Lost in the Middle)»: en §7.1 el Fallo 2 es Chunking y Lost in the Middle no es uno de los cinco. «Reranking (Cohere o BGE-Reranker, ya vistos en este capítulo)»: los rerankers están en §6.3, no en el Cap. 7. Un reranker reordena por relevancia; situar los fragmentos en los extremos del prompt es otra operación. | Quitar «Tipo 2», remitir a §6.3 y separar «reranking» de «reordenar los extremos». |

## B. Sin fuente, inconsistentes o de proceso
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| B6 | 7.1 vs 7.2 | Solapamiento de chunks «10-15 %» (7.1) frente a «10-20 %» (7.2). | Unificar y marcar orientativo. |
| B7 | Ejercicio | Titulado «7.x» (como el «6.x» de v226). Marcado «Ejecutable» pero usa la API antigua de RAGAS (`question/answer/contexts/ground_truth`, métricas importadas de `ragas.metrics`); la documentación actual recomienda la API de colecciones y da `SingleTurnSample` como legado, con retirada prevista en 1.0. No se ha ejecutado aquí (necesita clave). | Numerar «7.5»; indicar la versión de RAGAS con la que se probó o marcar «no ejecutado en esta edición»; actualizar el código si se puede probar. |
| B8 | 7.3, «Caso real citado, verificado antes de escribirlo» | Voz de proceso en el texto del lector. | «HyperRAG implementa… Seis tests cubren…». |
| B9 | 7.3 y 7.2 | Citas sin identificador: Self-RAG (Asai et al., 2023; arXiv:2310.11511, ICLR 2024) y Late chunking (Günther et al., 2024; arXiv:2409.04701). Los nombres de los tokens de reflexión coinciden con el paper. | Añadir arXiv e ICLR/fecha. |
| B10 | 7.3, «Más allá de faithfulness» | «El re-ranking con diversidad (MMR) no es un refinamiento cosmético sino una contramedida estructural» contra el centrado del recuperador: MMR solo reordena lo que el recuperador ya trajo; si el documento raro no entra en el top-K, MMR no lo recupera. Que embeddings y re-rankers «centren» como el generador se afirma sin fuente. | Suavizar: «MMR reduce la redundancia entre los resultados; no recupera lo que el recuperador no trajo». Tomar de §6.3b el matiz. |
| B11 | 7.1 widget vs tabla | Recall@5 y MRR en el widget; Hit Rate@5 en la tabla y en 7.2/7.4. | Una sola métrica (o explicar la relación) y remitir a §6.5. |
| B12 | 7.2, HyDE | «Funciona porque el espacio de embeddings es más denso entre fragmentos que entre preguntas y fragmentos»: explicación sin fuente (el paper la razona por el cuello de botella denso). Solo se leyó el resumen. | Citar la explicación del paper o quitarla. |
| B13 | 7.2, latencias | «~+200-400 ms» (multi-query); dedup «coseno > 0.95»; «mejora < 5 %»: orientativos sin etiqueta, aunque el aviso «Sobre los umbrales» ya cubre algunos. | Ampliar el aviso a las latencias. |

## C. Estructura y densidad
| # | Dónde | Hallazgo | Propuesta |
|---|---|---|---|
| C14 | 7.3 | El recuadro «Matiz (2026-11)» (Adaptive-RAG, CRAG y la tabla «dónde está cada técnica») pesa ≈ 1.300 palabras, un 20 % del capítulo, y no es diagnóstico. | Mover la tabla al índice temático o a un apéndice y dejar 2-3 frases con remisión. |
| C15 | 7.3 | «Más allá de faithfulness: la fidelidad distribucional» (≈ 330 palabras) es un argumento del Cap. 20 (que ya remite a 20.5). | Mover a Cap. 20 y dejar una remisión; o dejarlo con el matiz de B10. |
| C16 | Apéndices | Pendiente de integrar al llegar: ninguna entrada del apéndice del ai-monitor asignada al Cap. 7. | — |

## PDF que ayudarían a verificar (solo se leyeron resúmenes)
- Adaptive-RAG, Jeong et al., arXiv:2403.14403.
- CRAG, Yan et al., arXiv:2401.15884.
- HyDE, Gao et al., arXiv:2212.10496.
- Contextual Retrieval, Anthropic (página, no PDF; ya consultada).
- Self-RAG (arXiv:2310.11511) y Late Chunking (arXiv:2409.04701): confirmados por título, autores y resumen, no leídos enteros.

## Resultado
Sin cambios aplicados todavía. A y B esperan tu «aplica»; C14, C15 y la numeración «7.5» del ejercicio necesitan tu decisión.
