# F5 · cifras de tiempo del manual (7/12/2026)

## Método original

Los minutos de cada capítulo son estimaciones del autor escritas en la cabecera (sin método reproducible: implican entre 28 y 418 palabras por minuto). Los totales de módulo salen de **sumar los minutos de las cabeceras** de sus capítulos y redondear (CHANGELOG v137: «Caps. 0–4 suman 280 min de lectura → ~5 h»; se reproduce: 60+55+60+55+50 = 280). Excluyen Checkpoint, Entregable y laboratorios (son «horas de trabajo»). Las horas de las rutas por perfil («~8 / ~12 / ~20 / ~30 h») usan otra definición: «lectura activa… incluye la práctica y el repaso»; no se pueden derivar de los minutos de capítulo.

## Lo que calcula ahora el build (`build/cifras.json`)

- **completo** = suma de minutos declarados por el autor (método original, sin cambios).
- **núcleo** = para cada capítulo, minutos declarados × (palabras que quedan en el núcleo ÷ palabras del capítulo en v189): se conserva el ritmo implícito de cada capítulo.
- **modo núcleo** = lo mismo sin las secciones `data-nivel="profundidad"` (las que oculta el modo núcleo).

| Módulo | completo | núcleo | modo núcleo |
|---|---|---|---|
| 1 | 280 min (4.7 h) | 276 min | 255 min |
| 2 | 400 min (6.7 h) | 400 min | 288 min |
| 3 | 335 min (5.6 h) | 303 min | 182 min |
| 4 | 160 min (2.7 h) | 160 min | 160 min |

Suma Módulos 1–4: completo 1175 min (≈ 19.6 h), núcleo 1140 min (≈ 19.0 h), modo núcleo 886 min (≈ 14.8 h).

| Capítulo | declarado | núcleo | modo núcleo | volátil |
|---|---|---|---|---|
| cap0 | 60 | 60 | 60 | 0 |
| cap1 | 55 | 55 | 38 | 0 |
| cap2 | 60 | 60 | 56 | 0 |
| cap3 | 55 | 55 | 55 | 0 |
| cap4 | 50 | 46 | 46 | 4 |
| cap5 | 80 | 80 | 23 | 0 |
| cap6 | 55 | 55 | 51 | 0 |
| cap7 | 60 | 60 | 60 | 0 |
| cap8 | 90 | 90 | 63 | 0 |
| cap9 | 55 | 55 | 42 | 0 |
| cap10 | 60 | 60 | 50 | 0 |
| cap11 | 55 | 55 | 36 | 0 |
| cap12 | 60 | 60 | 48 | 0 |
| cap13 | 60 | 60 | 25 | 0 |
| cap14 | 55 | 55 | 29 | 0 |
| cap15 | 55 | 55 | 25 | 0 |
| cap16 | 50 | 18 | 18 | 32 |
| cap17 | 55 | 55 | 55 | 0 |
| cap18 | 55 | 55 | 55 | 0 |
| cap19 | 50 | 50 | 50 | 0 |
| cap22 | 80 | 80 | 66 | 0 |

## Cifras escritas a mano que quedan (inventario por fragmento)

Se calculan ya por el build: cabecera, TOC y mapa del Módulo 3 y la meta del Cap. 16. El resto sigue a mano y **no coincide entre sí**:

