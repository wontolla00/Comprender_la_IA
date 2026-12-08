# Pendientes para F6 (apuntados en F5)

**Estado 07/12/2026:** el defecto de contraste en oscuro está corregido (regla al final de `css/base.css`); contrastes medidos abajo. La lista de comprobación visual sigue abierta.

## Contraste de enlaces en modo oscuro (un solo defecto)
- Enlace «← Comprender la IA» de la barra superior de las páginas volátiles (aparcado a petición del autor: se corrige al final de F5).
- **13.16, en oscuro:** el enlace «Rabanser, Kapoor et al. (arXiv 2602.16666…)» sale azul oscuro sobre fondo oscuro, casi ilegible. Antes se leía algo mejor solo porque el recuadro `resultado-final` que envolvía por error 13.14.6–13.16 le daba un fondo más claro; no lo causó el arreglo de marcado (commit `ced586b`).
- Enlace «§13.11» del callout de 13.16: débil en claro y en oscuro.

Lista de comprobación visual de ese arreglo: topbar de las páginas volátiles, enlace de Rabanser en 13.16, enlace §13.11 en 13.16, en claro y oscuro.

## Resuelto: contraste en oscuro (07/12/2026)
Causa única: enlaces sin clase con el azul por defecto del navegador (#0000ee, ≈1,6:1 sobre #1e293b). Corrección: `:where(body.dark) a:where(:not([class]))` en #8ec5ff (visitado #c4b5fd), más `body.dark .topbar-title a`. Especificidad de `a`, así que cualquier regla propia del manual sigue ganando.
Medido con Chromium (color calculado y fondo del ancestro): oscuro 8,07:1 en los tres enlaces (topbar, Rabanser, §13.11). Claro, sin cambios: 9,4 / 9,4 / 7,7. En claro el «§13.11» cumple contraste; si se ve flojo es por tamaño o subrayado, no por color.

## Comprobación visual (07/12/2026)
Hecha: ver CHANGELOG (F6). Móvil (375/768 px) e impresión de las páginas volátiles: hechos el 08/12/2026 (ver CHANGELOG). Impresión del núcleo y perfiles de dispositivo emulados: hechos el 08/12/2026. Sin comprobar: dispositivos físicos y motores Safari/Samsung. Abiertos y no de F5: 9 px de desborde a 320 px por un `<code>` (ya en v189), la barra fija alta en móvil y las 5 pruebas con `onclick` roto.
