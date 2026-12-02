# Registro v176 → v177 (§10.9.6, cuatro maniobras de contexto)

## Qué cambió
- `index.html`: nota `s1096-cuatro-maniobras-2026-12` con tabla de cuatro filas antes de §10.9.7.

## Verificado
- LangChain, «Context engineering for agents» (2 de julio de 2025, «The LangChain Team»): las cuatro estrategias (write, select, compress, isolate) y sus definiciones; no dice quién acuñó el término.
- Anthropic, «Effective context engineering for AI agents» (29 de septiembre de 2025): context rot, recurso finito con rendimientos decrecientes, presupuesto de atención, compactación, notas estructuradas, subagentes, recuperación justo a tiempo con enfoque híbrido.
- Estructura de la página: div y tablas equilibrados, sin ids duplicados, anclas existentes.

## Sin verificar
- Ambos artículos se leyeron mediante resumen de página, no a texto completo; no se citan frases literales.
- La columna de riesgos es del manual, no de las fuentes; no se comprobó que las fuentes mencionen la pérdida irreversible de la compresión.
- Aspecto visual de la tabla en pantalla: no se comprobó en navegador.

## Defectos del post (no se trasladan)
- Maniobras sin riesgos; orden fijo de ranuras de la ventana y cifras ilustrativas (6,2K sobre 128K; 9,6K → 1,3K; la suma de las ranuras sí cuadra); omite la recuperación justo a tiempo y el presupuesto de atención.
