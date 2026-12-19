# Registro v246 → v247 (19/12/2026)

Alcance: Cap. 10 (segunda pasada de fuentes) y Caps. 11–13. Detalle por punto en `taller/Informe_revision_cap11.md`, `Informe_revision_cap12.md` e `Informe_revision_cap13.md`.

## Cambios
- Correcciones de hechos, fuentes y estructura aprobadas por el autor (11/12/13); citas sin verificar marcadas «no verificada».
- Cap. 12: §12.5b y 0290a nuevos. Cap. 13: laboratorio de red teaming a 0310a; §13.9 marcada ★; Índice de conceptos a 38 secciones.
- Barrido «LLM Salting» en 0275, 0279, 0389, 0398, 0431.

## Pruebas y resultados
- cifras, accesibilidad, remisiones, resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, completo (v189): OK.
- `menciones_movidas`: 1 fallo preexistente (§2.4b), sin cambios.
- `test_volatil`: primer intento FALLÓ (69 textos de v189 movidos o reescritos); añadidos a EDITADOS (v247).
- `test_reensamblado`: línea base desfasada (esperable); regenerada.
- Incidencia: el build falló al borrar `dist/web` (sin permiso de borrado en la carpeta conectada); resuelto concediendo permiso de borrado en la sesión.

## Limitaciones (para futuros artículos)
- Verificaciones a nivel de resumen salvo PDFs leídos íntegros (Perez et al., arXiv 2202.03286 y los de arXiv de 0312).
- No verificables: cifras del laboratorio propio de 0312 (55,3→92,1 %, etc.), caso 4 de §13.15.4, título y fecha exactos del documento de Microsoft sobre ganchos.
- Pendientes: barrido ABJ/ReDPJ en 0266, 0279, 0389, 0398, 0431, volatil/ciberseguridad-casos y Cap. 9.6; «Mistral 99,4 % / LLaMA-3 98,4 %» sin verificar; C3 (filosofía de la mente en §13.12) a decidir en la revisión del Cap. 14.
