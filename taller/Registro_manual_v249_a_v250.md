# Registro v249 → v250 (20/12/2026)

Alcance: revisión de contenido y fuentes de los Caps. 20, 21 y 22. Informes: `Informe_revision_cap20.md`, `Informe_revision_cap21.md`, `Informe_revision_cap22.md`.

## Rutina ejecutada
1. Copia de v249 en `archivo/Comprender_la_IA_2026_v249.html` (se conservan todas las versiones).
2. `edicion.json` y README a v250; entrada en tabla de README y en CHANGELOG.
3. `dist.py --publicar`: 469 fragmentos (web) y 484 (inline); `index.html` de la raíz = manual-completo.html.
4. Pruebas: test_cifras OK; test_accesibilidad OK; test_remisiones 33/0; test_resultados_capitulo 0; test_cajas_caducidad 0; test_fragmentos_equilibrados 0; test_completo 1087 ids, 0 problemas; menciones_movidas mantiene el fallo preexistente de §2.4b (1 mención sin enlazar).
5. test_volatil: 23 textos de v189 editados deliberadamente (Caps. 20, 21 y 22) añadidos a EDITADOS (# v250); resultado OK (6460 textos).
6. Línea base de test_reensamblado regenerada tras el cambio de contenido; resultado OK.

## Contenido de la versión (resumen)
- Cap. 20: DocLang (aprobado por el autor); tabla de tres instancias reescrita (JATR, JAMA 2022, Van Stijn y Wensley).
- Cap. 21: Shida et al., ABJ/ReDPJ (Lin et al.), objetivos de ASR y protocolo de JailbreakBench marcados como criterio del autor, caso Sydney, sedes «no verificada», regla de 2 de la AEPD (paginación comprobada con el PDF completo).
- Cap. 22: K1–K9 y L1–L2 (arquitectura VLM, tokens de imagen, Whisper, Piper, casos ilustrativos, licencias, Veo, reward models, latencia del encoder).

## Notas
- Sin push (política del autor). El fichero `taller/datos_evaluacion/redaccion/respuestas_fase2_reducido_plantilla.csv` figura modificado en el árbol de trabajo desde antes y no se incluye en el commit.
- Pendiente de la revisión: apéndices de la guía de costes (0418–0424) y secciones posteriores.
