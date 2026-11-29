# Registro v164 → v165 (ejemplo resuelto de métricas de retrieval en §6.5)

## Qué cambió
- `index.html`: nota `s65-ejemplo-2026-11` al final de §6.5, antes de 6.5a; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-11-29 (a)`), `HyperRAG/docs/HR4_conjunto_dificil.md` y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v164 en `archivo/`.
- Origen: infografía y texto de Shyam Sundar Domakonda («4 Retrieval Metrics»), pegados el 29/11/2026. El autor pidió el recuadro «por una cuestión didáctica» y anotar la posibilidad de calcular MRR y DCG en HyperRAG más adelante.

## Verificado
- Cálculos del ejemplo (recalculados con Python): ranking 0,1,1,0,0 con 3 relevantes → P@5 0,40, R@5 0,667, RR 0,50, DCG 1,1309, IDCG 2,1309, nDCG 0,5307; ranking 1,1,0,0,0 → RR 1,00, DCG 1,6309, nDCG 0,7654.
- Cifras de la infografía recalculadas (P 0,60, R 0,75, RR 0,50, DCG 1,518, IDCG 2,562, nDCG 0,593): correctas.
- HTML: comprobación de `<div>` equilibrados, `id` duplicados y versión (ver abajo).

## Sin verificar
- El manual no se leyó entero: solo búsqueda de texto de las métricas y lectura de §6.5.
- La referencia a §13.12 (ground truth) sale del Triaje, no se releyó la sección.

## Decisiones y pendiente menor
- Cifras propias; el post no se cita en el manual.
- Corregida el 29/11/2026 a petición del autor, sin cambio de versión: la fila de MRR de la tabla de §6.5 decía «posición media del primer resultado relevante», que no es lo que mide; ahora dice «media, sobre las consultas, del inverso del puesto del primer resultado relevante (1/puesto)», coherente con la nota nueva.
- Sin push.
