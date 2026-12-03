# Registro v179 → v180 (03/12/2026)

**Qué se hizo.** Comprobación visual en navegador (Chromium sin interfaz, `index.html` v179) de lo añadido entre v173 y v179.

**Verificado a la vista.** Tablas de §0.1.4 (6 filas) y §13.2b; nota `s1096-cuatro-maniobras-2026-12` (tabla, enlaces, límites); widgets de §0.1.3b; cabecera con versión. Sin errores de JavaScript; solo recursos externos no cargados desde el entorno de prueba.

**Defecto encontrado y corregido.** Figura de 11 pasos del Cap. 0: «§0.2.4 · Mód. 1» (paso 3) chocaba con la etiqueta PREFILL; el texto del paso 5 desbordaba el recuadro y pisaba «§5.5c». Acortados ambos textos; además, las referencias de los pasos 4 y 8 («§0.1.4 · 5.5d», «§0.2.5 · 0.3.3») se acortan y pasan a cuerpo 11 porque rozaban la barra PREFILL/DECODE. Figura comprobada de nuevo tras la corrección: sin solapamientos.

**Sin verificar.** Párrafo de Rastogi en §12.4b (sección plegada «profundización», no desplegada en la prueba); interacción de los widgets (solo vistos en reposo); modo oscuro y móvil.
