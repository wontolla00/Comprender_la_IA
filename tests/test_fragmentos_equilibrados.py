"""F5 · estructura de los fragmentos movidos a volatil/ y de las páginas volátiles construidas. Dos comprobaciones:
 1. Contar <div> y <details> (rápido), y
 2. Parsear con una pila: cada etiqueta de cierre debe corresponder a la de arriba de la pila (salvo las de cierre opcional: p, li, td…) y la pila debe quedar vacía al final.
    Contar no detecta una anidación mal cerrada (<div><span></div></span>); la pila sí.
Un <div> sin cerrar en un fragmento movido engulliría lo que venga después en la página volátil y dejaría un </div> suelto en el núcleo (v189 tenía uno: 13.14, ya arreglado).
Con --informe escribe manual/informes/f5-fragmentos-desequilibrados.md: fragmentos del núcleo de v189 desequilibrados, en «cabecera de capítulo» (abren o cierran el <div> de la cabecera, por diseño)
y «otros» (defectos latentes del mismo tipo que 13.14; fase editorial)."""
import re, sys, pathlib, subprocess, tempfile
from html.parser import HTMLParser
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "manual" / "src"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr", "path", "circle", "rect", "line", "polyline", "polygon", "stop", "ellipse", "use"}
OPC = {"p", "li", "dt", "dd", "tr", "td", "th", "thead", "tbody", "tfoot", "option", "colgroup", "caption", "optgroup", "rp", "rt"}
class Pila(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.pila = []; s.err = []
    def handle_starttag(s, t, a):
        if t not in VOID: s.pila.append((t, s.getpos()[0]))
    def handle_startendtag(s, t, a): pass
    def handle_endtag(s, t):
        if t in VOID: return
        if s.pila and s.pila[-1][0] == t: s.pila.pop(); return
        i = max((k for k, (x, _) in enumerate(s.pila) if x == t), default=None)
        if i is None: s.err.append("cierre sin apertura </%s> (línea %d)" % (t, s.getpos()[0])); return
        for x, ln in s.pila[i + 1:]:
            if x not in OPC: s.err.append("<%s> (línea %d) sin cerrar antes de </%s> (línea %d)" % (x, ln, t, s.getpos()[0]))
        del s.pila[i:]
def revisar(texto):
    p = Pila(); p.feed(texto); p.close(); e = list(p.err)
    for x, ln in p.pila:
        if x not in OPC and x not in ("html", "body", "head"): e.append("<%s> (línea %d) sin cerrar al final" % (x, ln))
    return e
class Cajas(HTMLParser):
    """Cuenta las etiquetas que quedan dentro de cada <div class="resultado-final">: el recuadro del final de capítulo es corto (un h3 y un párrafo); si engulle secciones enteras es el fallo de 13.14."""
    def __init__(s): super().__init__(); s.p = []; s.c = []
    def handle_starttag(s, t, a):
        if t in VOID: return
        for e in s.c:
            if e["d"] is not None: e["n"] += 1
        cls = dict(a).get("class") or ""
        s.p.append(t)
        if t == "div" and "resultado-final" in cls.split(): s.c.append({"d": len(s.p), "n": 0, "ln": s.getpos()[0]})
    def handle_endtag(s, t):
        if t in VOID or t not in s.p: return
        while s.p and s.p[-1] != t: s.p.pop()
        for e in s.c:
            if e["d"] == len(s.p): e["d"] = None
        s.p.pop()
MAX_RECUADRO = 40
def recuadros_grandes(texto):
    c = Cajas(); c.feed(texto); c.close(); return [(e["ln"], e["n"]) for e in c.c if e["n"] > MAX_RECUADRO]
def bal(t):
    t = re.sub(r"<(script|style|pre)\b.*?</\1>", "", t, flags=re.S); t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    return len(re.findall(r"<div\b", t)) - len(re.findall(r"</div>", t)), len(re.findall(r"<details\b", t)) - len(re.findall(r"</details>", t))
mal = 0
for f in sorted((src / "volatil").rglob("*.html")):
    b = bal(f.read_text("utf-8"))
    if b != (0, 0): print("DESEQUILIBRADO en volatil:", f.relative_to(src), b); mal += 1  # la pila se aplica a la página entera (un fragmento puede abrir lo que cierra el siguiente)
# páginas volátiles construidas (se construye aparte, en un directorio temporal)
with tempfile.TemporaryDirectory() as d:
    r = subprocess.run([sys.executable, "-I", str(raiz / "manual" / "build.py"), str(pathlib.Path(d) / "index.html")], capture_output=True, text=True)
    if r.returncode: print("build falló:", r.stdout[-300:], r.stderr[-300:]); mal += 1
    for f in sorted((pathlib.Path(d) / "volatil").glob("*.html")):
        e = revisar(f.read_text("utf-8"))
        if e: print("PÁGINA volátil con anidación mal cerrada:", f.name, e[:3]); mal += 1
    for f in [pathlib.Path(d) / "index.html"] + sorted((pathlib.Path(d) / "volatil").glob("*.html")):
        g = recuadros_grandes(f.read_text("utf-8"))
        if g: print("RECUADRO resultado-final que engulle contenido (línea, etiquetas):", f.name, g); mal += 1
if "--informe" in sys.argv or "--lista" in sys.argv:
    # Se recorre el núcleo en el orden de orden.txt con un balance acumulado de <div>/<details>.
    # cabecera: el fragmento abre el <div class="chapter-header"> (o empieza por <h2 class="h1"> y lo cierra): por diseño.
    # frontera: desequilibrio que el balance acumulado compensa en los siguientes fragmentos (contenedor o widget partido en el límite de fragmento): no es defecto de marcado.
    # otros: el balance acumulado no vuelve al nivel anterior (defecto latente, como el de 13.14).
    nombres = [l.split("#")[0].strip() for l in (src / "orden.txt").read_text("utf-8").splitlines()]
    nombres = [n for n in nombres if n and (src / "frag" / pathlib.Path(n).name).exists()]
    cab, fron, otros = [], [], []
    acum = (0, 0); base = None; grupo = []
    for n in nombres:
        f = src / "frag" / pathlib.Path(n).name; t = f.read_text("utf-8"); b = bal(t)
        if b == (0, 0) and not grupo: continue
        if not grupo: base = acum
        grupo.append((f.name, b, t)); acum = (acum[0] + b[0], acum[1] + b[1])
        if acum == base:
            es_cab = any(re.search(r'<div class="chapter-header', g[2]) or re.match(r'\s*(<!--.*?-->\s*)*<h2 class="h1"', g[2], re.S) for g in grupo)
            (cab if es_cab else fron).extend((g[0], g[1]) for g in grupo if g[1] != (0, 0)); grupo = []
    otros.extend((g[0], g[1]) for g in grupo)
    print("núcleo de v189 con desequilibrio por fragmento: cabecera de capítulo %d | partido en la frontera (compensa) %d | otros (no compensa) %d" % (len(cab), len(fron), len(otros)))
    if "--informe" in sys.argv:
        L = ["# Fragmentos del núcleo con `<div>`/`<details>` desequilibrados (v189)", "",
             "Generado por `tests/test_fragmentos_equilibrados.py --informe`. Un fragmento desequilibrado no es un error por sí mismo; lo es si el desequilibrio no se compensa más adelante. Se recorre el núcleo en el orden de `orden.txt` con un balance acumulado y cada grupo de fragmentos que vuelve al nivel de partida se clasifica:", "",
             "- **Cabecera de capítulo**: el grupo abre el `<div class=\"chapter-header\">` y lo cierra el `<h2 class=\"h1\">` (por diseño).",
             "- **Partido en la frontera**: un contenedor, caja o widget que abre en un fragmento y cierra en el siguiente. Balanceado en conjunto; solo hay que mover los dos fragmentos juntos.",
             "- **Otros (a revisar en la fase editorial)**: el balance no vuelve al nivel de partida. Son defectos latentes del mismo tipo que 13.14. **No se han revisado uno a uno.**", "",
             "El test impide que un fragmento desequilibrado se mueva al volátil sin revisión.", "",
             "## Cabecera de capítulo: %d" % len(cab), ""] + ["- `%s` %s" % x for x in cab] + ["", "## Partido en la frontera: %d" % len(fron), ""] + ["- `%s` %s" % x for x in fron] + ["", "## Otros: %d" % len(otros), ""] + (["- `%s` %s" % x for x in otros] or ["_ninguno_"])
        (raiz / "manual/informes/f5-fragmentos-desequilibrados.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("fragmentos/páginas volátiles con problemas:", mal); sys.exit(1 if mal else 0)
