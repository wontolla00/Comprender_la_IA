# Registro v202 → v203 (09/12/2026)

**Qué se hizo.** Verificación de lo no verificado en v202. v202 queda en `archivo/Comprender_la_IA_2026_v202.html`.

**Texto retirado (literal) y nuevo.**
- §2.5.5, Neo4j: `Su documentación lista versiones del esquema (de la 1.0.0 a la 1.2.0, a 09/12/2026) y SDK;` → `Versionado semántico; el blog de Neo4j (5/11/2026) cita los esquemas 1.0.0 y 1.1.0, y el repositorio publica versiones de sus bibliotecas (0.10.0 el 27/10/2026).` Motivo: la documentación no lista números de versión y «1.2.0» no aparece en ninguna fuente releída. Error mío de v202.
- §2.5.5, Palantir: `las acciones son las operaciones controladas que modifican los objetos.` → `las acciones son conjuntos de cambios que un usuario aplica a la vez sobre objetos, propiedades y vínculos.` (la página no usa «controladas»).
- §2.4b: `Top MTEB multilingüe, open source` → `Multilingües abiertos de uso extendido (comprueba su posición actual en MTEB)` (no se pudo verificar un ranking).

**Verificado (09/12/2026).** Gemini Embedding: 3072 dimensiones por defecto, flexible 128–3072, MRL (documentación de Google; copia del 01/11/2026). Releases de neo4j/ontology-graph-spec: v0.10.0 y v0.9.1 (27/10), v0.1.0-alpha.22 (02/09). Blog de Neo4j (5/11/2026): versionado semántico, esquemas 1.0.0 y 1.1.0.

**No verificado.** Cardinalidad de Neo4j: solo la copia del 23/10 del README; el blog solo dice que la base de datos «puede aplicarlo». Si 0.10.0 es versión de biblioteca o de especificación. Las demás filas de §2.4b (text-embedding-3-small «buena calidad», nomic-embed-text) no se revisaron. Ranking MTEB actual no consultado.

**Fallos.** Tras reconectar el equipo, `dist.py` falló por no poder borrar `dist/web` (permiso de borrado); se concedió y se reconstruyó. `test_volatil` exigió declarar el texto editado de §2.4b en `EDITADOS`; hash del baseline actualizado.
