"""Métricas de línea base del manual (§1 del encargo). Uso: python -I tests/metricas.py [index.html]"""
import re, sys, json, hashlib, html as H
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "index.html"
raw = open(path, "rb").read()
t = raw.decode("utf-8")
m = {}
m["bytes"] = len(raw)
m["lineas (saltos \\n)"] = t.count("\n")
m["lineas (splitlines)"] = len(t.split("\n"))
m["sha256"] = hashlib.sha256(raw).hexdigest()

styles = re.findall(r"<style\b[^>]*>(.*?)</style>", t, re.S | re.I)
scripts = re.findall(r"<script\b([^>]*)>(.*?)</script>", t, re.S | re.I)
m["<style>"] = len(styles)
m["<script>"] = len(scripts)
m["CSS chars"] = sum(map(len, styles))
m["JS chars"] = sum(len(b) for _, b in scripts)
m["scripts con src"] = sum(1 for a, _ in scripts if "src=" in a)

# palabras visibles
body = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S | re.I)
txt = H.unescape(re.sub(r"<[^>]+>", " ", body))
words = re.findall(r"\S+", txt)
m["palabras visibles"] = len(words)
m["horas a 200 ppm"] = round(len(words) / 200 / 60, 1)

for h in ("h1", "h2", "h3"):
    m[h] = len(re.findall(rf"<{h}\b", t, re.I))
m["tablas"] = len(re.findall(r"<table\b", t, re.I))
m["td"] = len(re.findall(r"<td\b", t, re.I))
m["th"] = len(re.findall(r"<th\b", t, re.I))
m["caption"] = len(re.findall(r"<caption\b", t, re.I))
m["th scope"] = len(re.findall(r"<th\b[^>]*\bscope=", t, re.I))
m['style=" (doble)'] = len(re.findall(r'\sstyle="', t))
m["style=' (simple)"] = len(re.findall(r"\sstyle='", t))
nos = re.sub(r"<script\b.*?</script>", "", t, flags=re.S | re.I)
m["onclick= en marcado (fuera de <script>)"] = len(re.findall(r"\sonclick=", nos))
m["onclick (toda aparición del texto)"] = t.count("onclick")
m["addEventListener (llamadas en JS)"] = len(re.findall(r"\.addEventListener\(", "\n".join(b for _, b in scripts)))

js = "\n".join(b for _, b in scripts)
m["JS var"] = len(re.findall(r"\bvar\s", js))
m["JS let"] = len(re.findall(r"\blet\s", js))
m["JS const"] = len(re.findall(r"\bconst\s", js))
m["innerHTML"] = js.count("innerHTML")
m["getElementById"] = js.count("getElementById")
m["querySelector(All)"] = len(re.findall(r"querySelector(All)?\(", js))
m["IIFE"] = len(re.findall(r"\(function\s*\(|\(\(\)\s*=>\s*\{|\(\s*\(\)\s*=>", js))
m["'use strict'"] = len(re.findall(r"['\"]use strict['\"]", js))

ids = re.findall(r'\sid="([^"]+)"', t)
m["id únicos"] = len(set(ids))
m["id duplicados"] = sum(1 for k, v in Counter(ids).items() if v > 1)
hrefs = re.findall(r'href="#([^"]*)"', t)
m['href="#" (vacío)'] = sum(1 for h in hrefs if h == "")
idset = set(ids)
rotos = sorted({h for h in hrefs if h and h not in idset})
m["href=#x sin id (incl. plantillas JS)"] = len(rotos)
m["href=#x sin id (muestra)"] = rotos[:10]
m["localStorage"] = t.count("localStorage")
m["tabindex"] = t.count("tabindex")
m["aria-* (apariciones)"] = t.count("aria-")
m["role="] = len(re.findall(r"\brole=", t))
m[":focus-visible"] = t.count(":focus-visible")
m[":hover"] = t.count(":hover")
m["meta description"] = len(re.findall(r'<meta\s+name="description"', t, re.I))
m["Open Graph"] = len(re.findall(r'property="og:', t, re.I))
m["@import"] = t.count("@import")
m["@media print"] = len(re.findall(r"@media\s+print", t))
m["filter: invert"] = len(re.findall(r"filter\s*:\s*invert", t))
m["prefers-color-scheme"] = t.count("prefers-color-scheme")
m['data-nivel="profundidad"'] = len(re.findall(r'data-nivel="profundidad"', t))
m['data-nivel="fundamento"'] = len(re.findall(r'data-nivel="fundamento"', t))
m["menciones 'caduc'"] = len(re.findall(r"caduc", t, re.I))
m["menciones 'propuesta del autor'"] = len(re.findall(r"propuesta del autor", t, re.I))

# globales invocadas desde onclick
oc = set(re.findall(r"\sonclick=\"\s*([A-Za-z_$][\w$]*)\s*\(", t))
m["funciones globales en onclick"] = len(oc)
m["funciones globales (lista)"] = sorted(oc)

# bloques de texto largos
def wc(s): return len(re.findall(r"\S+", H.unescape(re.sub(r"<[^>]+>", " ", s))))
ps = [wc(p) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", body, re.S | re.I)]
m["<p> más largo (palabras)"] = max(ps) if ps else 0

# tamaño de cada <style> y <script> (para F2)
m["tamaños <style>"] = [len(s) for s in styles]
m["tamaños <script>"] = [len(b) for _, b in scripts]

if "--json" in sys.argv:
    print(json.dumps(m, ensure_ascii=False, indent=1))
else:
    for k, v in m.items():
        if isinstance(v, list) and len(v) > 12:
            v = f"[{len(v)} items] " + str(v[:8])[:-1] + ", ...]"
        print(f"{k:42} {v}")
