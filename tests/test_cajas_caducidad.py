"""F5 · cajas de caducidad de capítulo. Un aviso de capítulo («Contenido de alta caducidad», «Capítulo de alta caducidad», «Alta caducidad —»)
describe lo que se verificó en ese capítulo. Si el capítulo ya tiene contenido movido a volatil/, la caja no puede quedarse en el núcleo
(da una falsa sensación de revisión): debe viajar literal a la página volátil. Falla si queda alguna en un capítulo partido.
Con --lista imprime todas las cajas de capítulo que hay hoy y si su capítulo está partido."""
import re, sys, json, pathlib
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "manual" / "src"
dur = json.load(open(src / "duraciones.json", encoding="utf-8"))["fragmentos"]
partidos = set()
for tema in (src / "volatil").iterdir():
    for f in tema.glob("*.html"):
        if f.name in dur: partidos.add(dur[f.name][0])
PAT = re.compile(r"(?:Contenido|Cap[ií]tulo) de alta caducidad|Alta caducidad —")
mal = 0
for f in sorted((src / "frag").glob("*.html")):
    t = f.read_text("utf-8")
    if not PAT.search(t): continue
    cap = dur.get(f.name, [None])[0]
    est = "PARTIDO" if cap in partidos else "entero"
    if "--lista" in sys.argv: print("%-58s %-6s %s" % (f.name, cap, est))
    if est == "PARTIDO": print("CAJA en capítulo partido:", f.name, cap); mal += 1
print("cajas de capítulo en capítulos partidos:", mal); sys.exit(1 if mal else 0)
