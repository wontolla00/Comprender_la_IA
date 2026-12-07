"""F5 · informe de cifras de tiempo: inventario de todas las cifras de horas/minutos escritas en el manual, el método original,
y lo que calcula el build (lee build/cifras.json). Escribe manual/informes/f5-cifras-de-tiempo.md."""
import re, json, pathlib, html
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "src"
c = json.loads((raiz.parent / "build/cifras.json").read_text("utf-8")); dur = json.loads((src / "duraciones.json").read_text("utf-8"))
tx = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
PAT = re.compile(r"[~≈]?\s?\d+(?:[,.]\d+)?(?:\s?[–-]\s?\d+)?\s?(?:h\b|horas?\b|min\b|minutos\b|semanas\b)")
inv = []
for f in sorted((src / "frag").glob("*.html")):
    t = f.read_text("utf-8")
    for m in re.finditer(r"(⏱[^<]*|~\s?\d+\s?h\b[^<]{0,60}|~\s?\d+\s?horas[^<]{0,40}|·\s?\d+\s?min\b|≈\s?\d+(?:[,.]\d+)?\s?h\b|~\d+ h de lectura[^<]*|\d+ min(?:utos)?</)", t):
        s = tx(m.group(0))
        if PAT.search(s): inv.append((f.name[:4], s[:90]))
    if f.name[:4] in ("0009",):
        for m in re.finditer(r"[^.]{0,80}~\s?\d+\s?h[^.]{0,60}", tx(t)): inv.append((f.name[:4], m.group(0).strip()[:140]))
L = ["# F5 · cifras de tiempo del manual (7/12/2026)\n"]
L += ["## Método original\n", "Los minutos de cada capítulo son estimaciones del autor escritas en la cabecera (sin método reproducible: implican entre 28 y 418 palabras por minuto). "
      "Los totales de módulo salen de **sumar los minutos de las cabeceras** de sus capítulos y redondear (CHANGELOG v137: «Caps. 0–4 suman 280 min de lectura → ~5 h»; se reproduce: 60+55+60+55+50 = 280). "
      "Excluyen Checkpoint, Entregable y laboratorios (son «horas de trabajo»). Las horas de las rutas por perfil («~8 / ~12 / ~20 / ~30 h») usan otra definición: «lectura activa… incluye la práctica y el repaso»; no se pueden derivar de los minutos de capítulo.\n",
      "## Lo que calcula ahora el build (`build/cifras.json`)\n",
      "- **completo** = suma de minutos declarados por el autor (método original, sin cambios).",
      "- **núcleo** = para cada capítulo, minutos declarados × (palabras que quedan en el núcleo ÷ palabras del capítulo en v189): se conserva el ritmo implícito de cada capítulo.",
      "- **modo núcleo** = lo mismo sin las secciones `data-nivel=\"profundidad\"` (las que oculta el modo núcleo).\n",
      "| Módulo | completo | núcleo | modo núcleo |", "|---|---|---|---|"]
for k, v in c["modulos"].items(): L.append("| %s | %d min (%s h) | %d min | %d min |" % (k, v["completo"], round(v["completo"] / 60, 1), v["nucleo"], v["modo_nucleo"]))
L += ["\nSuma Módulos 1–4: completo %d min (≈ %.1f h), núcleo %d min (≈ %.1f h), modo núcleo %d min (≈ %.1f h)." % tuple(x for k in ("completo", "nucleo", "modo_nucleo") for x in (sum(v[k] for v in c["modulos"].values()), sum(v[k] for v in c["modulos"].values()) / 60)),
      "\n| Capítulo | declarado | núcleo | modo núcleo | volátil |", "|---|---|---|---|---|"]
for k, v in c["capitulos"].items(): L.append("| %s | %d | %.0f | %.0f | %.0f |" % (k, v["completo"], v["nucleo"], v["modo_nucleo"], v["volatil"]))
L += ["\n## Cifras escritas a mano que quedan (inventario por fragmento)\n", "Se calculan ya por el build: cabecera, TOC y mapa del Módulo 3 y la meta del Cap. 16. El resto sigue a mano y **no coincide entre sí**:\n"]
seen = set()
for f, s in inv:
    if (f, s) in seen: continue
    seen.add((f, s)); L.append("- `%s` %s" % (f, s))
L += ["\n## Incoherencias ya presentes en v189\n", "- Módulo 3: cabecera «~6 horas», TOC «~7 h», mapa «~7 horas» (suma de capítulos: 335 min ≈ 5,6 h).",
      "- Los minutos por capítulo del TOC no coinciden con los de las cabeceras (p. ej. Cap. 11: 50 frente a 55; Cap. 16: 60 frente a 50).",
      "- Módulo 2: mapa «~8 horas» frente a 400 min (6,7 h); Módulo 4: «~3 horas»/«~2 horas» frente a 160 min (2,7 h).",
      "- «Núcleo obligatorio de ~21 horas» (Módulos 1–4) y rutas por perfil: dependen de qué capítulos incluyen; las rutas que pasan por el Cap. 16 incluyen ahora una parte que vive en volatil/.\n",
      "## Pendiente de decisión del autor\n", "1. ¿Qué cifra manda en el TOC por capítulo: la de la cabecera o la del TOC? (hoy discrepan en la mayoría).",
      "2. ¿Se sustituyen también las cifras de los Módulos 1, 2 y 4 por las calculadas, y se definen las rutas por perfil como Σ minutos de capítulo × un factor de práctica declarado?",
      "3. El ritmo por capítulo es el que implica la estimación del autor; el Cap. 16 núcleo sale en ≈ 18 min (no 11): 16.x más el esqueleto, al ritmo de ese capítulo (50 min / 6.115 palabras).\n"]
(raiz / "informes/f5-cifras-de-tiempo.md").write_text("\n".join(L) + "\n", "utf-8"); print("líneas inventario:", len(seen))
