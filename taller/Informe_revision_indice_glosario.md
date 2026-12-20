# Informe de revisión · Índice de conceptos del autor (0430) y glosario extendido (0431) — 20/12/2026

Estado: propuestas pendientes; nada aplicado. Verificación web a nivel de resumen.

## Verificado
- Índice (0430): 38 filas, los 38 enlaces resuelven a ids existentes.
- Glosario (0431): 111 entradas, únicas y en orden alfabético (coincide con «111 términos»).
- Entradas contrastadas sin cambios: MLA (93,3 % de reducción de la caché KV en DeepSeek-V2), MoE (Mixtral 8×7B ~13B activos de 47B; DeepSeek-V3 ~37B de 671B), Matryoshka (Kusupati et al., NeurIPS 2022, arXiv:2205.13147), RAFT (Zhang et al., 2024), FigStep (2023) y DolphinAttack (2017) en OCR Poisoning, num_ctx de Ollama.

## Errores y propuestas
- O1 (0430, errata): el texto dice «Algunas de estas 30 secciones» y el índice anuncia y lista 38. Proponer «38».
- O2 (0430, cobertura; decisión del autor): secciones con marca «★ Propuesta del autor» o «Concepto del autor» en el cuerpo que no figuran entre las 38: §2.5.3 (El coste que el manifiesto semántico no declara), §10.3 (La entropía acumulada; el propio texto del índice la cita como ejemplo de concepto del autor), §10.5 (El patrón sándwich; «LLM-as-NLU + deterministic execution layer»), §12.5b (La PII como problema de arquitectura) y §13.13 (Red teaming como resistencia a la regresión a la media). Otras marcas halladas (0.4.3, 3.7, 4.7, 5.5e.4, 6.13.6, 9.10.3, 13.12.1, 13.14.5-6, 20.1, 20.6) son menciones o subsecciones de entradas ya listadas; no se comprobaron una por una. Añadir las cinco subiría el recuento a 43 en el título, el texto y los lugares que citen «38».
- O3 (0431, ASR): la entrada presenta como hecho de JailbreakBench «ejecutados con temperatura 0, 0.7 y 1.0» y los objetivos <20 % y <5 % sin calificar, lo contrario de lo corregido en §21.1 (G3, H1). Proponer: «JailbreakBench (Chao et al., 2024; 100 comportamientos adversariales estandarizados); protocolo recomendado (criterio del autor): temperatura 0, 0,7 y 1,0. Objetivos orientativos (criterio del autor, no un estándar): …».
- O4 (0431, Context Window): «128K (GPT-4o), 200K (Claude 3.7) o 1M (Gemini 1.5 Pro)» son modelos antiguos. La página de precios de Anthropic indica ventana de 1M a precio estándar desde Claude 4.6, salvo Haiku 5.5; DeepSeek V4 ofrece 1M (página oficial); Gemini 4 Argon, 1.048.576 (tracker). Proponer «Los modelos actuales llegan a 1M de tokens (p. ej., Claude desde 4.6 salvo Haiku 5.5, DeepSeek V4); la ventana varía por modelo y se consulta en la documentación del proveedor».
- O5 (0431, GRPO): «introducido por DeepSeek (2025)». GRPO se introdujo en DeepSeekMath (Shao et al., arXiv:2402.03300, 5/02/2024) y se popularizó con DeepSeek-R1 en 2025. Proponer «introducido por DeepSeek en DeepSeekMath (2024) y popularizado con DeepSeek-R1 (2025)».
- O6 (0431, cifras sin fuente): FRR «5-15 %» y «12 % aceptable en banca», Golden Dataset 70/20/10 %, Re-ranking «mejora el 8–20 %» y tasa de reformulación «>20 %». Proponer marcar las cuatro como «orientativo (criterio del autor)» salvo el re-ranking, que se marcaría «orden de magnitud sin fuente».

## Fuera de alcance
Tabla de equivalencias (0432) y referencias rápidas (0433 en adelante).
