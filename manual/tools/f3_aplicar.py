"""F3 (una sola vez, reversible con git): cambios mínimos de consistencia y accesibilidad, todos del §7 del encargo.
Uso: python -I manual/tools/f3_aplicar.py manual/src"""
import re, sys, json, pathlib
src = pathlib.Path(sys.argv[1]); fr = src / "frag"
rep = {"fechas": 0, "glosario": 0, "th": 0, "boton": 0, "h1": 0, "meta": 0}
def leer(p): return p.read_bytes().decode("utf-8")
def escribir(p, t): p.write_bytes(t.encode("utf-8"))
(src / "edicion.json").write_text(json.dumps({"version": "v189", "mes": "diciembre 2026", "mes_corto": "dic 2026"}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
archivos = sorted(p for p in fr.glob("*.html") if not re.search(r"_(css|js)\d\d\.(css|js)\.html$", p.name))
primero_h1 = True
for p in archivos:
    t = o = leer(p)
    # 1 fecha única y versión
    if "<title>Comprender la IA — Edición 2026 · rev. octubre 2026 · v189</title>" in t:
        t = t.replace("<title>Comprender la IA — Edición 2026 · rev. octubre 2026 · v189</title>",
                      "<title>Comprender la IA — Edición 2026 · rev. {{EDICION_MES}} · {{VERSION}}</title>"); rep["fechas"] += 1
        # 6 metadatos (después del meta viewport)
        vp = '<meta content="width=device-width, initial-scale=1.0" name="viewport"/>\n'
        assert vp in t
        desc = "Manual de formación técnica y conceptual sobre la arquitectura, los límites y la gobernanza de los sistemas generativos y agénticos. Edición 2026."
        meta = (f'<meta name="description" content="{desc}"/>\n<meta property="og:type" content="website"/>\n'
                f'<meta property="og:title" content="Comprender la Inteligencia Artificial — Edición 2026"/>\n'
                f'<meta property="og:description" content="{desc}"/>\n<meta property="og:locale" content="es_ES"/>\n')
        t = t.replace(vp, vp + meta); rep["meta"] += 1
    if "v189 · dic 2026</span>" in t:
        t = t.replace("v189 · dic 2026</span>", "{{VERSION}} · {{EDICION_CORTA}}</span>"); rep["fechas"] += 1
    # 2 nº de términos del glosario
    for viejo in ("· 111 términos ·", '">111 términos del ecosistema'):
        if viejo in t:
            t = t.replace(viejo, viejo.replace("111", "{{N_TERMINOS}}")); rep["glosario"] += 1
    # 4 th scope
    def tr(m):
        fila = m.group(0); fila_td = "<td" in fila
        def th(mm):
            if "scope=" in mm.group(1): return mm.group(0)
            rep["th"] += 1
            return f'<th{mm.group(1)} scope="{"row" if fila_td else "col"}">'
        return re.sub(r"<th\b([^>]*)>", th, fila)
    t = re.sub(r"<tr\b.*?</tr>", tr, t, flags=re.S)
    # 5 botón de tema
    if "<button>🌙</button>" in t:
        t = t.replace("<button>🌙</button>", '<button aria-label="Cambiar entre tema claro y oscuro">🌙</button>'); rep["boton"] += 1
    # 3 h1 → h2.h1 (se conserva solo el primero, el título del manual)
    def h1(m):
        global primero_h1
        if primero_h1: primero_h1 = False; return m.group(0)
        assert "class=" not in m.group(1), p.name
        rep["h1"] += 1
        return f'<h2 class="h1"{m.group(1)}>{m.group(2)}</h2>'
    t = re.sub(r"<h1\b([^>]*)>(.*?)</h1>", h1, t, flags=re.S)
    if t != o: escribir(p, t)
base = src / "css" / "base.css"; c = leer(base)
c += """
/* F3 · los h1 de capítulo pasan a h2.h1 (un único h1 por página) sin cambiar su aspecto.
   :where() mantiene la especificidad de las reglas h1 originales (líneas 102, 233 y 354). */
h2:where(.h1) { font-size: 1.9rem; margin: .67em 0 10px; color: #0f172a; line-height: 1.25; border-bottom: 0; padding-bottom: 0; scroll-margin-top: auto; }
.chapter-header h2:where(.h1) { color: white; font-size: 1.6rem; margin-bottom: 8px; }
.modulo-hero h2:where(.h1) { color: white; font-size: 2rem; margin-bottom: 8px; }
"""
escribir(base, c)
for w in ("ragw72", "hibw72", "entw72"):
    for f in (src / "css" / "widgets").glob(f"*-{w}.css"):
        s = leer(f); s += f"\n#{w} h2.h1{{font-size:1.1rem;color:var(--text);margin:0}}\n"; escribir(f, s)
print(rep)
