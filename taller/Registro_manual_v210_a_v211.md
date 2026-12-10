# Registro v210 → v211 (10/12/2026)

**Qué se hizo.** El autor ejecutó `test_chroma_distancias.py B --comun` (10/12/2026 10:27). v210 queda en `archivo/Comprender_la_IA_2026_v210.html`.

**Texto retirado (literal).** `El corpus en inglés incluye además documentos largos que no existen en español ni en francés (186 trozos frente a 93): no se ha separado ese efecto del idioma.`

**Origen.** `taller/datos_evaluacion/resultados_chroma_distancias_B_comun.txt`.

**Resultado.** Con 23 documentos en los tres idiomas (202 preguntas con respuesta), inglés: ajenas media 1,74, 97 % > 1,5; con respuesta 0,75, 0 %. Español y francés idénticos a la medición completa (sus corpus ya eran los comunes). La diferencia entre idiomas persiste con el mismo corpus; el corpus inglés más pequeño sube algo la distancia de las ajenas (1,69 → 1,74).

**No explicado.** Por qué MiniLM da distancias más bajas a las preguntas ajenas en español y francés que en inglés (no se probó ninguna hipótesis).

**Límites.** Un banco, un modelo, 23 documentos.
