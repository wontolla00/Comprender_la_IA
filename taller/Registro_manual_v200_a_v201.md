# Registro v200 → v201 (09/12/2026)

**Qué se hizo.** Pendiente de v194: el subtítulo del Cap. 0 («… trazabilidad — en 60 minutos.») era incoherente con el tiempo calculado por el build (≈ 1 h 30 min a 100 palabras/min).

**Cambio (aprobado por el autor, 09/12/2026).** Se retira « — en 60 minutos» del subtítulo en `0012_html_como-funciona-un-llm-lo-que-necesitas-sa.html`. No se sustituye por otra cifra: la cabecera del capítulo ya muestra `⏱ ≈ {{T_CAP0}} de lectura` calculada por el build.

**Texto retirado (literal).** `Predicción estadística, tokens, no-determinismo, alucinaciones y trazabilidad — en 60 minutos.` → `Predicción estadística, tokens, no-determinismo, alucinaciones y trazabilidad.`

**Verificado.** Búsqueda de «en 60 minutos» / «60 min» en todos los fragmentos: el subtítulo era la única aparición como duración del capítulo (la otra, «sesiones de 45–60 minutos» en la gestión del tiempo, es otra cosa). `tests/test_volatil.py`: el texto antiguo añadido a `EDITADOS`. Todas las pruebas y `test_completo` pasan; baseline de reensamblado actualizado.

**No verificado.** No se buscó la misma incoherencia en subtítulos de otros capítulos con otra redacción (la búsqueda fue por «60 minutos» y «chapter-subtitle … minutos»; solo apareció este).

**Fallos.** `test_volatil` falló la primera vez por la edición del subtítulo; se declaró en `EDITADOS` como las demás ediciones.
