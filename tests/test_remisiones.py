"""F5 · las remisiones del núcleo al volátil (párrafos vida-enlace) y los «← volver a §N» del volátil al núcleo resuelven a un destino real.
Sobre el build (build/index.html y build/volatil/*.html): 1) cada href lleva a un archivo e id existentes; 2) el §N citado en la remisión es el número
con que empieza el título del destino; 3) los casos nombrados en una remisión existen en la página destino; 4) los rótulos «(continuación)» tienen un único formato."""
import re, sys, html, pathlib
b = pathlib.Path(__file__).resolve().parents[1] / "build"
leer = lambda p: p.read_text("utf-8")
nuc = leer(b / "index.html"); vol = {p.name: leer(p) for p in (b / "volatil").glob("*.html")}
tx = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def destino(href, desde):
    f, _, i = href.partition("#")
    return (nuc if not f or f == "index.html" else vol.get(pathlib.Path(f).name)), i
def titulo(pag, i):
    m = re.search(r'<(h[1-6])\b[^>]*\bid="%s"[^>]*>(.*?)</\1>' % re.escape(i), pag, re.S)
    if m: return tx(re.sub(r'<span[^>]*>.*?</span>', "", m.group(2), flags=re.S))
    return None if not re.search(r'\bid="%s"' % re.escape(i), pag) else ""
CASOS = {"s215-caso4": ["EchoLeak", "inyección que se copia", "AEPD"]}   # términos que una remisión promete en su destino
err = []; n = 0
for m in re.finditer(r'<p class="vida-enlace">(.*?)</p>', nuc, re.S):
    cuerpo = m.group(1); n += 1
    for h in re.findall(r'href="([^"]+)"', cuerpo):
        pag, i = destino(h, "index.html")
        if pag is None or titulo(pag, i) is None: err.append("no resuelve: %s  en «%s»" % (h, tx(cuerpo)[:70])); continue
        num = re.search(r"§\s*([A-Z]?\d+(?:\.\d+)*[a-z]?)", tx(cuerpo)); t = titulo(pag, i)
        if num and t and not t.lstrip("★ ").startswith(num.group(1)): err.append("§%s ≠ título «%s» (#%s)" % (num.group(1), t[:50], i))
        txt = tx(cuerpo)
        for k in CASOS.get(i, []):
            if k not in tx(pag): err.append("«%s» no está en el destino de #%s" % (k, i))
        for t_ in re.findall(r"volatil/([\w-]+)", txt):
            if t_ + ".html" not in vol: err.append("página volátil inexistente: " + t_)
for nom, pag in vol.items():
    for m in re.finditer(r'<a href="#([^"]+)">← volver a §([^<]+)</a>', pag):
        t = titulo(nuc, m.group(1))
        if t is None: err.append("%s: volver a #%s no existe en el núcleo" % (nom, m.group(1)))
        elif not t.startswith(m.group(2).strip()): err.append("%s: «volver a §%s» ≠ título «%s»" % (nom, m.group(2), t[:50]))
    for m in re.finditer(r"<h2[^>]*>([^<]*\(continuación\)[^<]*)", pag):
        if not re.match(r"^\S+ \(continuación\) \S", m.group(1)): err.append("%s: rótulo con formato distinto: %s" % (nom, m.group(1)))
print("remisiones comprobadas:", n, "· problemas:", len(err))
for e in err: print(" ", e)
sys.exit(1 if err else 0)
