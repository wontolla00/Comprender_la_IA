"""F5 · las cifras de tiempo las calcula el build: sin placeholders sin resolver; Módulo 3 (cabecera, TOC, mapa) y meta del Cap. 16 coinciden con build/cifras.json;
el método original se reproduce (Caps. 0–4 = 280 min, CHANGELOG v137); la etiqueta «Alta caducidad» del TOC sigue a los sellos."""
import re, json, subprocess, sys, pathlib
raiz = pathlib.Path(__file__).resolve().parents[1]; b = raiz / "build"
r = subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(b / "index.html")], capture_output=True, text=True)
if r.returncode: print(r.stdout, r.stderr); sys.exit(1)
idx = (b / "index.html").read_text("utf-8"); c = json.loads((b / "cifras.json").read_text("utf-8")); err = []
if re.search(r"\{\{(MIN_NUCLEO_\w+|H_M\d_\w+)\}\}", idx): err.append("placeholders de cifras sin resolver")
def fh(m): h = round(m / 30) / 2; return str(int(h)) if h == int(h) else ("%.1f" % h).replace(".", ",")
m3 = c["modulos"]["3"]; esperado = "~%s h completo · ~%s h núcleo" % (fh(m3["completo"]), fh(m3["nucleo"]))
if idx.count(esperado) < 3: err.append("la cifra del Módulo 3 (%s) no aparece en cabecera, TOC y mapa (%d veces)" % (esperado, idx.count(esperado)))
if "~%s h en modo núcleo" % fh(m3["modo_nucleo"]) not in idx: err.append("falta la cifra de modo núcleo en la cabecera del Módulo 3")
n16 = str(max(1, round(c["capitulos"]["cap16"]["nucleo"])))
if idx.count("≈ %s min" % n16) < 2: err.append("meta/TOC del Cap. 16 no llevan los %s min calculados" % n16)
dd = json.loads((raiz / "manual/src/duraciones.json").read_text("utf-8")); esp1 = sum(max(dd["capitulos"][k]["min"], dd["capitulos"][k]["palabras_v189"] / dd["ritmo_ppm"]) for k in dd["modulos"]["1"])
if abs(c["modulos"]["1"]["completo"] - esp1) > 0.01: err.append("v191: Caps. 0–4 deberían sumar max(declarado, palabras/ritmo) = %.1f min" % esp1)
for k, v in dd["capitulos"].items():
    if "min" in v and c["capitulos"][k]["completo"] + 0.01 < v["palabras_v189"] / dd["ritmo_ppm"]: err.append("%s: dura menos de lo que permiten sus palabras" % k)
import glob
if re.search(r"~\d+(?:,\d)? h(?: de lectura|\))|\d–\d meses", "".join(open(f, encoding="utf-8").read() for f in glob.glob(str(raiz / "manual/src/frag/0003_*")) + glob.glob(str(raiz / "manual/src/frag/0009_*")))): err.append("queda una ruta de lectura con horas tecleadas en el fragmento 0003 o 0009")
if re.search(r"⏱ (?!20 minutos)\d+ minutos", idx): err.append("queda un «⏱ N minutos» tecleado en una cabecera de capítulo")
for viejo in ("~6 horas", "~7 horas", "~7 h ·"):
    if viejo in idx[idx.index("Cuando el sistema importa de verdad"):][:3000] if "Cuando el sistema importa de verdad" in idx else False: err.append("queda una cifra tecleada del Módulo 3: " + viejo)
# etiqueta de caducidad del TOC
toc = idx[idx.index('class="toc-item"'):]
m = re.search(r'<a href="#cap16">.*?</div>', toc, re.S)
if m and "Alta caducidad" in m.group(0): err.append("el TOC del Cap. 16 todavía muestra «Alta caducidad»")
pend = set(json.loads((raiz / "manual/src/caducidad-pendiente.json").read_text("utf-8"))["conservar"])
for i in re.findall(r'<div class="toc-item"[^>]*><a href="#((?:cap\d+[bc]?|apendice-[\w-]+))">', toc):
    reg = re.search(r'<div class="chapter-header[^>]*id="%s".*?(?=<div class="chapter-header|\Z)' % i, idx, re.S)
    if not reg: continue
    tiene = bool(re.search(r"caduca r[aá]pido", re.sub(r'<p class="vida-enlace">.*?</p>', "", reg.group(0), flags=re.S)))  # las remisiones no son sellos
    item = re.search(r'<a href="#%s">.*?(?=</div>)' % i, toc, re.S).group(0)
    hay = "Alta caducidad" in item
    if tiene != hay and not (hay and i in pend): err.append("etiqueta de caducidad desincronizada en #%s (sello: %s, etiqueta: %s)" % (i, tiene, hay))
print("OK" if not err else "\n".join(err)); sys.exit(1 if err else 0)
