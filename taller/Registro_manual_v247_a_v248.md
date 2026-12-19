# Registro v247 → v248 (19/12/2026)

Alcance: Caps. 14, 15 y 16. Detalle por punto en `taller/Informe_revision_cap14.md`, `Informe_revision_cap15.md` e `Informe_revision_cap16.md`.

## Cambios
- Cap. 14: correcciones de fuentes y redacción; Matiz SASE movido a §14.5.
- Cap. 15: caso ancla ilustrativo, tabla de caching verificada con documentación de proveedores (19/12/2026) y OpenRouter, fórmula TCO, matiz Mooncake.
- Cap. 16: calendario y sanciones del AI Act contrastados con los textos oficiales del DOUE (Reg. 2024/1689 y 2026/1744, subidos por el autor); filas de marco internacional; widget del test.

## Pruebas y resultados
- cifras, accesibilidad, remisiones, resultados_capitulo, cajas_caducidad, fragmentos_equilibrados, completo (v189): OK.
- `menciones_movidas`: 1 fallo preexistente (§2.4b). Un segundo (§16.7 en 0353, introducido en esta versión) se detectó y se enlazó.
- `test_volatil`: primer intento FALLÓ (37 textos de v189 reescritos); añadidos a EDITADOS (v248).
- `test_reensamblado`: línea base desfasada (esperable); regenerada.

## Errores propios registrados
- Propuse renombrar «Art. 4 bis» a «4a» a partir de fuentes secundarias en inglés; el texto oficial en español dice «Artículo 4 bis». Retirado; el manual estaba bien.
- Dos supuestos del manual (§4.5 pequeñas empresas de mediana capitalización; Matiz del art. 27(4) en §21.11) se contradecían con el texto oficial del Ómnibus; corregidos.

## Limitaciones (para futuros artículos)
- Verificaciones web a nivel de resumen salvo los dos PDFs del DOUE, leídos íntegros.
- Google caching: no verificada. Precios de OpenRouter: verificación a nivel de resumen de la API.
- Pendientes: matices opcionales del AI Act (arts. 25(2), 5(1 bis), 75); barrido ABJ/ReDPJ; «Mistral 99,4 % / LLaMA-3 98,4 %» sin verificar.
