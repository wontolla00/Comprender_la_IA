# Cajas y avisos de caducidad de capítulo (7 dic. 2026)

Regla: una caja de capítulo describe lo que se verificó en ese capítulo. Si el capítulo se parte, la caja viaja **literal** a la página volátil con las secciones que describe; en el núcleo queda, si hace falta, un aviso nuevo, breve y **sin fecha de verificación**. `tests/test_cajas_caducidad.py` falla si una caja de capítulo queda en el núcleo de un capítulo con contenido ya movido.

| Dónde | Texto (resumen) | Capítulo hoy | Estado |
|---|---|---|---|
| Cap. 16 (0340 / `ai-act`) | «Contenido de alta caducidad… regulación IA» | partido | Ya viajó con el AI Act (`01_cap16_intro.html`). |
| Cap. 22 (0403) | «Contenido de alta caducidad… Última revisión: octubre de 2026 (v159)» | partido | **Movida literal** a `modelos-multimodales/00_caja-alta-caducidad.html`; aviso nuevo en el núcleo. |
| Cap. 15 (0325) | «MLOps para sistemas RAG… Última verificación: junio 2026» | partido (15.4b y 15.4c movidas; 15.6 irá a `herramientas`) | **Movida literal** a `precios-costes/00_caja-alta-caducidad-cap15.html`; aviso nuevo en el núcleo («El MLOps para RAG evoluciona rápidamente. Comprueba el changelog… Lo que más caduca (15.4b y 15.4c) está en volatil/precios-costes…»). **Al mover 15.6, actualizar la frase del aviso.** |
| Cap. 9 (0210) | «Capítulo de alta caducidad — Verificar antes de aplicar» (razonamiento nativo) | entero | Sin cambio hoy. Revisar al partir el Cap. 9 (9.5, 9.7b…). Aquí la última frase («el marco conceptual es estable; los detalles de modelos específicos, no») es de núcleo. |
| Apéndice A (0418) | «Alta caducidad — orden relativo de coste, no cifras» (A julio de 2026…) | partido (A.2 y A.3 movidas) | **Decisión del autor pendiente.** Se queda en el núcleo: habla del orden flagship/mini y de la calculadora de A.1, que no se movieron, y remite a fuentes vivas «no este manual». No describe la tabla de precios (A.2) ni la latencia (A.3). No lleva fecha de verificación ni fuente, y no se ha tocado. |
| Apéndice D (0457) | «Alta caducidad — revisar enero 2027» (naturaleza del apéndice, revisión programada) | entero | Todo el apéndice es volátil: su caja viajará con él. |
| Cap. 8 (0194) | «El prompt engineering evoluciona rápidamente: las secciones 8.5 en adelante tienen mayor caducidad» | entero | Aviso de capítulo con otra redacción: revisar al partir el Cap. 8. |
| 10.6 (0254) | «versiones, APIs y recomendaciones… pueden quedar desactualizadas en 6–12 meses» | entero | Aviso de sección/capítulo con otra redacción: revisar con el Cap. 10. |

Avisos de **sección** (viajan con su sección; se revisan cuando cada una se mueva): 2.4b (`s24b`), 9.8 (`s98`), `nota-frontera` de 6.11.1, 6.12, 9.1 y 20.6, 5.5e («Última verificación: julio 2026»), badge de 21.1.
