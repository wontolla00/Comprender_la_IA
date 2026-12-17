# Registro v230 → v231 · §8.7b (Chakrabarti) · 2026-12-17

**Origen:** punto A11 del `Informe_revision_cap8.md`. David pidió leer los PDF enteros (v1 y v2 del artículo arXiv:2608.11095) y aprobó la aplicación («si»).

## Cifras: manual (v1) frente a v2

| Cifra | Manual v230 | v1 | v2 | Acción |
|---|---|---|---|---|
| Mejora en seguimiento de instrucciones | hasta 23,1 % | 23,1 % relativo | 17,7 % (resumen); +6,7 pp en §4.4 (37,5→44,2 %) | actualizada |
| Reescrituras entre las muertes | 76,8 % | 76,8 % | 67,2 % (84.233 de 125.270 muertes: 40.355 borrados + 84.233 reescrituras + 682 migraciones, Tabla 6) | actualizada |
| Pendiente log-hazard | −0,032 | −0,032 | −0,043 ± 0,011 [−0,054, −0,032] (Tabla 12) | actualizada |
| 247.694 vidas, 1.867 repos, +226 %, 99,3 % | igual | igual | igual | sin cambio |
| Crecimiento posterior «más rápido» | sí | sí | +4,8 %/commit vs +2,8 % | verificada |
| O(1) | «añadir» | – | registrar el porqué O(1); reconstruirlo O(2^|D|) | corregida |

## Hallazgos a favor de la honestidad del texto
- Aviso previo mío erróneo: dije que −0,032 «no era la pendiente»; en la v1 sí lo era. Corrección: es el valor de la v1 y el extremo del intervalo de la v2.
- Los 6,7 pp y el 17,7 % son la misma ganancia (absoluta y relativa), no una inconsistencia.
- Límites que el artículo declara y ahora figuran en el texto: mundos de 2-3 instrucciones, una familia de modelos, titular con una semilla, comentarios reconstruidos y no escritos al añadir, un solo paso de poda; jueces LLM.
- Dato nuevo que respalda el campo `why`: 0,9 % de instrucciones con motivo; 0,67× el riesgo de reescritura en ficheros que los registran (≈ 33 % menos).

## Método
Lectura directa de `pdftotext` de ambas versiones (v2 completa; v1 por búsqueda de las cifras citadas). Las sugerencias de ejemplo del artículo (Figura 6) son contenido del paper, no se actuó sobre ellas.
