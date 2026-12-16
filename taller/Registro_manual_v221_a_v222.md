# Registro manual v221 → v222 (16/12/2026)

Aprobado por el autor: «sigue con la tanda 3 y lo pendiente del Cap 4». Se aplicó lo que no es decisión de estructura; las decisiones de estructura quedan para el autor.

## Cambios
- `frag/0096` (objetivo 3 y mapa), `frag/0116` (inherente a la arquitectura; dos reglas), `volatil/modelos/0126` (dos notas de proceso a CHANGELOG), `frag/0095` (SQL de solo lectura; «casi determinista»; Art. 50.2).

## Verificación
- Código de `ejecutar_sql` probado en SQLite: `SELECT SUM(importe)…;` → 1520,0; `DROP TABLE`, `DELETE` y `SELECT 1; DROP TABLE` bloqueados. La comprobación `";" in limpio` también rechazaría un `;` dentro de un literal: es un ejemplo, no un validador de producción.
- Art. 12 del AI Act (párrafos 1–3) coincide con el manual. Art. 50(2) y plazo del 2/12/2026: Reglamento (UE) 2026/1744 según el PDF del reglamento de Cuatrecasas y dos resúmenes; no se pudo abrir EUR-Lex. La nota volátil `ai-act` del manual ya decía lo mismo.

## Qué NO se hizo
- Cap. 4 C3: los Arts. 19 y 26 (registro por deployer y conservación) no se contrastaron con el articulado; el manual solo cita el Art. 12.
- Cap. 4 C6: el catálogo de §4.4 sigue sin fuente ni etiqueta ★. Propuesta: etiquetarlo «★ Propuesta del autor» o citar model cards / OpenLineage. Sin tocar.
- Cap. 4: el código Text-to-SQL no se ejecutó con Ollama; las afirmaciones sin fuente de los laboratorios (5-3, 5-2, 6.11-A) siguen pendientes.
- Cap. 5, decisiones del autor: ver CHANGELOG.

## Malos resultados
- `menciones_movidas` sigue fallando por una mención preexistente de §2.4b.
- Elegí «QLoRA» para sustituir a «RLHF» en el objetivo porque la tabla de §5.7.4 compara SFT, LoRA y QLoRA; si prefieres añadir RLHF con remisión a §9.6, dilo.
