# Registro v253 → v254 (21/12/2026)

Aplica D1 del informe `Informe_revision_cap0_cap1_preliminar.md`.

## Cambios
- 0003 (tarjetas de ruta) y 0007 (ruta MVP): el Cap. 21 se añade como complemento condicional («+ Cap. 21 si tu sistema recupera contenido externo o usa herramientas») a las rutas Ingeniero, Arquitecto y Gobernanza. El enlace apunta a `#cap21`.
- Decisión: no se toca `duraciones.json`; las horas y semanas de cada ruta siguen calculadas sin el Cap. 21, porque es condicional.

- D3: 0011 «~5 horas» → `~{{H_M1_COMPLETO}} horas` (cifra del build: 5,8 h → 6; coincide con el índice 0004). 0006: «33 secciones… 32.000 palabras» → «38… 40.000» (medido sobre `duraciones.json` y el orden del núcleo: 38 fragmentos plegados con texto, 39.558 palabras). Son fragmentos, no secciones contadas a mano; la cifra seguirá cambiando con el manual, de ahí el «unas».

- Checkpoint Cap. 1, pregunta 1 (0046): `onclick` reparado. El texto original estaba intacto en v53–v58 (`\"grounding falso\"`, que ya rompía el atributo en ellas); se restaura con «grounding falso». Comprobado con jsdom que ningún `onclick` del manual tiene sintaxis inválida.

- Checkpoint §6.11 (0175, `quiz-611`): faltaba `<div class="quiz-feedback">` tras cada `quiz-opts` (3 preguntas); `quizAnswer` fallaba con «Cannot set properties of null (setting 'className')». Añadidos. Barrido jsdom de los 30 capítulos (415 elementos interactivos): sin otros errores; los quizzes de los demás capítulos tienen su recuadro.

- G1 0475 (FACTS: fecha 13/12/2026, 32 modelos, rango 20,1–84,2 %, método y límites), G3 0058 (Sander: caso API medido, dos familias de marca), G4 0031 y volatil/modelos/0125 (BitNet: Falcon-E 1B/3B de TII). Detalle en el apartado G del informe.

## Pruebas
cifras, accesibilidad, remisiones (33/0), resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, volatil, test_completo (1087 ids / 0 problemas): OK. menciones_movidas: 1 preexistente (§2.4b). Baseline regenerado.

## Pendiente
D3 (medir «~5 horas» del Módulo 1 y «33 secciones / 32.000 palabras» de 0006), D4 («billones» en EN/FR), 0475 (FACTS), widgets sin prueba en navegador. Push pendiente (lo lanza David).

Herramienta nueva: `tests/herramientas/barrido_widgets_jsdom.js` (barrido de widgets sin navegador; requiere `npm i jsdom` fuera del repo). No sustituye la prueba visual.

## Cierre del 22/12/2026: verificaciones de fuentes

| Fragmento | Cambio | Fuente |
|---|---|---|
| 0273 | «Cifras de la prensa» sustituido por el dato del cierre EA22002; se añaden 14 muertes y el ámbito (211 choques frontales) | https://static.nhtsa.gov/odi/inv/2022/INCR-EA22002-14496.pdf |
| 0274 | Estudio de Arcom: «octubre» → «septiembre de 2025» (cifras aún de prensa) | prensa (25/09/2025) |
| 0175 | «Investigadores de la FAA… no encontraron la duda» → panel JATR (F2.7-A, O8.4-A) y «Lectura del autor» | https://www.flighttestsafety.org/images/JATR_Report_to_FAA_Oct_2019.pdf |
| volátil ciberseguridad-casos | Enlace al informe de OpenAI | openai.com/safety-alignment/misalignment-reports/ |

| 0181 | «informe no leído directamente» → §1.17.7.9, pp. 153-154 (PDF aportado por David) | KNKT.18.10.35.04 |
| 0266, 0279, 0310, 0310a | 99,4 % / 98,4 % sustituidas | arXiv 2403.12171 (tabla 2); arXiv 2410.10150 (tabla 1) |
| 0274 | Multas SREN | Légifrance, art. 10-1 LCEN |
| 0294 | Se añade respaldo del efecto; el caso Qwen3.6 sigue «no verificada» | arXiv 2609.31360, ap. A.3 |

