# Registro v183 → v184 (06/12/2026)

**Qué se hizo.** Nota «Matiz (2026-12)» al final de §10.9.8 (Skills) con cómo mide Uber la utilidad de un skill. Copia de la v183 en `archivo/Comprender_la_IA_2026_v183.html`.

**Origen.** Post en francés sobre Uber (con infografía en inglés), que se descarta como fuente y no se cita; se cita el blog original de Uber (Triaje `2026-12-06 (g)`, CI-UB-1).

**Verificado (blog de Uber, mediante resumen automático de la página).** Sin skill: +13 % de llamadas a herramientas, 6 veces más errores de herramienta, +31 % de tiempo; el skill gana el 87 % de las comparaciones a ciegas (skill de consulta al almacén de datos). 50.000-70.000 tokens de definiciones con más de 100 herramientas. −46 % de coste en un skill de tracing (subagente, modelo más barato) y −32 % en uno de búsqueda (script al cargar). Papercuts: «miles en tres meses, cientos corregidos». Más de 5.000 skills y más de un millón de invocaciones en un mes. Ejemplo del mensaje de commit en un fichero temporal compartido.

**No trasladado.** «1,4 M → 900 tokens»: solo en el texto alternativo de la figura 14 («consulta de 50 filas»), estimación de Uber. Titular del post («Uber suprimió todos los skills»): el blog describe skills generados y regenerados desde un `spec.md`, no suprimidos. Cifras del meetup de Mirakl (319 PR, 428 hallazgos; 149 + 254 = 403, faltan 25) y benchmark propio del autor del post: sin fuente.

**Sin verificar.** Texto completo del blog (solo resumen automático); resultados de la prueba de quitar instrucciones a los skills (el blog no da cifras); protocolo del juez a ciegas.
