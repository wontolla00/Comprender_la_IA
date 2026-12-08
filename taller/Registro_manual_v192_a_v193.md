# Registro v192 → v193 (08/12/2026)

**Qué se hizo.** Ritmo de lectura 150 → 100 palabras/min por decisión del autor; recálculo de capítulos, módulos, rutas y meses; arreglo de una contradicción que dejé en v192. Detalle en el CHANGELOG v193. Copia de v192 en `archivo/Comprender_la_IA_2026_v192.html`.

**Verificado.** Nueve pruebas y `test_completo` (1.079 ids únicos) en verde tras ajustar `test_volatil` y `test_cifras`.

**Fallos y malos resultados.** En v192 dejé sin sustituir las horas y semanas de las rutas antiguas en «Gestión del tiempo» (el patrón «(~8 h)» no coincidía con mi búsqueda), y `test_volatil` no lo detectó porque admitía todo el párrafo como editado. Lo vi al leer el fragmento para el cambio de ritmo. Se añadió una comprobación de fuente en `test_cifras` para 0003 y 0009. Dos veces seguidas una cifra tecleada se me escapó: el patrón de búsqueda por regex no garantiza haberlas encontrado todas; queda la comprobación de `test_cifras` como red, pero solo cubre 0003 y 0009.

**No verificado.** Otras cifras de tiempo tecleadas en fragmentos que no sean 0003, 0004, 0006, 0009 y las cabeceras de capítulo (p. ej. Caps. 20, 21, apéndices: «20 minutos», «Sin tiempo fijo»); el ritmo real de los lectores.
