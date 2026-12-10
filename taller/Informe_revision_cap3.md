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

## G. Actualización del 09/12/2026 (lectura de los documentos para A2)

Leídos los tres documentos que aportó el autor. Lo que dicen, y lo que no:

- **Lin (2004), ROUGE** (ACL Workshop on Text Summarization Branches Out; PDF aportado). ROUGE-L es una medida F basada en la subsecuencia común más larga; en DUC se fija β→∞, así que solo cuenta el recall. Correlación de Pearson con juicio humano: 0,83–0,99 en resumen de un solo documento (tabla 1), pero «ROUGE-L y ROUGE-W no funcionaron bien» en resumen multidocumento de 100 palabras (0,49–0,65, tabla 3 A1–A3). Ojo: aquí son correlaciones **a nivel de sistema** con 10–18 sistemas por tarea.
- **Fabbri et al. (2021), SummEval** (TACL; arXiv:2007.12626). 14 métricas, 23 modelos, 100 artículos de CNN/DailyMail, anotaciones de tres expertos (y cinco anotadores de crowdsourcing). Tabla 2, τ de Kendall a nivel de sistema (16 modelos) de ROUGE-L con los expertos: coherencia 0,07, consistencia 0,15, fluidez 0,26, relevancia 0,24 (cifras leídas de la imagen de la tabla; confirmar al escribir). El texto dice que la correlación es «sustancialmente mayor» con ROUGE de órdenes superiores que con ROUGE-L, y que los resúmenes de referencia del dataset puntuaron mal en consistencia, coherencia y relevancia (contienen clickbait y enlaces). Las anotaciones de crowdsourcing tuvieron un acuerdo entre anotadores por debajo de lo aceptable (alfa de Krippendorff 0,49 y 0,41).
- **Palavalli, Bertsch y Gormley (2024), taxonomía de contaminación** (CMU; arXiv:2407.08716). Define la contaminación como cualquier filtración que dé señal sobre la etiqueta correcta, con tipos a nivel de conjunto (selección, distribución) y de ejemplo (enmascarado, con ruido, aumentado). Experimentos con GPT-2 Large y preentrenamiento continuado, en resumen (XSum, SAMSum, CNN/DM) y QA (SQuAD, CBT): la contaminación aproximada, en particular la «con ruido» (versiones reescritas), mejora las métricas sobre la línea base y, en varios conjuntos, más de una desviación estándar sobre su control en dominio; el propio estudio la califica de cota inferior y advierte de que usa un solo modelo.
- **Lo que no dicen:** ninguno contiene el caso del manual (40 % de rechazo, 3 de 20 documentos, 15 %). Esas cifras no tienen respaldo.

**Propuesta de sustitución de la «Lección del mundo real» (A2, opción b), pendiente de tu aprobación:**
Título: «Evaluar con la métrica equivocada, o con un test contaminado». Cuerpo: ROUGE-L mide solapamiento léxico y su relación con el juicio humano depende de la tarea: Lin (2004) la encontró fuerte en resumen de un solo documento y débil en resumen multidocumento; en SummEval (Fabbri et al., 2021) correlaciona poco con el juicio de expertos a nivel de sistema (τ entre 0,07 y 0,26 según la dimensión, con 16 modelos) y mucho menos que variantes de orden superior. Y la contaminación no es solo copiar el test entero: en Palavalli et al. (2024), versiones «con ruido» del conjunto de prueba bastaron para inflar las métricas de GPT-2 Large, lo que las detecta peor un filtrado que solo busque el test literal. Lección: (1) no uses una métrica de solapamiento como único criterio; complétala con evaluación humana o con un juez calibrado sobre tu propio golden dataset; (2) comprueba que tu test no está en el corpus de entrenamiento del modelo que evalúas, incluyendo versiones reescritas. Rótulo: caso documentado con fuentes (no un caso de empresa). Límites que se declaran en el texto: correlaciones a nivel de sistema con pocos sistemas; un solo modelo (GPT-2 Large) en el estudio de contaminación.

## H. Script de la prueba de faithfulness (A3)
`taller/datos_evaluacion/test_faithfulness.py` (preparado y ejecutado el 09/12/2026 con qwen2.5:7b y llama3.1:8b; resultados completos, fallos y un defecto del script en `Registro_evaluacion_recuperacion_chunking.md`). Resultado resumido: AUC ≈ 0,93 con ambos; 0,70 y 0,75 indistinguibles y ambos toleran una frase sin respaldo de cada cuatro; con «ninguna frase sin respaldo» se bloquea el 100 % (qwen) y el 85 % (llama) de las malas con 8 % y 0 % de buenas castigadas. Esto sustituye la recomendación inicial de 0,7 para A3.

## I. Herramientas de §3.5 (verificado el 10/12/2026)
Texto de §3.5: Great Expectations y dbt como «tests» de calidad de datos; RAGAS, DeepEval y LangSmith como evaluación de salidas de IA. Comprobado contra documentación y fuentes públicas (búsqueda web, sin cambios en el manual):
- **dbt:** trae cuatro tests genéricos de serie (`unique`, `not_null`, `accepted_values`, `relationships`); más en paquetes como dbt-utils y dbt-expectations (docs.getdbt.com, consultada el 10/12/2026). Coherente con «tests de dbt». Matiz no recogido en el texto: dbt de serie no detecta *deriva de distribución*; eso queda para paquetes o para otras herramientas.
- **Great Expectations:** expectativas de nulos, rangos, tipos, conjuntos de valores, unicidad y también estadísticas (media, mediana, cuantiles). Coherente con «validación de esquema» y «tests». La «detección de deriva» del texto se apoya solo en las expectativas estadísticas; no es un detector de deriva dedicado (no verificado con la documentación oficial; las páginas leídas son tutoriales y espejos).
- **DeepEval:** su métrica de faithfulness existe y se define como proporción de afirmaciones respaldadas por el contexto recuperado (docs.confident-ai.com y un apéndice de arXiv:2412.12148). Coherente con el texto.
- **LangSmith:** evaluación *offline* sobre conjuntos de datos y *online* sobre trazas de producción, con evaluadores LLM-as-judge y de código (docs.langchain.com). Coherente con «dashboards de calidad» y «monitorización de salidas».
- **RAGAS:** ya verificado el 09/12 (apartado C).
Veredicto: no hace falta cambiar §3.5. Dos hallazgos aparte, sin aplicar: (a) arXiv:2412.12148, «How to Choose a Threshold for an Evaluation Metric for Large Language Models», trata justamente de elegir umbrales y usa faithfulness de RAGAS y de DeepEval; solo leído su extracto, no el artículo; (b) un artículo de 2026 (arXiv:2605.02520, no leído entero) afirma que la faithfulness de DeepEval da 0,978 sin contexto, porque no hay nada que contradecir: sería un límite de la métrica útil para §3.4, pendiente de leer y confirmar antes de citarlo.

