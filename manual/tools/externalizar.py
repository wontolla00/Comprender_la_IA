"""F2: saca el contenido de cada <style>/<script> a manual/src/css|js y deja en su fragmento una etiqueta
<link>/<script src> en el MISMO sitio (sin defer/async). Guarda en manual/src/externos.json lo necesario para
reintegrar el inline byte a byte. Uso: python -I manual/tools/externalizar.py manual/src"""
import re, sys, json, pathlib, unicodedata
src = pathlib.Path(sys.argv[1]); orden = (src / "orden.txt").read_text("utf-8").split()
def slug(s): return re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip("-")[:40]
CORE = {50: "progreso-lectura", 51: "volver-al-indice", 52: "registro-labs", 53: "indice-tematico",
        54: "quiz", 55: "abrir-destino", 56: "glosario-buscador", 57: "modo-lectura"}
ext = []
for nom in orden:
    m = re.fullmatch(r"\d{4}_(css|js)(\d\d)\.(css|js)\.html", nom)
    if not m: continue
    tipo, n = m.group(1), int(m.group(2)); p = src / "frag" / nom
    raw = p.read_bytes().decode("utf-8")
    mm = re.fullmatch(r"(<(style|script)\b[^>]*>)(.*)(</\2>)", raw, re.S)
    assert mm, nom
    abre, _, cuerpo, cierra = mm.groups()
    idm = re.search(r'\sid="([^"]+)"', abre); idattr = f' id="{idm.group(1)}"' if idm else ""
    if tipo == "css":
        if n == 0: ruta = "css/base.css"
        elif n == 27: ruta = "css/parche-v146-contraste-widgets-oscuros.css"
        else:
            g = re.search(r"#([A-Za-z][\w-]*)", cuerpo); ruta = f"css/widgets/{n:02d}-{slug(g.group(1)) if g else 'x'}.css"
        stub = f'<link{idattr} rel="stylesheet" href="{ruta}">'
    else:
        if n in CORE: ruta = f"js/core/{n:02d}-{CORE[n]}.js"
        else:
            g = re.search(r"getElementById\(['\"]([\w-]+)", cuerpo); ruta = f"js/widgets/{n:02d}-{slug(g.group(1)) if g else 'widget'}.js"
        stub = f'<script{idattr} src="{ruta}"></script>'
    dest = src / ruta; dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(cuerpo.encode("utf-8")); p.write_bytes(stub.encode("utf-8"))
    ext.append({"fragmento": nom, "abre": abre, "cierra": cierra, "ruta": ruta})
(src / "externos.json").write_text(json.dumps(ext, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(len(ext), "externalizados")
