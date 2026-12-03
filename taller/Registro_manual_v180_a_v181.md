# Registro v180 → v181 (03/12/2026)

**Qué se hizo.** Una regla de estilo tras la de `table` (línea ~332): en `max-width: 768px`, `table { display:block; max-width:100%; overflow-x:auto }`. Aplica solo a las tablas del documento principal; los widgets en iframe tienen su propio estilo y no se tocan.

**Verificado a la vista (Chromium sin interfaz).** A 390 px: ancho de página 390 (antes 591), ninguna tabla sobresale del ancho y 151 tablas se desplazan dentro de su recuadro; en la tabla de §13.2b el recuadro permite llegar a las columnas que antes quedaban recortadas. A 1300 px: sin cambios (ancho de página 1300; tabla de §13.2b igual). Estructura: div y tablas equilibrados, sin ids duplicados.

**Sin verificar.** Tabletas reales y navegadores móviles reales (solo Chromium); si el desplazamiento táctil dentro de las tablas resulta incómodo; tablas dentro de widgets en iframe a pantalla estrecha; impresión (la regla no aplica en `@media print`, pero no se imprimió para comprobarlo).

**Efecto secundario conocido.** Al pasar a `display:block`, en pantallas estrechas las tablas no se estiran al 100 % cuando su contenido es más estrecho que la pantalla; no se ha visto como problema.
