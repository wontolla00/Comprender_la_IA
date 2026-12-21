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
