# Registro v252 → v253 (21/12/2026)

Base: `taller/Informe_revision_cap0_cap1_preliminar.md` (propuestas Z1–Z14 aprobadas por David; D1–D4 pendientes de su decisión).

## Cambios aplicados
- Z1 0011 «Cinco capítulos». Z2 0004 «más de 440 entradas» (hay 447). Z13 insignias 2025-11 → 2026-12 (0004, 0047).
- Z3–Z5 0050: 7.000 millones de celdas; unas 400 matrices; 8 GB solo con QLoRA.
- Z6 0047: late chunking exige vectores por token (Jina v3, nomic-embed-v1.5); fuera Voyage 3, Cohere Embed v4 y «órdenes de magnitud».
- Z7 0057/0058: RAFT = UC Berkeley. Z8 0058: el paper (§4.4) destaca P = 80 %, óptimo variable (40/60/100 %). Z9 0052/0054: 80/20 rotulado ilustrativo; glosario sin «forzando memorización».
- Z10 0023: «temperatura alta (por encima de ≈0.8–1.0)».
- Z11 0476: «Caso ilustrativo (sin fuente publicada)», errata «alucinoar». (La supuesta errata «falsa.Contramedidas» era un salto de línea; sin cambio.)
- Z12 0003: caso de apertura rotulado ilustrativo. Z14 0012: objetivo sin verbo duplicado.

## Pruebas
test_cifras, accesibilidad, remisiones (33/0), resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, test_completo (1087 ids / 0 problemas): OK. menciones_movidas: 1 preexistente (§2.4b). test_volatil: 8 líneas añadidas a EDITADOS (# v253 cap0-1). Baseline regenerado.

## Pendiente
D1 rutas (Cap. 21 en tres rutas), D3 medir «~5 horas» y «32.000 palabras», D4 «billones» en EN/FR. Sin verificar: 0475 (FACTS necesita captura), Contextual Retrieval vs blog, Sander et al., BitNet. Widgets sin prueba en navegador. Push pendiente (lo lanza David).
