# Registro v177 → v178 (corrección de la nota de las cuatro maniobras)

## Qué cambió
- Nota `s1096-cuatro-maniobras-2026-12`: columna de riesgos reescrita con atribución a fuente o a manual; párrafo de límites corregido; «aislar» ampliado a sandboxes y estado.

## Por qué
- La v177 se escribió con resúmenes de página y afirmaba que la columna de riesgos era del manual y que las fuentes no comparaban ni orientaban. Con los PDF enteros (aportados por el autor): Anthropic advierte de la pérdida de contexto sutil en compactación agresiva y orienta sobre cuándo usar cada técnica; LangChain menciona dificultades de selección, de resumen y el coste de los multiagente. Se corrige por escrito.

## Verificado (lectura completa)
- LangChain, 2 de julio de 2025 (12 pp.): cuatro estrategias; aislar con subagentes, sandboxes y estado; riesgos citados; atribuye a Karpathy la descripción de ingeniería de contexto y a Drew Breunig la taxonomía de cuatro fallos (envenenamiento, distracción, confusión, conflicto), sin decir quién acuñó el término.
- Anthropic, 29 de septiembre de 2025 (11 pp.): context rot, presupuesto de atención, compactación, notas estructuradas, subagentes, recuperación justo a tiempo, orientación de uso.
- Estructura de la página: div y tablas equilibrados, sin ids duplicados.

## Sin verificar
- La cifra de 15 veces más tokens que un chat la da LangChain atribuyéndola a Anthropic; el artículo de Anthropic sobre su sistema multiagente no se leyó.
- La taxonomía de Breunig se conoce solo por la cita de LangChain; su texto no se leyó.
- Aspecto visual de la tabla en pantalla: no se comprobó en navegador.
