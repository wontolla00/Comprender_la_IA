"""Densidad por capítulo (indicadores de proxy, no un veredicto): python3 -I tests/densidad.py [index.html] [--md salida.md]
Segmenta por chapter-header (cap0…cap22). Mide solo prosa (sin <pre>, <script>, <style>, <table>); las tablas y el código se cuentan aparte."""
import re, sys, html, json, pathlib, collections, statistics as st
raiz = pathlib.Path(__file__).resolve().parents[1]
args = [a for a in sys.argv[1:] if not a.startswith("--")]
f = pathlib.Path(args[0]) if args else raiz / "index.html"
t = f.read_text("utf-8"); t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S)
hs = [(m.start(), m.group(1)) for m in re.finditer(r'<div class="chapter-header[^>]*id="(cap\d+[bc]?)"', t)]
fin = re.search(r'<div class="chapter-header[^>]*id="apendice-', t); fin = fin.start() if fin else len(t)
def silabas(w):   # aproximación para español: grupos vocálicos (diptongos cuentan 1)
    return max(1, len(re.findall(r"[aeiouáéíóúü]+", w.lower())))
def txt(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
vistos = set(); filas = []
def candidatos(seg):   # términos técnicos candidatos: SIGLAS, CamelCase, con dígitos/guion bajo, y lo que va en <strong>/<code>
    base = txt(seg)
    c = set(re.findall(r"\b[A-Z]{2,}[a-z]*\d*\b", base)) | set(re.findall(r"\b[A-Za-z]+[A-Z][a-z]+[A-Za-z]*\b", base)) | set(re.findall(r"\b\w*[_\d]\w*\b", base))
    c |= {txt(x).lower() for x in re.findall(r"<(?:strong|code)>(.*?)</(?:strong|code)>", seg, re.S) if 2 < len(txt(x)) < 30}
    return {x for x in c if not x.isdigit() and not re.fullmatch(r"\d+[\d.,%]*", x)}
for k, (pos, cid) in enumerate(hs):
    seg = t[pos: hs[k + 1][0] if k + 1 < len(hs) else fin]
    pre = len(re.findall(r"<pre\b", seg)); tablas = len(re.findall(r"<table\b", seg)); svg = len(re.findall(r"<svg\b", seg))
    widgets = len(re.findall(r'onclick="', seg))
    prosa = re.sub(r"<(pre|table)\b.*?</\1>", " ", seg, flags=re.S)
    parrafos = [txt(p) for p in re.findall(r"<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>", prosa, re.S)]; parrafos = [p for p in parrafos if len(p.split()) >= 5]
    palabras = [w for p in parrafos for w in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", p)]
    frases = [fr for p in parrafos for fr in re.split(r"(?<=[.!?:;])\s+", p) if len(fr.split()) >= 3]
    nw = len(palabras) or 1; lf = [len(fr.split()) for fr in frases]; lp = [len(p.split()) for p in parrafos]
    sil = sum(silabas(w) for w in palabras)
    inflesz = 206.835 - 62.3 * sil / nw - nw / max(1, len(frases))
    h2 = len(re.findall(r"<h2\b", seg)); h3 = len(re.findall(r"<h3\b", seg))
    secs = re.split(r"<h2\b", seg)[1:]; ps = [len(txt(s).split()) for s in secs]
    cand = candidatos(prosa); nuevos = cand - vistos; vistos |= cand
    ej = len(re.findall(r"\b(?:Por ejemplo|Ejemplo|Caso \d|Caso:)", txt(prosa)))
    andamios = len(re.findall(r"(?:Resumen|Idea clave|En una frase|Qué (?:aprenderás|vas a)|Checkpoint|Resultado de este capítulo|Si solo|Antes de seguir|Recuerda)", txt(seg)))
    total = len(re.findall(r"\S+", txt(seg)))
    filas.append(dict(cap=cid, total=total, palabras=nw, frase_media=round(st.mean(lf), 1) if lf else 0, frases_largas=round(100 * sum(1 for x in lf if x > 30) / max(1, len(lf))),
        parrafo_medio=round(st.mean(lp)) if lp else 0, parrafos_largos=sum(1 for x in lp if x > 120), inflesz=round(inflesz),
        terminos_nuevos=len(nuevos), nuevos_x1000=round(1000 * len(nuevos) / nw, 1), secciones=h2, h3=h3, pal_por_h2=round(st.median(ps)) if ps else 0, h2_largas=sum(1 for x in ps if x > 2500),
        codigo=pre, tablas=tablas, figuras=svg, interactivos=widgets, ejemplos_x1000=round(1000 * ej / nw, 1), andamios=andamios))
VARS = ["frase_media", "frases_largas", "parrafo_medio", "inflesz_inv", "nuevos_x1000", "pal_por_h2", "largos_x1000"]
for r in filas: r["inflesz_inv"] = 100 - r["inflesz"]; r["largos_x1000"] = round(1000 * r["parrafos_largos"] / r["palabras"], 1)
for v in VARS:
    xs = [r[v] for r in filas]; m, d = st.mean(xs), st.pstdev(xs) or 1
    for r in filas: r.setdefault("z", {})[v] = (r[v] - m) / d
for r in filas: r["indice"] = round(sum(r["z"].values()) / len(VARS), 2)
filas.sort(key=lambda r: int(r["cap"][3:]))
for k, r in enumerate(filas): r["salto"] = round(r["indice"] - filas[k - 1]["indice"], 2) if k else 0
cab = ["cap", "total", "palabras", "frase_media", "frases_largas", "parrafo_medio", "parrafos_largos", "inflesz", "nuevos_x1000", "pal_por_h2", "h2_largas", "codigo", "tablas", "figuras", "interactivos", "ejemplos_x1000", "andamios", "indice", "salto"]
json.dump([{k: v for k, v in r.items() if k != "z"} for r in filas], open(raiz / "build" / "densidad.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1) if (raiz / "build").exists() else None
print(" | ".join(cab)); [print(" | ".join(str(r[c]) for c in cab)) for r in filas]
