# Registro v175 → v176 (§13.2b, fuga de datos)

## Qué cambió
- `index.html`: subsección `cap132b` antes de §13.3 (tabla de cinco filas, pregunta de control, fragmento `Pipeline`, nota), entrada en el índice y nota de remisión al final de §5.7.5.

## Verificado
- Definición y patrón `Pipeline`/`cross_val_score`: documentación de scikit-learn (páginas de «common pitfalls»); relevancia para casi toda transformación (StandardScaler, SimpleImputer, PCA): scikit-learn.
- Remuestreo mal aplicado como fuente de fuga: documentación de imbalanced-learn.
- Kapoor y Narayanan (Patterns, 2023; arXiv 2207.07048): 294 artículos en 17 disciplinas, taxonomía de ocho tipos, caso de la predicción de guerras civiles.
- Estructura de la página: `div` y tablas equilibrados, sin ids duplicados.

## Sin verificar
- `GroupKFold` y `TimeSeriesSplit` como divisores adecuados: conocimiento previo de scikit-learn, no consultado ahora.
- La columna «versión en evaluación de LLM y RAG» es una extrapolación propia, no una clasificación publicada (así consta en la nota). Las cifras 0,97 → 0,61 del post son ilustrativas y no son fuente: se omiten.
- Aspecto visual de la tabla en pantalla y en móvil: no se comprobó en navegador.

## Defectos del post (no se trasladan)
- La brecha «−0,36» contradice su fórmula Δ = val − prod (0,97 − 0,61 = +0,36); «brecha grande implica fuga» es una sobreafirmación; «dos tipos principales» seguido de cuatro; umbrales sin fuente («100× de importancia»).
