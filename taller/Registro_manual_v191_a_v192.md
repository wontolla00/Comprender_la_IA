# Registro v191 → v192 (08/12/2026)

**Qué se hizo.** Cálculo de las rutas de lectura del Módulo 0 por el build (detalle en CHANGELOG v192). Copia de v191 en `archivo/Comprender_la_IA_2026_v191.html`.

**Verificado.** Nueve pruebas y `test_completo` en verde (1.079 ids únicos). Valores en el `index.html` generado: 13,5 / 4 / 17,5 / 6 h.

**Fallos y malos resultados.** Mi primera aserción nueva de `test_cifras` (buscar «~N h de lectura · N–N semanas» en el HTML final) saltaba también con las cifras calculadas: era una prueba mal planteada, no un fallo del manual; la sustituí por una comprobación sobre el fragmento fuente. El resultado de fondo es incómodo: con el método nuevo las rutas salen más cortas que las que el autor había escrito (Gobernanza de 12 h a 4 h), aunque el total del manual sube; las cifras antiguas eran estimaciones, probablemente de lector no experto y con práctica incluida, y la nueva solo mide lectura a un ritmo supuesto.

**No verificado.** Que 150 palabras/min sea el ritmo de los lectores; el tiempo de práctica (laboratorios, autoevaluación) no está incluido; los apéndices A y B se midieron en v189.

**Pendiente del autor.** Decidir si el ritmo debe ser más lento (una sola constante) y validarlo con lectores; si las rutas deben mostrar también horas de práctica.
