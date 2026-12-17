# Registro v228 → v229 (17/12/2026)

Aplicados C14 y C15 de `Informe_revision_cap7.md`, con el plan que el autor aprobó («aplica»).

## Medidas
- Recuadro de 7.3: ≈ 860 → ≈ 520 palabras (la previsión era 350-400; la tabla de remisiones se conservó, agrupada, porque es navegación útil).
- «Fidelidad distribucional»: ≈ 330 palabras en 7.3 → núcleo + remisión; el resto, a §20.5.

## Decisiones
- La tabla se agrupó en 12 filas con los mismos destinos; no se movió a un apéndice.
- §20.5 ya remitía a §7.3 («ver 7.3») para el argumento del índice; al moverlo, la remisión se reorientó al apartado nuevo de §20.5 para no dejarla vacía.

## Verificado
Tests verdes: test_volatil (17 textos de v189 declarados en EDITADOS), test_reensamblado (línea base regenerada), test_remisiones 33/0, test_completo 1085 ids/0 problemas.

## No verificado
Adaptive-RAG y CRAG, solo resúmenes; HyDE, solo resumen.
