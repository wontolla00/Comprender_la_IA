# Registro v225 → v226 (17/12/2026)

Decisiones del autor (AskUserQuestion, 17/12/2026): quitar ★ de 6.13.4; aplicar D1–D7; C18 completo en 6.13.6 con remisión desde 6.12.3; hacer C19 y C21, aplazar C20.

## Cambios
- D1–D8 (ver `Contraste_6.13_Daly_2026-12-17.md`).
- C18: citas movidas a 6.13.6. La frase de 6.13.6 sobre la duplicación («porque los médicos rellenan campos estructurados… texto libre que nadie recupera») no tenía respaldo en Penn ni en Wrenn y se sustituyó por sus cifras.
- C19: `0176_html_s6x.html` → `0176_html_s614.html`; `orden.txt` lo coloca tras `0184_js29.js.html`; id `s614`; `#s6x` queda como ancla de compatibilidad (el test de ids de v189 lo exige y protege enlaces antiguos).
- C21: 6.5a, de ≈385 a ≈215 palabras. Se conserva la cifra 95–98 % de Calderon, la advertencia del compresor y el matiz medido.

## Pruebas
test_volatil (6460 textos), test_cifras, test_reensamblado (baseline regenerado), test_accesibilidad, test_remisiones (33), test_cajas_caducidad, test_fragmentos_equilibrados, test_resultados_capitulo y test_completo (1085 ids): OK. menciones_movidas: 1 preexistente (§2.4b).

## Pendiente
C20 (división del capítulo: recuperación / grafos / memoria); MCAS; Van Stijn y Wensley; Cap. 7.
