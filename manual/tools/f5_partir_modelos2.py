"""F5 parte 2 · tema modelos, segunda tanda (una sola vez; decisiones del autor, 07/12/2026):
 · 6.10 entera (0168 + el script del estimador 0169 + 0170 hasta antes del comentario de 6.11) → volatil/modelos; el núcleo conserva el comentario y el separador de 0170.
 · 9.1: solo el recuadro «Concepto del autor: ARC-AGI-3» (entero) → volatil/modelos, bajo un <h2> estructural «9.1 (continuación)»; el resto de 9.1 se queda.
 · 3.4: no se mueve; el recuadro «Matiz (2026-11)» se marca con data-vida y sello.
Bytes movidos; solo se añaden ids, data-vida, sellos y enlaces."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/modelos"
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
def wr(p, s): pathlib.Path(p).write_bytes(s.encode("utf-8"))
def bal(t):
    t = re.sub(r"<(script|style|pre)\b.*?</\1>", "", t, flags=re.S); t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    return len(re.findall(r"<div\b", t)) - len(re.findall(r"</div>", t)), len(re.findall(r"<details\b", t)) - len(re.findall(r"</details>", t))
def marcar(s):
    mh = re.search(r'<h2( id="([^"]+)")?([^>]*)>(.*?)</h2>', s)
    return s[:mh.start()] + '<h2 id="%s" data-vida="volatil"%s>%s %s</h2>' % (mh.group(2), mh.group(3), mh.group(4), SELLO) + s[mh.end():]
def stub(id_, num, txt): return '<p class="vida-enlace"><em>Material volátil: <a href="#%s">§%s (%s)</a>, en volatil/modelos.</em></p>\n' % (id_, num, txt)
D = json.load(open(raiz / "src/duraciones.json", encoding="utf-8")); F = D["fragmentos"]
# ── 6.10
a, b, c = rd("0168_html_s610.html"), rd("0169_js25.js.html"), rd("0170_html_cabecera.html")
k = c.index("<!-- ═════"); assert c.count("<!-- ═════") == 1
p170, r170 = c[:k], c[k:]
for x in (a, p170): assert bal(x) == (0, 0), bal(x)
subprocess.run(["git", "mv", str(frag / "0168_html_s610.html"), str(d / "0168_html_s610.html")], check=True, cwd=raiz)
subprocess.run(["git", "mv", str(frag / "0169_js25.js.html"), str(d / "0169_js25.js.html")], check=True, cwd=raiz)
wr(d / "0168_html_s610.html", marcar(a)); wr(d / "0170_s610_modelos.html", p170)
wr(frag / "0168_html_s610.html", stub("s610", "6.10", "viabilidad real de GraphRAG con modelos locales")); wr(frag / "0170_html_cabecera.html", r170)
F["0170_s610_modelos.html"] = [F["0170_html_cabecera.html"][0], 0]
for n in ("0168_html_s610.html", "0170_html_cabecera.html"): F[n] = [F[n][0], 0]
o = raiz / "src/orden.txt"; L = o.read_text("utf-8").splitlines(); L.remove("0169_js25.js.html"); o.write_text("\n".join(L) + "\n", "utf-8")
# ── 9.1
s = rd("0211_html_s91.html"); i = s.index('<div class="callout concept">\n<div class="nota-frontera">'); assert s.count('<div class="callout concept">') == 1
pieza, resto = s[i:], s[:i]; assert bal(pieza) == (0, 0), bal(pieza)
h2 = '<h2 id="s91-arc-agi3" data-vida="volatil">9.1 (continuación) Concepto del autor: ARC-AGI-3, el límite arquitectónico de los LLMs ' + SELLO + '</h2>\n<p><a href="#s91">← volver a §9.1</a></p>\n'
wr(d / "0211_s91_arc_modelos.html", h2 + pieza); wr(frag / "0211_html_s91.html", resto + stub("s91-arc-agi3", "9.1", "Concepto del autor: ARC-AGI-3, el límite arquitectónico de los LLMs"))
F["0211_s91_arc_modelos.html"] = ["cap9", 0]
# ── orden de la página: 6.10 tras 5.7g; ARC de 9.1 antes de 9.5
oo = d / "orden.txt"; L = oo.read_text("utf-8").split()
L[L.index("0215_s95_modelos.html"):L.index("0215_s95_modelos.html")] = ["0211_s91_arc_modelos.html"]
L[L.index("0129_s57g_modelos.html") + 1:L.index("0129_s57g_modelos.html") + 1] = ["0168_html_s610.html", "0169_js25.js.html", "0170_s610_modelos.html"]
oo.write_text("\n".join(L) + "\n", "utf-8")
# ── 3.4: el Matiz (2026-11) se marca en el núcleo
p = frag / "0075_html_s34.html"; t = rd("0075_html_s34.html")
old = '<div class="nota" id="s34-similitud-2026-11">\n<strong>🔎 Matiz (2026-11) · Tres métricas que oirás y que la tabla no recoge: BERTScore, METEOR y perplejidad</strong>'
assert t.count(old) == 1
wr(p, t.replace(old, '<div class="nota" id="s34-similitud-2026-11" data-vida="volatil">\n<strong>🔎 Matiz (2026-11) · Tres métricas que oirás y que la tabla no recoge: BERTScore, METEOR y perplejidad</strong> ' + SELLO))
# ── tema.json y duraciones
t = json.loads((d / "tema.json").read_text("utf-8"))
t["prerrequisito"] = "Caps. 2, 5, 6 y 9"
t["descripcion"] = t["descripcion"].replace("la guía de selección de modelos de razonamiento,", "la viabilidad real de GraphRAG con modelos locales (6.10), el recuadro ARC-AGI-3 de 9.1, la guía de selección de modelos de razonamiento,")
assert "6.10" in t["descripcion"]
(d / "tema.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), "utf-8")
json.dump(D, open(raiz / "src/duraciones.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(L)
