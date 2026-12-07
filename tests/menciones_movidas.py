"""F5 · menciones en prosa (no enlaces) de secciones que ya viven en volatil/. Los tests de href no las ven.
Busca en los fragmentos del núcleo, fuera de <a>…</a>, <script>, <style>, <pre> y etiquetas: «§16.2», «16.6b», «21.11», «R.4», «Cap. 16», «22.2», «22.10.3», «22.3.1», «15.4b», «A.2», «A.3», «D.1», «13.11», «15.6»….
Sale con código 1 si queda alguna sin enlazar. Con --lista imprime las menciones con contexto."""
import re, sys, pathlib, json
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "manual" / "src"
movidas = {}   # número → id
for tema in (src / "volatil").iterdir():
    for f in tema.glob("*.html"):
        t = f.read_text("utf-8")
        for m in re.finditer(r'<h2 id="([^"]+)"[^>]*data-vida="volatil"|<h2 id="([^"]+)" data-vida', t):
            i = m.group(1) or m.group(2)
            n = re.sub(r"^s", "", i)
            movidas[i] = tema.name
SEC = {"16.1": "s161", "16.2": "s162", "16.3": "s163", "16.4": "s164", "16.5": "s165", "16.6": "s166", "16.6b": "s166b", "16.7": "s167", "21.11": "s2111", "R.4": "r-m4"}
# sección movida (con o sin «§» / «Cap. » delante) o el Cap. 16 entero; el rango «Caps. 11–16» no cuenta: el capítulo sigue existiendo
NUM = re.compile(r"(?<![\w.\-/#])(?:§\s?|Caps?\. ?)?(16\.[1-7]b?|21\.(?:2|8|12)|21\.11|R\.4|22\.(?:2|4|6|7|10)(?:\.\d+)?|22\.3\.[12]|15\.4[bc]|15\.6|13\.11|13\.14(?:\.[1-7])?|2\.4b|6\.10(?:\.[1-3]|b)?|5\.7[bcdeg]|9\.5|9\.7b|A\.[23]|D\.[12])(?![A-Za-z0-9])(?!\.\d)|(?<![\w.\-/#])(Cap\. ?16)(?![\d.]\d)(?![\w])")
ESCAPE = re.compile(r"<(script|style|pre|code|svg)\b.*?</\1>|<a\b.*?</a>|<[^>]+>", re.S)
hallazgos = []
for f in sorted((src / "frag").glob("*.html")):
    t = f.read_text("utf-8")
    if f.name.startswith(("0004_", "0431_")): pass   # TOC y glosario también cuentan
    # enmascarar lo que no es prosa conservando posiciones
    mask = ESCAPE.sub(lambda m: " " * len(m.group(0)), t)
    for m in NUM.finditer(mask):
        ctx = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t[max(0, m.start() - 70): m.end() + 60]))
        hallazgos.append((f.name, m.group(0), ctx))
if "--lista" in sys.argv:
    for h in hallazgos: print("%-52s %-14s %s" % h)
print("menciones sin enlazar:", len(hallazgos)); sys.exit(1 if hallazgos else 0)
