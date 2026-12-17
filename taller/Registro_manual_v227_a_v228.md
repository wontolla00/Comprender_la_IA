# Registro v227 → v228 (17/12/2026)

Aplicados B6–B13 de `Informe_revision_cap7.md`. Detalle en el CHANGELOG.

## Qué NO se hizo y por qué
- C14 y C15 (mover el recuadro «Matiz (2026-11)», ≈ 860 palabras medidas, y la «fidelidad distribucional») no se aplicaron: exigen elegir destino (§20.5 ya tiene ≈ 1.270 palabras) y fusionar sin duplicar. El informe daba ≈ 1.300 palabras para el recuadro; la medida real es ≈ 860.

## Verificado
- Identificadores de Self-RAG (arXiv:2310.11511, ICLR 2024) y Late chunking (arXiv:2409.04701) por sus páginas de arXiv.
- Documentación actual de RAGAS sobre Context Precision (nombres de campos y API de colecciones).

## No verificado
- Ejecución del ejercicio 7.5 con ninguna versión de RAGAS.
- HyDE: solo el resumen.

## Tests
Verdes (test_volatil con 4 textos declarados en EDITADOS, línea base regenerada, test_remisiones 33/0, test_completo 1085 ids/0 problemas).
