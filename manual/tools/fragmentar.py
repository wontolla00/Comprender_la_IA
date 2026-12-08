"""F1: parte index.html en fragmentos verbatim (por bytes) y escribe manual/src/frag/ + manual/src/orden.txt.
Cortes: cada <style>…</style>, cada <script>…</script> y, fuera de ellos, antes de cada línea que empieza por <h1 o <h2
(subiendo a un comentario HTML de una línea que lo precede). Nada se modifica: la concatenación es idéntica.
Uso: python -I manual/tools/fragmentar.py index.html manual/src"""
import re, sys, pathlib, unicodedata
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
t = src.read_bytes().decode("utf-8")
blocks = [(m.start(), m.end(), m.group(1).lower()) for m in re.finditer(r"<(style|script)\b.*?</\1>", t, re.S | re.I)]
cuts = {0}
for s, e, _ in blocks: cuts.update((s, e))
def libre(p): return not any(s < p < e for s, e, _ in blocks)
for m in re.finditer(r"(?<=\n)(?=<h[12]\b)", t):
    p = m.start()
    if not libre(p): continue
    # subir sobre comentarios de una sola línea inmediatamente anteriores
    while True:
        prev = t.rfind("\n", 0, p - 1)
        line = t[prev + 1:p - 1] if prev >= 0 else ""
        if prev >= 0 and re.fullmatch(r"<!--.*-->", line.strip()) and libre(prev + 1): p = prev + 1
        else: break
    cuts.add(p)
cuts = sorted(cuts) + [len(t)]
def slug(s):
    s = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", " ", s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "x"
fdir = dst / "frag"; fdir.mkdir(parents=True, exist_ok=True)
orden = []; cnt = {"style": 0, "script": 0}
bl = {s: k for s, _, k in blocks}
for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
    txt = t[a:b]
    if a in bl: kind = bl[a]; n = cnt[kind]; cnt[kind] += 1; name = f"{i:04d}_{'css' if kind=='style' else 'js'}{n:02d}.{'css' if kind=='style' else 'js'}.html"
    else:
        m = re.search(r'<h[12]\b([^>]*)>(.*?)</h[12]>', txt[:3000], re.S)
        idm = re.search(r'id="([^"]+)"', m.group(1)) if m else None
        name = f"{i:04d}_html_{slug(idm.group(1) if idm else (m.group(2) if m else 'cabecera'))}.html"
    (fdir / name).write_bytes(txt.encode("utf-8")); orden.append(name)
(dst / "orden.txt").write_text("\n".join(orden) + "\n", encoding="utf-8", newline="\n")
print(len(orden), "fragmentos;", cnt)
