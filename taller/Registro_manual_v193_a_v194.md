# Registro v193 → v194 (08/12/2026)

**Qué se hizo.** Reordenado del Cap. 0 (propuesta 1 del informe de coherencia): §0.2 antes del bloque neurona/retropropagación/RNN-LSTM-GRU, que queda «Avanzado · Opcional» (oculto en modo núcleo); Transformer y atención detrás. Detalle en el CHANGELOG.

**Verificado.** Nueve pruebas y `test_completo` en verde; `test_reensamblado` con línea base regenerada (cambio intencionado de orden); contenido concatenado de los fragmentos troceados idéntico al original (aserción en el script). Navegador: orden de ids, modo núcleo, enlace `#s013b`, captura sin solapes, sin errores de página.

**Fallos y malos resultados.** Ninguno de contenido. Los errores de consola «ERR_TUNNEL_CONNECTION_FAILED» son recursos externos bloqueados en mi entorno, no del manual. `test_reensamblado` falló al principio por el cambio de orden, como era de esperar.

**Texto nuevo para aprobar.** Rótulos «Sección 0.1 (continuación) · Cómo aprende una red neuronal — Avanzado · Opcional» y «… · Transformer y atención»; nota «Avanzado · Opcional» (oculta en núcleo); frase «Con la idea de token y de probabilidad de §0.2, esta es la arquitectura que las combina.»

**No verificado / pendiente.** No he releído 0.2 y 0.1.4 entera para ver si alguna frase presupone el orden antiguo (la búsqueda de «como vimos», «como hemos visto», «ya vimos» no encontró nada); el subtítulo «en 60 minutos» sigue siendo incoherente con ≈ 1 h 30; las demás propuestas del informe (página «qué es una red neuronal», Cap. 5, etc.) siguen sin aplicar.

**Corrección posterior (mismo día).** Tras el commit descubrí que el índice general (0004) seguía con el orden antiguo; corregido y amendado en el mismo commit.
