# Informe de revisión del Cap. 3 (09/12/2026)

Capítulo «De la calidad del dato a la evaluación probabilística» (fragmentos `0071`–`0082`, §3.1–§3.7, más el simulador de métricas `js/widgets/10-rgs-bars.js`). Solo lectura: no se ha cambiado nada del manual. Todo lo de abajo son propuestas pendientes de aprobación.

## A. Problemas a corregir

**A1. El objetivo de aprendizaje no corresponde al capítulo.** «Configurar — Configurarás temperatura, top-p y top-k para 3 niveles de criticidad usando la tabla 3.1» (`0071`). El Cap. 3 no trata temperatura ni muestreo (están en §0.3.3–§0.3.4) y no hay ninguna «tabla 3.1» en el capítulo. Mismo defecto que el A3 del Cap. 2. Propuesta: sustituir por un objetivo que el capítulo sí enseña, p. ej. «Evaluar — Diseñarás un golden dataset y un conjunto de métricas con umbrales para un sistema RAG, y dirás qué métrica detecta cada tipo de fallo (fidelidad, completitud, robustez, equidad)».

**A2. «Lección del mundo real — Cap. 3» (§3.7) no tiene fuente y trae cifras exactas.** ROUGE-L, «rechazaban el 40 %», «tres de los veinte documentos», «inflando las métricas en un 15 %». Busqué el caso y no lo encuentro; el texto no dice que sea un caso compuesto. Incumple el criterio de no-sobreclaim del manual (toda cifra o caso externo lleva fuente y fecha). Hay 7 cajas «Lección del mundo real» en el manual; esta es la del Cap. 3 (las demás, a revisar capítulo a capítulo). Propuesta (a elegir): (a) rotularla «Caso ilustrativo, inventado por el autor para mostrar el mecanismo; no es un caso documentado» y quitar las cifras; o (b) sustituirla por fuentes públicas sobre el mismo mensaje: SummEval (Fabbri et al., arXiv 2007.12626, métricas frente a juicio humano) y la taxonomía de contaminación de datos (arXiv 2407.08716). Para (b) hay que leer ambos artículos antes de escribir nada (hasta ahora solo he visto sus títulos en una búsqueda).

**A3. Los umbrales no son coherentes entre sí y no tienen fuente.**
- §3.4: faithfulness «>0.75 para producción». §3.7: «<0.7: no mostrar la respuesta». El simulador: 0,75 (faithfulness), 0,75 (answer relevance), 0,80 (context recall), 0,70 (context precision) para los colores, y avisos de «alucinación» a <0,60, «retrieval incompleto» a <0,65, «ruido» a <0,55, «no contesta» a <0,65. Cuatro juegos de números distintos.
- La documentación de RAGAS (consultada el 09/12/2026) no da ningún umbral recomendado.
- «Brecha > 15 %» y «preguntas sin respuesta > 20 %» (§3.7) tampoco tienen fuente.
Propuesta: decir una vez, en §3.7, que todos son valores de partida del autor, no de RAGAS ni un estándar; unificar la cifra de faithfulness (0,7 en la tabla de guardarraíles y en el simulador, o la que decidas); remitir al aviso de calibración de §1.5.

**A4. El simulador.**
- Arranca en estado de alarma (faithfulness 0,45) sin aviso visible de que los valores son ilustrativos.
- El diagnóstico afirma una causa: «el LLM está generando desde su memoria de entrenamiento… El problema NO está en el retrieval». Una faithfulness baja solo dice que hay afirmaciones sin soporte en el contexto; la causa puede ser el prompt, contexto con distractores o el juez. Propuesta: «posibles causas», sin «NO».
- «Answer Relevance»: la documentación actual de RAGAS la llama **Response Relevancy** (comprobado el 09/12/2026). Poner ambos nombres.
- Añadir un aviso del estilo del de §2.3 («valores ilustrativos inventados, no medidos; los umbrales son del autor»).

**A5. Definición de Context Recall (§3.4).** El manual dice «¿El retrieval recuperó los documentos relevantes?». En RAGAS, Context Recall necesita una **referencia** (golden) y, en la versión con LLM, es la proporción de afirmaciones de la referencia que el contexto recuperado respalda (hay también variantes sin LLM y por identificadores). Propuesta: reescribir con eso y añadir que sin golden dataset no se puede calcular. Context Precision aparece en el simulador pero no en la tabla: añadir la fila.

**A6. §3.1b, calibración.** «Los clasificadores modernos… tienden a la sobreconfianza — dicen 90 y aciertan 75». Guo, Pleiss, Sun y Weinberger (ICML 2017, arXiv 1706.04599) dicen que las redes modernas están «mal calibradas» y señalan profundidad, anchura, weight decay y batch normalization; el resumen no dice la dirección. Propuesta: citar a Guo et al. 2017 con lo que dicen, rotular «dicen 90 y aciertan 75» como ejemplo inventado, y no extender la afirmación a los LLM (la calibración de los LLM es otro tema, que habría que leer aparte). Platt scaling frente a isotónica es doctrina estándar (documentación de scikit-learn) pero no la he releído hoy.

**A7. §3.3.** «50 pares bien construidos son más valiosos que 500 generados automáticamente» es una opinión sin fuente. Propuesta: «en la experiencia del autor» o quitar la comparación; añadir que con 50 preguntas el margen de error de un porcentaje es de unos ±14 puntos (cálculo propio, intervalo de Wilson al 50 %), igual que en §2.6.

## B. Menores
- §3.7, «pentágono del modelo efectivo»: «del modelado de datos clásico llega un marco…» sin fuente. Pregunta al autor: ¿es propio o de una fuente que citar?
- §3.5: las herramientas nombradas (Great Expectations, dbt, RAGAS, DeepEval, LangSmith) no se han reverificado hoy.
- §3.1, §3.6 y el «Concepto del autor» (96 %): ilustraciones y concepto propio, bien rotulados; sin cambios.

## C. Verificado (09/12/2026)
- RAGAS, métricas disponibles: Context Precision, Context Recall, Faithfulness, Response Relevancy (docs.ragas.io, copia del 09/12/2026). Sin umbrales recomendados.
- RAGAS, Context Recall: definición y necesidad de referencia (docs.ragas.io, copia del 09/12/2026).
- Guo et al. 2017: título, autores, ICML 2017 y lo que dice el resumen (copia del 12/10/2026).
- El recuadro BERTScore/METEOR/perplejidad (v160/v161) ya estaba verificado con texto completo salvo el METEOR de 2005, leído «con una herramienta que resume»; el propio manual lo declara.

## D. No verificado
- El caso del ROUGE-L (A2): no encontrado en la búsqueda; no equivale a que no exista.
- Calibración de los LLM; Platt frente a isotónica con fuente directa.
- Herramientas de §3.5; origen del pentágono.
- No he medido nada: el capítulo no tiene ejercicios de código. Una prueba que sí encajaría es un pequeño experimento de calibración (ECE antes y después de Platt/isotónica con pocos y muchos datos) para apoyar §3.1b; solo si quieres.

## E. Lo que está bien
Matices de §3.2 («fundamentado» no es «vigente») y §3.4 (BERTScore/METEOR/perplejidad) con fuentes y límites honestos; avisos «umbral orientativo… no lo trates como universal»; §3.6 y la comparativa de §3.5 son claras.

## F. Plan
v205 con A1–A7 y los menores que decidas (aprobación en bloque o por puntos). Decisiones tuyas antes: A1 (texto del objetivo), A2 (a o b), A3 (cifra única de faithfulness).
