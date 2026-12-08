# Cap. 0 — lectura en profundidad, remisiones y decisión (08/12/2026, sobre v194)

Método: texto del capítulo extraído del HTML construido (≈ 10.300 palabras visibles, sin el código de los ejemplos), leído de principio a fin en el orden actual; remisiones buscadas (a) desde fuera hacia el Cap. 0, (b) desde el Cap. 0 hacia fuera y (c) dentro del capítulo. Nada de lo siguiente está aplicado: son propuestas para decidir.

## Veredicto de dificultad
Tras v194 el arranque es coherente (modelo = predicción → tokens → probabilidad → generación). El resto del capítulo **sigue dejando el listón alto en dos zonas**: el final de §0.4 (≈ 2.900 palabras, 28 % del capítulo, con filosofía de la abducción, una tabla de siete pruebas públicas y la figura de 11 pasos) y los recuadros de producción repartidos por §0.2–0.4. El capítulo declara «Sin prerrequisitos técnicos» y «Todos los perfiles».

## Hallazgos
### A. Provocados por el reordenado (v194)
1. **§0.2.4 y §0.2.6 usan «mecanismo de atención» y «optimización» antes de explicarlos** (la atención se explica ahora en §0.1.5, después). Hay glosario emergente en el término, pero el lector nuevo llega a «atención» sin haberla visto.
2. **El recuadro «Esto afecta a tus decisiones de ingeniería» (fin de §0.1.5)** habla de «que el modelo no conozca la verdad sino frecuencias» (§0.1.2), que ahora queda lejos (separado por 0.2 y el bloque opcional).

### B. Preexistentes
3. **Remisión rota**: ese mismo recuadro cita «el ejemplo del plazo de reclamación del Módulo 0»; no existe tal ejemplo en ningún fragmento.
4. **Remisiones ambiguas sin «§0.»** (se leen como Cap. 2, Cap. 4…): «ver 2.3b» y «de 2.2» (§0.2.2, §0.2.3b), «recuadros de producción de 2.7», «ver 2.2», «en 4.6.1», «la paradoja de 4.6.2». Siete en total.
5. **Cifras que se contradicen y rompen el no-sobreclaim** en §0.2: §0.2.3b y la nota del laboratorio dicen que «el manual no fija un porcentaje» de sobrecoste del español; el recuadro del final de §0.2.7 dice «30–50 %», «puede triplicar su coste», «1,3 (inglés) o 1,6 (español)», y el laboratorio escribe «un 30 % mayor». Además «2024-03-15 = 4–6 tokens» y «2024-01-15 = 3 o 6 tokens» en dos recuadros casi duplicados. Sin fuente ni fecha.
6. **Dos recuadros de tokenización duplicados** («Esto rompe en producción» y «Esto afecta…(tokens)») al final de §0.2.7 (predicción e ilusión de inteligencia), lejos de §0.2.2–0.2.3 donde encajan.
7. **Objetivo «Identificar las tres causas estructurales de las alucinaciones»**: §0.4.2 lista cuatro y §0.4.6.1 cinco. Los dos primeros objetivos («Explicar…») son casi idénticos.
8. **«Nota de Corrección Técnica / Fe de erratas integrada: Históricamente, ciertas versiones del manual…»** (laboratorio) y «Por qué la tabla ya no lleva porcentajes: hasta esta edición…» (§0.4.2): notas de proceso en texto de alumno; el README dice que van al CHANGELOG.
9. **Subtítulo «en 60 minutos»** frente a ≈ 1 h 30 calculada; cabecera de §0.2 «⏱ 50 min», §0.3 «35 min», §0.4 «50 min» (suman 135 min declarados, frente al cálculo del build).
10. **Orden dentro de §0.1.4**: el ejemplo «Haz clic en una palabra…» (atención) va antes de la tabla de familias de redes, que empieza con «Antes de esta sección conviene situar el Transformer…».
11. **Figura-síntesis de 11 pasos** colocada tras §0.4.6.6 (abducción), después de todo el capítulo y antes del Resultado, con la nota de 7 pruebas de alucinación en medio.
12. **Referencias adelantadas a capítulos aún no leídos** en §0.4.2 («Conexión con resto del manual»: Cap. 6.13.6, 13.9, 11, 14, 20.6).

### C. Remisiones desde otros capítulos hacia el Cap. 0
- Cap. 5, Cap. 8, Cap. 9, apéndices y 0007 (rutas) apuntan al Cap. 0 por **capítulo o por §0.4.x**; ninguna apunta a §0.1.3–0.1.5 por número. Los ids se conservan, así que los enlaces siguen funcionando. **El reordenado no ha roto ninguna remisión entrante.**
- Cap. 5 dice: «Si Cap. 0 fue denso, lee la sección 5.1»; sigue siendo cierto y convendría decir qué partes del Cap. 0 son opcionales ahora.

## Decisión propuesta (de menor a mayor impacto)
| # | Propuesta | Toca texto del autor | Riesgo |
|---|---|---|---|
| 1 | Corregir las 7 remisiones desnudas (añadir «§0.»), sin cambiar nada más | Sí, 7 palabras | Nulo |
| 2 | Quitar o arreglar la remisión a «el ejemplo del plazo de reclamación del Módulo 0» | Sí, una frase | Bajo |
| 3 | Marcar como «Avanzado · Opcional» (modo núcleo) §0.4.6.6 (abducción), la nota de las 7 pruebas y la nota de deriva de identidad; mover la figura de 11 pasos a antes de §0.4 | No (solo marcas y movimiento) | Bajo |
| 4 | Mover los dos recuadros de tokenización a después de §0.2.3b y reconciliar las cifras con la regla de no-sobreclaim (retirar «30–50 %», «triplicar», «1,3/1,6» o ponerles fuente) | Sí, cifras | Medio |
| 5 | Aviso adelantado en §0.2.4/§0.2.6: «(se explica en §0.1.5)» | Sí, dos frases nuevas | Bajo |
| 6 | Objetivo de «tres causas» → «las causas estructurales»; fundir los dos primeros objetivos | Sí | Bajo |
| 7 | Sacar las dos notas de proceso al CHANGELOG | Sí (borrado) | Bajo |

**No reordenaría más el Cap. 0**: tras v194 la secuencia 0.1 → 0.2 → (opcional) → Transformer/atención → 0.3 → 0.4 es defendible. El problema restante es de peso y de coherencia de cifras, no de orden.
