"""F5: enlaces entre núcleo y volátil válidos; el texto movido sigue íntegro respecto a v189; cada data-vida tiene id y sello."""
import re, subprocess, sys, pathlib, html
raiz = pathlib.Path(__file__).resolve().parents[1]; b = raiz / "build"
subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(b / "index.html")], check=True, capture_output=True)
idx = (b / "index.html").read_text("utf-8"); orig = (raiz / "index.html").read_text("utf-8")
paginas = {p.name: p.read_text("utf-8") for p in (b / "volatil").glob("*.html")}
ids = lambda t: set(re.findall(r'\sid="([^"]+)"', t))
err = []
# 1 · enlaces núcleo→volátil y volátil→núcleo
for m in re.finditer(r'href="volatil/([^"#]+)#([^"]+)"', idx):
    if m.group(1) not in paginas or m.group(2) not in ids(paginas[m.group(1)]): err.append("núcleo→volátil roto: " + m.group(0))
for n, t in paginas.items():
    for m in re.finditer(r'href="\.\./index\.html#([^"]+)"', t):
        if m.group(1) not in ids(idx): err.append("volátil→núcleo roto en %s: #%s" % (n, m.group(1)))
# 2 · data-vida con id y sello
for n, t in paginas.items():
    for m in re.finditer(r'<(\w+)([^>]*data-vida="volatil"[^>]*)>', t):
        if ' id="' not in m.group(2): err.append("data-vida sin id en " + n)
    if t.count('data-vida="volatil"') != t.count("vida-sello"): err.append("bloques sin sello en " + n)
# 3 · texto de v189 movido íntegro: los párrafos del Caso 4 y de los dos matices están en la página volátil
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
vol = txt(paginas["ciberseguridad-casos.html"]); o = orig[orig.index('id="s215"'):orig.index('id="s216"')]
for frase in re.findall(r"<p>(.*?)</p>", o[o.index("Caso 4"):], re.S):
    f = txt(frase)
    if f and f not in vol: err.append("falta en el volátil: " + f[:70])
# 4 · lo que sigue en núcleo: la lección sin la fuente
if "Fuente: CVE-2025-32711" in idx[idx.index('id="s215"'):idx.index('id="s216"')]: err.append("la fuente del CVE sigue en el núcleo")
print("OK" if not err else "\n".join(err)); sys.exit(1 if err else 0)
