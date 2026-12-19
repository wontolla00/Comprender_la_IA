# Registro v248 → v249 (19/12/2026)

Alcance: Caps. 17, 18 y 19. Detalle en `taller/Informe_revision_cap17.md`, `Informe_revision_cap18.md` e `Informe_revision_cap19.md`.

## Cambios
- Cap. 17: CAIRO como rol propuesto (ISACA, ISSA 2025); estimaciones y umbrales marcados como criterio del autor; «Creciente por el AI Act».
- Cap. 18: referencias del navegador de semanas contrastadas con los encabezados; horas del plan (54 h); o3-mini y o3 retirados de la API; Hugging Face como Inference Providers.
- Cap. 19: casos y valores marcados como ilustrativos; pregunta de entrevista sin modelos retirados.

## Pruebas y resultados
- cifras, accesibilidad, remisiones, resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, completo (v189): OK.
- `menciones_movidas`: 1 fallo preexistente (§2.4b).
- `test_volatil`: primer intento FALLÓ (8 textos de v189 reescritos); añadidos a EDITADOS (v249).
- `test_reensamblado`: línea base regenerada.

## Errores propios registrados
- Al revisar el Cap. 18 solo leí 0363–0368; 0369–0370 (plan por meses y §18.5) se revisaron después, con el Cap. 19, y allí apareció el error de las 35-40 horas.

## Limitaciones (para futuros artículos)
- Verificaciones web a nivel de resumen. Retirada de o3-mini/o3 y de GPT-4o (14/01/2027): páginas de deprecaciones de OpenAI y fuentes secundarias.
- Créditos gratuitos de Hugging Face: documentación oficial (0,10 $) y fuentes secundarias (retirada el 15/10/2026) en contradicción; sin resolver.
- Afirmaciones de mercado de los Caps. 17 y 19 sin fuente: marcadas como observación del autor.
