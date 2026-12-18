# Registro v245 → v246 (18/12/2026)

Alcance: Cap. 10 (fragmentos 0228–0262), traslados y verificación de fuentes. Detalle por punto en `taller/Informe_revision_cap10.md`.

## Cambios
- Correcciones A (errores), B (fuentes) y C (estructura) del informe; traslados §8.8b→§10.4d, §8.4d→§21.7b, §5.2→§6.12; párrafo Panigrahy en §9.7.
- Citas sin verificar marcadas «no verificada» (petición del autor, 18/12 19:07).
- Anclas de alias `s88b`/`s84d` para no romper enlaces profundos.

## Pruebas y resultados
- Tests: cifras, accesibilidad, remisiones, resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, volatil, reensamblado, completo (v189): OK.
- `menciones_movidas`: 1 fallo preexistente (§2.4b), sin cambios.
- Primer `test_completo`: FALLÓ por ids desaparecidos (`s88b`, `s84d`) al mover secciones; resuelto con anclas de alias.
- Primer `test_reensamblado`: línea base desfasada (esperable); regenerada.
- `test_volatil`: 31 textos movidos o reescritos añadidos a EDITADOS (v246).

## Limitaciones (para futuros artículos)
- PDFs leídos solo como texto (RLM v3, MAF 1.0, BAGEN, Bai v4, Kim v3, Procedural Graphs v1, 2609.35738, AEPD, Amodei, ERR Estonia); figuras y tablas no inspeccionadas visualmente.
- Leídos por resumen o búsqueda: METR, AI Index, MAF Learn, abstracts de RLM v1/v2, collusion.wiki, Panigrahy, Tran y Kiela, Jwalapuram, blog de Uber.
- Siguen «no verificada»: DseWiki («OpenAI confirmó el 5/09», TechCrunch/CNBC/NBC), fecha de Estonia (16 vs 17/06), «primera propuesta concreta» (Amodei), cifras y modelos de Jwalapuram, detalles de Uber (spec.md, agentes, herramientas MCP).
- Sin revisar: guía de OpenAI y artículos de Anthropic de §10.2 (3–10×, 15×, 80 % de varianza).
