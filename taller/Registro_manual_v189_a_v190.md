# Registro v189 → v190 (08/12/2026)

**Qué se hizo.** Refactor del manual en fragmentos (fases F1–F6) y dos artefactos publicables desde la misma fuente. Copia de v189 en `archivo/Comprender_la_IA_2026_v189.html`. Versión subida en `manual/src/edicion.json` y `README.md`.

**Verificado.**
- Nueve pruebas (`tests/`) en verde sobre el artefacto web, cuyo build normal es idéntico a la referencia (SHA-256 en `tests/baseline/index.f5.sha256`, regenerada al cambiar CSS y versión).
- Archivo único (`tests/test_completo.py`): 1.079 ids únicos, los 1.067 de v189 presentes, 0 anclas rotas, 0 enlaces a `volatil/`; 165 entradas del índice temático resuelven.
- Chromium (`file://`): `abrirDestino` con 6 anclas, sin errores JS, localStorage funciona; desbordamiento a 320 px 9 → 0 tras la regla de `<code>`; impresión: 0 de 39 títulos volátiles ocultos.

**Fallos y malos resultados registrados.** Recuadros «Resultado» del Cap. 13 ocultos en modo núcleo (regresión corregida); avisos de «caduca rápido» que activaban la etiqueta del índice en el Cap. 16 (corregido); falsos positivos de la prueba de resultados; comparación de texto palabra a palabra contra v189 que no terminó (sustituida por una comparación por bloques: 50 frente a 60 diferencias, todas revisadas); el índice del Cap. 16 conservaba texto de F5 en el archivo único (corregido); desbordamiento de 9 px a 320 px (corregido).

**Verificado por el autor (08/12/2026).** Archivo único en Firefox: funciona correctamente.

**No verificado.** Safari y WebKit (no disponibles en el entorno de pruebas); dispositivos físicos; qué publica el repositorio (no se halló configuración de despliegue).

**Pendiente del autor.** Qué artefacto sustituye al `index.html` de la raíz.
