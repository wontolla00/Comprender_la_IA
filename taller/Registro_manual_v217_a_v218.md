# Registro v217 → v218 (11/12/2026)

**Contexto.** El autor no puede confirmar el origen de los casos de los laboratorios de errores (pregunta de `taller/Informe_revision_laboratorios.md`). Se aplica la alternativa del informe: declarar los casos como compuestos con cifras ilustrativas, que es lo que el repositorio puede respaldar. Nada en el repositorio contenía mediciones, fuentes ni fechas de esos casos.

**Cambios.**
- Nota de procedencia bajo la cabecera de los seis laboratorios (fragmentos 0095, 0207, 0258, 0353 y los dos de 0377): casos compuestos a partir de patrones de fallo conocidos; cifras ilustrativas, no mediciones de un sistema real. Se retira la etiqueta suelta «cifras ilustrativas» del caso 1-3 (añadida en v216), que queda cubierta por la nota.
- Guía de lectura (0010): «casos reales de sistemas que fallan» → «casos compuestos de sistemas que fallan, construidos a partir de patrones de fallo conocidos (las cifras son ilustrativas)».
- Caso 3-2: «caso real auditado» → «ejemplo compuesto». Caso 4-1: «real, compuesto» → «compuesto».
- Caso 5-3: se deja de nombrar a DeepSeek (el incidente no se puede verificar: sin fecha, versión ni transcripción); las respuestas llevan «[el modelo real]» y «[su proveedor]»; el diagnóstico pasa de afirmación a hipótesis que el caso no demuestra («sospechar», «conviene comprobarlo»). Se conserva la corrección de pruebas de identidad en conversaciones largas.
- Caso 5-2: «estadísticamente irrelevante» → «no permite por sí solo predecir el comportamiento».
- Caso 6.11-A: se retira el umbral «≥14B» (sin respaldo); el título lleva «caso compuesto; cifras ilustrativas».
- Caso 2-1: los pesos 0.4/0.6 y 0.5/0.5 se declaran valores de partida a calibrar con el golden dataset. Caso P-3: el umbral de coseno 0.85 se declara punto de partida.

**Verificación.** Texto contrastado en el `index.html` construido (nota en 6 lugares; sin «casos reales de sistemas que fallan»; sin «deepseek.com» ni «soy DeepSeek»; otras menciones de DeepSeek en el manual, en tablas y capítulos, no se tocaron).

**No aplicado / límites.** Si el autor recupera el origen de algún caso, puede volver a etiquetarse como «caso real» con fuente y fecha. No se comprobó caso por caso que cada cifra «ilustrativa» sea verosímil; solo se corrigieron las incoherencias técnicas en v217.