- `0003` ⏱ ~20 h de lectura · 7–13 semanas a ritmo real
- `0003` ⏱ ~12 h de lectura · 4–8 semanas a ritmo real
- `0003` ⏱ ~30 h de lectura · 10–20 semanas a ritmo real
- `0003` ⏱ ~8 h de lectura · 3–5 semanas a ritmo real
- `0004` ~5 h · Obligatorio todos los perfiles
- `0004` · 60 min
- `0004` · 90 min
- `0004` · 70 min
- `0004` · 50 min
- `0004` ~8 h · Ingeniero / Arquitecto
- `0004` · 80 min
- `0004` ~2 h · Todos los perfiles
- `0004` · 40 min
- `0004` · 30 min
- `0005` ⏱ 20 minutos
- `0006` 20 min</
- `0006` ~5 horas
- `0006` ~8 horas
- `0006` ~2 horas
- `0009` ~21 horas): 2–4 meses. Si añades los Módulos 5 y
- `0009` ~8 h) ≈ 3–5 semanas; Gobernanza/Compliance (~12 h) ≈ 4–8 semanas
- `0009` ~20 h) ≈ 7–13 semanas; Arquitecto/Producción (~30 h) ≈ 10–20 sema
- `0009` En ruta completa (Módulos 1–4, el núcleo obligatorio de ~21 horas): 2–4 meses
- `0009` l, el tiempo depende de la carga de cada una (ver rutas MVP): Manager/Producto (~8 h) ≈ 3–5 semanas; Gobernanza/Compliance (~12 h) ≈ 4–8 sem
- `0009` ; Ingeniero/Datos (~20 h) ≈ 7–13 semanas; Arquitecto/Producción (~30 h) ≈ 10–20 semanas
- `0011` ⏱ ~5 horas en total
- `0012` ⏱ 60 minutos
- `0017` ⏱ 50 min · 🎯 Todos los perfiles · 📋 Sin prerrequisitos técnicos
- `0023` ⏱ 35 min · 🎯 Todos los perfiles · 📋 Sin prerrequisitos técnicos
- `0024` ⏱ 50 min · 🎯 Todos los perfiles · 📋 Sin prerrequisitos técnicos
- `0032` ⏱ 55 minutos
- `0049` 3 minutos</
- `0060` ⏱ 60 minutos
- `0071` ⏱ 55 minutos
- `0083` ⏱ 50 minutos
- `0095` ⏱ 3–5 horas de trabajo
- `0096` ⏱ 80 minutos
- `0116` 3 minutos</
- `0130` ⏱ 55 minutos
- `0186` ⏱ 60 minutos
- `0189` 15 minutos</
- `0189` 4 minutos</
- `0194` ⏱ 90 minutos
- `0210` ⏱ 55 minutos
- `0228` ⏱ 60 minutos
- `0245` 30 minutos</
- `0259` ⏱ 2–3 horas de trabajo
- `0262` ⏱ 55 minutos
- `0275` ⏱ 60 minutos
- `0280` 4 minutos</
- `0291` ⏱ 60 minutos
- `0314` ⏱ 55 minutos
- `0325` ⏱ 55 minutos
- `0325` ~15 h/mes de ingeniería a 80 €/h, el TCO ronda los 4.500 €/mes —
- `0354` ⏱ 3–4 horas de trabajo
- `0355` ⏱ ~3 horas
- `0356` ⏱ 55 minutos
- `0363` ⏱ 55 minutos
- `0371` ⏱ 50 minutos
- `0382` 5 minutos</
- `0403` ⏱ 80 minutos
- `0457` ⏱ 20 minutos

## Incoherencias ya presentes en v189

- Módulo 3: cabecera «~6 horas», TOC «~7 h», mapa «~7 horas» (suma de capítulos: 335 min ≈ 5,6 h).
- Los minutos por capítulo del TOC no coinciden con los de las cabeceras (p. ej. Cap. 11: 50 frente a 55; Cap. 16: 60 frente a 50).
- Módulo 2: mapa «~8 horas» frente a 400 min (6,7 h); Módulo 4: «~3 horas»/«~2 horas» frente a 160 min (2,7 h).
- «Núcleo obligatorio de ~21 horas» (Módulos 1–4) y rutas por perfil: dependen de qué capítulos incluyen; las rutas que pasan por el Cap. 16 incluyen ahora una parte que vive en volatil/.

## Pendiente de decisión del autor

1. ¿Qué cifra manda en el TOC por capítulo: la de la cabecera o la del TOC? (hoy discrepan en la mayoría).
2. ¿Se sustituyen también las cifras de los Módulos 1, 2 y 4 por las calculadas, y se definen las rutas por perfil como Σ minutos de capítulo × un factor de práctica declarado?
3. El ritmo por capítulo es el que implica la estimación del autor; el Cap. 16 núcleo sale en ≈ 18 min (no 11): 16.x más el esqueleto, al ritmo de ese capítulo (50 min / 6.115 palabras).