Sin resolver: cifras de Adversa (40 % en 20 intentos, Sonnet 4.5); modelos concretos del ataque ICML (gpt-oss-20b, GPT-5); caso Qwen3.6 0,85 → 0,38.

## Segunda tanda del 22/12/2026 (posterior al push b9253ae)

- 0310, Adversa: 40 %/20 intentos atribuido vía The New Stack (no figura en el artículo actual de Adversa); «reproducido una vez» → «el 19/08/2026 todavía podían reproducirlo»; CVE-2026-149028; datos exfiltrados confirmados en el artículo de Adversa (leído entero). Se retira «según la prensa, fallos por descifrado» (solo fuentes secundarias).
- 0310, Claude Sonnet 4.5: retirado. Solo lo afirmaba un blog secundario; el artículo de Adversa no menciona a Claude.
- 0310, ICML: enlace a arXiv 2603.12277 y autores completos.
- 0294, arnés: fuente localizada (model card de barozp en Hugging Face); se elimina «la mitad de la tabla quedaba invalidada».
- Sigue «no verificada»: Gemini «cinco de cinco» (marzo de 2026) y «sabotaje de sistemas de navegación».

## §13.15 cotejado con HyperRAG (22/12/2026, solo lectura)

Fuentes: `HyperRAG/eval/answer_eval_parcial.jsonl` (recalculado caso a caso), `docs/ESTADO_evaluacion_2026-08-11b.md` (R2b, R3, C1a), `docs/ARRANQUE.md`.

- Comprobado: 21/38 → 35/38 a k=20 (55,3 → 92,1 %), rescata 15 y rompe 1; 21 llamadas a k=20; mayor efecto del laboratorio. Sustituye al «no verificable» de `Informe_revision_cap13.md`.
- Corregido: «los tres invalidaron tandas» (el de la caché se detectó antes); «dos de ellos… después de arreglados» (solo documentado para el compresor); «de minutos a decenas de horas» (1,6 h → 31,7 h); «×5» (k=20: 5 → 0; k=5: 5 → 1).
- Añadido: el coste es del modo `llm`; R4, modo `sentence`: 36/38 a k=20, −7,9 puntos a k=5.

## Arcom (22/12/2026)

Comprobado en la página del estudio en arcom.fr (impresión en PDF aportada por David, pp. 2 y 7): publicado el 25/09/2025; 2.000 menores de 11–17 años; 44 % empezó a usar al menos una red social antes de los 13; 62 % declara haber mentido sobre su edad al inscribirse en una plataforma (el manual decía «en redes sociales»). No se ha leído el informe cuantitativo completo.

## Pendientes de decisión (22/12/2026, tarde)

- §4.7b: enlazada la mención de §2.4b. menciones_movidas queda sin avisos.
- Ejercicio 7.5: reescrito (API de colecciones de ragas 0.4.4, Ollama, telemetría desactivada). Ejecutado de principio a fin contra un servidor simulado: comprueba la sintaxis y las llamadas, no la calidad de las puntuaciones (Answer Relevancy dio 0,00 con las respuestas de relleno). Falta ejecutarlo con un modelo real.
- Fechas de próxima revisión: 22/03/2027 (modelos, precios, herramientas) y 22/06/2027 (AI Act, multimodales, casos de ciberseguridad).
- Cajas de §5.2: ya movidas a §6.12 el 18/12 (commit 4441ba2). La recomendación de moverlas partía de un informe desfasado.
- Widgets (Chrome sin ventana sobre index.html, sin red): botones, deslizadores y selectores de los 19 iframes sin errores de script; canvas de atención y calculadora de costes responden. Tres widgets dependen de cdn.tailwindcss.com y sin red se ven sin estilo.

## Ejercicio 7.5 con modelo real (22/12/2026, noche)

Ejecutado por David en Windows: `python taller\ejercicio_7_5_ragas.py` (ragas 0.4.4, llama3.1 y nomic-embed-text en Ollama). Faithfulness 0,33; Answer Relevancy 0,72; Context Recall 1,00; Context Precision 1,00. Una sola ejecución, sin puntuaciones por caso.
Mal resultado a conservar: Context Recall 1,00 aunque la referencia del primer caso menciona una prórroga de dos meses que el fragmento recuperado no contiene. El juez es demasiado generoso ahí.
