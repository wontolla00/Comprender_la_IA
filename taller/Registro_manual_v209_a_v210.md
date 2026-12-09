# Registro v209 → v210 (09/12/2026)

**Qué se hizo.** El autor ejecutó `test_chroma_distancias.py B` (23:03). v209 queda en `archivo/Comprender_la_IA_2026_v209.html`.

**Texto retirado (literal).** `solo parece separar las preguntas ajenas en inglés (distancia media a su trozo más cercano ≈ 1,7); en español, esa media (≈ 1,06) queda por debajo. Estas dos cifras son una conversión: el doble de la distancia coseno medida (con vectores normalizados, L2² = 2 × coseno); no se ejecutó con Chroma.`

**Origen.** `taller/datos_evaluacion/resultados_chroma_distancias_B.txt`. La conversión L2² = 2 × coseno queda confirmada (diferencia máxima 0,0000 en los tres idiomas); las medias 1,69 / 1,06 / 1,13 son medidas, no derivadas.

**Límites.** Solo banco B; un modelo; el corpus en inglés (186 trozos) incluye 8 documentos largos que no están en español ni francés (93 trozos), así que el contraste entre idiomas no está aislado del tamaño del corpus. Las preguntas con respuesta que apuntan a documentos largos no tienen trozo en es/fr (n=290 es el total de preguntas con texto en ese idioma, no se filtró por documento presente).
