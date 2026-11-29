# Registro v165 → v166 (workflows de Anthropic en §10.2)

## Qué cambió
- `index.html`: nota `s102-workflows-2026-11` al final de §10.2, antes de 10.2b; versión en `<title>` y barra superior. README, CHANGELOG, CLAUDE.md, Triaje (entrada `2026-11-29 (c)`) y `11_Auditra/docs/PLAN_MAESTRO.md`. Copia de la v165 en `archivo/`.
- Origen: infografía «6 agent design patterns» (AI Coach John, ProITbridge; pie «Source: Anthropic»), pegada el 29/11/2026. El autor aportó después el PDF del artículo de Anthropic.

## Verificado (PDF de 15 páginas, 2.904 palabras, leído entero)
- Definición de workflow y de agente; recomendación de buscar la solución más simple; «para muchas aplicaciones basta optimizar una llamada con recuperación y ejemplos en contexto».
- Los cinco workflows con su «cuándo usarlo» y sus ejemplos; las dos variantes de la paralelización (seccionado y votación); la diferencia entre orquestador-trabajadores y paralelización; las dos señales de buen ajuste del evaluador-optimizador.
- Del agente: bucle sobre el feedback del entorno, pausa para feedback humano, condición de parada con un máximo de iteraciones, coste mayor y errores que se acumulan, pruebas en entornos aislados con guardarraíles.
- Los patrones «no son prescriptivos»; añadir complejidad solo si mejora de forma demostrable.
- HTML: ver comprobación al final del registro.

## Diferencias entre la infografía y el artículo
- La infografía reduce la paralelización a dividir el trabajo: omite la votación.
- La escalera «cadena → ruta → paralelo → orquesta → evalúa → agente» no aparece como secuencia en el artículo; solo el principio de empezar simple. El manual no la recoge.
- El «máximo de 10 turnos» de la infografía es ilustrativo; el artículo habla de un máximo de iteraciones sin dar cifra.

## Sin verificar
- Autoría: el PDF solo dice «Team: Engineering». Un comentario de Simon Willison (visto en la búsqueda, no en el PDF) la atribuye a Erik Schluntz y Barry Zhang; no se cita en el manual.
- No se leyeron los documentos a los que remite la nota actual del artículo (Claude Managed Agents).
- El manual no se leyó entero: se contrastó con §10.1, §10.2, §10.4 y los títulos del resto del capítulo.

## Decisiones
- La nota nombra al artículo y su fecha, no a los autores, y no cita la infografía.
- «Enrutado» se aclara frente al routing de herramientas de 10.4 y la elección de modelo.
- Sin push.
