# Registro del manual: v244 → v245 (18/12/2026)

Versión que agrupa la revisión de los Caps. 8 y 9 (20 commits sin regenerar, desde 5fcbd6a hasta 7a85e22). Decisión de David (12:02): no hacer una versión por cambio; esta se genera antes del Cap. 10 a petición suya (13:50).

## Qué cambió
Ver CHANGELOG v245. Detalle punto por punto, con fuentes y fechas de consulta:
- Cap. 8: `Registro_cap8_cambios_pendientes_de_version.md`.
- Cap. 9: `Informe_revision_cap9.md` (secciones «aplicado»).

## Verificaciones
- Build: `python3 -I manual/dist.py --publicar`, 18 s. index.html 3.489.860 bytes (antes de la versión: igual de partida v244, guardado en `archivo/Comprender_la_IA_2026_v244.html`; `archivo/` conserva ahora 191 copias, ninguna borrada).
- test_cifras OK; test_accesibilidad OK; test_remisiones 33 · 0 problemas; test_resultados_capitulo 0; test_cajas_caducidad 0; test_fragmentos_equilibrados 0; test_completo «ids 1085 únicos 1085 · problemas 0».
- menciones_movidas: 1 fallo preexistente (§2.4b), sin cambios.
- test_volatil: fallaba con 69 textos de v189 editados a propósito (Caps. 8 y 9); añadidos a EDITADOS (# v245) tras revisar la lista completa; luego OK (6460 textos).
- test_reensamblado: «FALLA sha» esperado; baseline regenerado (441af8ad…); luego OK.

## Limitaciones conocidas
- El widget de 9.9 sin Google Fonts no se ha probado visualmente en navegador (solo equilibrio de etiquetas).
- La clasificación de ARC Prize se leyó con un resumen de WebFetch (sin fecha de actualización); la columna «Provider adapter» no se cita.
- Deliberative Alignment / R1: parte de las comprobaciones se hicieron sobre resúmenes de WebFetch (R1: 100.000 de 234.286 caracteres).
- Autores de arXiv:2402.13210 no obtenidos; citado solo por ID.
- No se consultaron fichas oficiales de OpenAI para los nombres GPT-6 (tomados del apéndice J del LDT).
- Pendientes: ver CHANGELOG v245.
