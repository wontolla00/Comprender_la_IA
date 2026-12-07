"""F5 parte 2 · tema precios-costes (una sola vez). Al volátil: 15.4b y 15.4c (git mv), A.2 (tabla de precios), A.3 hasta antes de su «Resultado de este apéndice»,
D.1 sin el separador final, y la caja «Contenido de alta caducidad» del Cap. 15 (literal). Núcleo: un párrafo de enlace en cada hueco y un aviso nuevo, sin fecha de verificación,
en el Cap. 15. Bytes movidos; solo se añaden ids (a2-precios, a3-latencia), data-vida, sellos y enlaces."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/precios-costes"; d.mkdir(parents=True, exist_ok=True)
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
def wr(p, s): pathlib.Path(p).write_bytes(s.encode("utf-8"))
def marcar(s, nuevo_id=None):
    mh = re.search(r'<h2( id="([^"]+)")?([^>]*)>(.*?)</h2>', s); assert mh and not s[:mh.start()].strip().replace("<!--", "").count("<"), s[:80]
    i = mh.group(2) or nuevo_id; assert i
    sello = "" if "version-badge" in mh.group(4) else " " + SELLO
    return s[:mh.start()] + '<h2 id="%s" data-vida="volatil"%s>%s%s</h2>' % (i, mh.group(3), mh.group(4), sello) + s[mh.end():]
def stub(id_, num, txt): return '<p class="vida-enlace"><em>Material volátil: <a href="#%s">§%s (%s)</a>, en volatil/precios-costes.</em></p>\n' % (id_, num, txt)
orden = []
# 0 · caja del Cap. 15, literal; aviso nuevo en su lugar
p = "0325_html_mlops-para-sistemas-rag.html"; s = rd(p)
m = re.search(r'<div style="background:rgba\(251,191,36,\.08\).*?\n</div>\n', s, re.S); assert m and "Contenido de alta caducidad" in m.group(0) and m.group(0).count("<div") == 1
wr(d / "00_caja-alta-caducidad-cap15.html", m.group(0)); orden.append("00_caja-alta-caducidad-cap15.html")
aviso = ('<div class="aviso-ejemplos" style="background:rgba(251,191,36,.08);border:1px solid rgba(251,191,36,.35);border-radius:8px;padding:10px 16px;margin:16px 0 24px;font-size:.78rem;display:flex;align-items:center;gap:10px;">\n'
 '<span style="font-size:1rem;">⚡</span>\n'
 '<span><strong>El MLOps para RAG evoluciona rápidamente.</strong> Comprueba el <a href="https://github.com/wontolla00/Comprender_la_IA/blob/main/CHANGELOG.md" style="color:inherit;text-decoration:underline;">changelog del manual</a> antes de usar en producción. Lo que más caduca de este capítulo (prompt caching y prefix caching, 15.4b y 15.4c) está en <a href="#s154b" style="color:inherit;text-decoration:underline;">volatil/precios-costes</a>, junto con el aviso de caducidad que tenía este capítulo.</span>\n</div>\n')
wr(frag / p, s.replace(m.group(0), aviso, 1))
# 1 · 15.4b y 15.4c enteras
for n, i, num, txt in (("0336_html_s154b.html", "s154b", "15.4b", "optimización de costes: prompt caching"), ("0337_html_s154c.html", "s154c", "15.4c", "prefix caching")):
    s = rd(n); subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); wr(d / n, marcar(s)); wr(frag / n, stub(i, num, txt)); orden.append(n)
# 2 · A.2 entera
n = "0422_html_a-2-tabla-de-precios-de-lista-2026-consu.html"; s = rd(n); subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz)
wr(d / n, marcar(s, "a2-precios")); wr(frag / n, stub("a2-precios", "A.2", "tabla de precios de lista")); orden.append(n)
# 3 · A.3: hasta antes de «Resultado de este apéndice»
n = "0424_html_a-3-latencia-la-otra-dimension-de-la-via.html"; s = rd(n); k = s.index('<div class="resultado-final">')
wr(d / "0424_a3-latencia.html", marcar(s[:k], "a3-latencia")); wr(frag / n, stub("a3-latencia", "A.3", "latencia: la otra dimensión de la viabilidad") + s[k:]); orden.append("0424_a3-latencia.html")
# 4 · D.1 sin el <hr> final
n = "0458_html_apd-reasoning.html"; s = rd(n); assert s.rstrip().endswith('<hr class="sep"/>'); k = s.rindex('<hr class="sep"/>')
subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); wr(d / n, marcar(s[:k])); wr(frag / n, stub("apd-reasoning", "D.1", "facturación de razonamiento") + s[k:]); orden.append(n)
(d / "orden.txt").write_text("\n".join(orden) + "\n", encoding="utf-8", newline="")
json.dump({"tema": "precios-costes", "titulo": "Precios, costes y latencia: caching, tablas de precios y facturación de razonamiento", "revision": "pendiente",
           "publico": "Arquitectos, ingenieros de producción, responsables de coste", "prerrequisito": "Apéndice A (A.1) y Cap. 15 (15.4)",
           "descripcion": "Lo que se paga y cambia cada pocos meses: descuentos de prompt y prefix caching, la tabla de precios de lista, los tiempos de latencia por categoría y la facturación de los tokens de razonamiento. La fórmula del coste mensual (A.1) y el coste de arquitecturas avanzadas (A.2b) siguen en el cuerpo del manual."},
          open(d / "tema.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dj = raiz / "src/duraciones.json"; D = json.load(open(dj, encoding="utf-8")); D["fragmentos"]["00_caja-alta-caducidad-cap15.html"] = ["cap15", 0]
json.dump(D, open(dj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("página con", len(orden), "piezas")
