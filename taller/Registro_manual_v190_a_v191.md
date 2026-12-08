# Registro v190 → v191 (08/12/2026)

**Qué se hizo.** Corrección de los tiempos de lectura (primer paso para tratar la queja de densidad). Detalle y método en la entrada v191 del CHANGELOG. Copia de v190 en `archivo/Comprender_la_IA_2026_v190.html`.

**Verificado.** Nueve pruebas en verde tras actualizar `test_cifras` (nueva aserción: ningún capítulo dura menos de palabras/150; ningún «⏱ N minutos» tecleado), `test_volatil` (tres cadenas de v189 editadas a propósito) y la referencia de `test_reensamblado`. `test_completo`: 1.079 ids únicos, 0 anclas rotas. Valores: Cap. 5 2 h 20 min, Cap. 10 2 h 45 min (núcleo), Módulos 1–4 26,1 h.

**Fallos y malos resultados.** `test_cifras` comprobaba que los Caps. 0–4 sumaran 280 min (método original): dejó de cumplirse al cambiar el método, aserción reemplazada, no ignorada. `test_volatil` marcó tres textos «perdidos» (los totales de módulo y las «~21 horas»), que eran cifras tecleadas sustituidas por cifras calculadas: añadidos a las excepciones. `test_reensamblado` falló por diseño y se regeneró su referencia. Aviso de método: las rutas de lectura del Módulo 0 no se pudieron recalcular (ver CHANGELOG).

**No verificado.** Que 150 palabras/min sea el ritmo real de los lectores (se eligió porque reproduce el total de ~21 h que el manual ya anunciaba; sin medición con lectores). Las pantallas en navegador no se revisaron tras este cambio (solo texto).

**Pendiente del autor.** Rutas de lectura y calendario del Módulo 0; si se quiere un rango en lugar de un valor; tiempos de Caps. 20, 21 y apéndices.
