# Registro v203 → v204 (09/12/2026)

**Qué se hizo.** Cierre de las verificaciones 1 y 2 pedidas por el autor. v203 queda en `archivo/Comprender_la_IA_2026_v203.html`.

**Texto retirado (literal) y nuevo.**
- §2.4b: `API lista, buena calidad, bajo coste` → `API lista; OpenAI la presenta como mejora de ada y publica 0,02 USD por millón de tokens (consultado el 09/12/2026)`. Fuente: página del modelo en developers.openai.com (copia del 08/12/2026): «improved, more performant version of our ada embedding model», sin cifras de benchmark; 0,02 USD por millón de tokens.
- §2.4b: `Sin envío de datos a APIs externas` → mismo texto + `La ficha de nomic-embed-text-v1.5 solo indica inglés: pruébalo con tus textos en español antes de usarlo`. Fuente: ficha en Hugging Face (09/12/2026): única etiqueta de idioma, inglés; resultados MTEB en inglés. Ollama confirma que corre en local (`ollama pull nomic-embed-text`).
- §2.5.5, Neo4j: `(copia del 23/10/2026, no reconfirmada)` → `(copias del 23 y del 28/10/2026; no he podido leer una versión más reciente)`.

**Verificado.** Cardinalidad y `one_of` «parte del modelo pero aún no aplicadas en la base de datos»: dos copias del README (23/10 y 28/10/2026) coinciden; el ejemplo usa el esquema 1.0.0.

**No verificado.** Cardinalidad con lectura posterior al 28/10 (la API de GitHub no estaba habilitada para el repositorio en esta sesión y las lecturas web devuelven copias almacenadas). Dimensiones y máximo de tokens de text-embedding-3-small (la página no los da; la guía de OpenAI los documenta en otro sitio, no releída aquí). Soporte de español de nomic-embed-text: no medido; la advertencia es de ausencia de dato, no de mal rendimiento.

**Fallos.** Ninguno nuevo; `test_volatil` exigió declarar los dos textos editados de §2.4b en `EDITADOS` y se actualizó el hash del baseline.
