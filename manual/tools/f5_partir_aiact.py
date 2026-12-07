"""F5 parte 2 · tema ai-act (una sola vez). Mueve a manual/src/volatil/ai-act/ las unidades 16.1–16.7, 21.11 y R.4 enteras,
el calendario de §4.5 y el cuerpo de la cabecera del Cap. 16. El esqueleto de la cabecera (título, subtítulo, meta) y la
introducción corta de §4.5 se quedan en el núcleo. Solo se añaden ids, data-vida, sellos y enlaces."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/ai-act"; d.mkdir(parents=True, exist_ok=True)
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
orden = [l for l in (raiz / "src/orden.txt").read_text("utf-8").splitlines() if l.strip()]
lista = []
# 1 · §4.5: núcleo = introducción; volátil = calendario
t = rd("0088_html_s45.html"); i = t.index("<h3>Actualización (agosto 2026)")
nuc, cal = t[:i], t[i:]
a = "ver la actualización al final de esta sección"; assert a in nuc
nuc = nuc.replace(a, 'ver <a href="#s45-calendario">la actualización del calendario</a>')
nuc += '<p class="vida-enlace"><em>Calendario vigente del AI Act y cambios del Digital Omnibus: <a href="#s45-calendario">volatil/ai-act</a>.</em></p>\n'
(frag / "0088_html_s45.html").write_bytes(nuc.encode("utf-8"))
m = re.match(r"<h3>(.*?)</h3>\n", cal); assert m
cal = ('<h2 id="s45-calendario" data-vida="volatil">4.5 (continuación) Calendario del AI Act: lo que cambió con el Digital Omnibus <span class="version-badge caducidad-alta">2026-08 · caduca rápido</span></h2>\n'
       '<p><a href="#s45">← volver a §4.5</a></p>\n' + cal)
(d / "00_s45_calendario.html").write_text(cal, encoding="utf-8", newline=""); lista.append("00_s45_calendario.html")
# 2 · cabecera del Cap. 16: se queda el esqueleto (4 líneas hasta el cierre del div) y el resto pasa
t = rd("0340_html_ai-act-en-la-practica.html"); L = t.split("\n")
assert L[3] == "</div>" and L[4].startswith('<div style="background:rgba(251,191,36'), "cabecera inesperada"
esq = "\n".join(L[:4]) + '\n<p class="vida-enlace"><em>El contenido regulatorio de este capítulo (clasificador, roles, alto riesgo, GPAI, plan de acción) vive en <a href="#s161">volatil/ai-act</a>, porque caduca más rápido que el resto del manual.</em></p>\n'
(frag / "0340_html_ai-act-en-la-practica.html").write_bytes(esq.encode("utf-8"))
intro = '<h2 id="cap16-intro" data-vida="volatil">Cap. 16 · Introducción: AI Act en la práctica ' + SELLO + '</h2>\n<p><a href="#cap16">← volver al Cap. 16</a></p>\n' + "\n".join(L[4:])
(d / "01_cap16_intro.html").write_text(intro, encoding="utf-8", newline=""); lista.append("01_cap16_intro.html")
# 3 · fragmentos enteros (git mv) y marcado de sus h2
enteros = ["0341_html_s161.html", "0342_css25.css.html", "0343_html_cabecera.html", "0344_js45.js.html", "0345_html_cabecera.html", "0346_html_s162.html", "0347_html_s163.html", "0348_html_s164.html",
           "0349_html_s165.html", "0350_html_s166.html", "0351_html_s166b.html", "0352_html_s167.html", "0401_html_s2111.html", "0437_html_r-m4.html"]
for n in enteros:
    subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); lista.append(n)
    p = d / n; s = p.read_text("utf-8")
    mh = re.match(r'<h2 id="([^"]+)"([^>]*)>(.*?)</h2>', s)
    if mh:
        sello = "" if "version-badge" in mh.group(3) else " " + SELLO
        s = '<h2 id="%s" data-vida="volatil"%s>%s%s</h2>' % (mh.group(1), mh.group(2), mh.group(3), sello) + s[mh.end():]
        p.write_text(s, encoding="utf-8", newline="")
# 4 · orden del núcleo y orden/tema de la página
mov = set(enteros)
(raiz / "src/orden.txt").write_text("\n".join(l for l in orden if l not in mov) + "\n", encoding="utf-8", newline="")
# orden de lectura: calendario 4.5, intro cap. 16, 16.1…16.7, 21.11, R.4
(d / "orden.txt").write_text("\n".join(lista) + "\n", encoding="utf-8", newline="")
json.dump({"tema": "ai-act", "titulo": "AI Act y regulación: obligaciones, plazos y casos", "revision": "pendiente",
           "descripcion": "Lo que cambia con la regulación europea y se actualiza con ella: calendario, roles, alto riesgo, modelos de propósito general, ecosistema regulatorio global, métricas de riesgo y la relación con el RGPD. La técnica estable (detección de proxies, trazabilidad) sigue en el cuerpo del manual."},
          open(d / "tema.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("movidos", len(enteros), "fragmentos; página con", len(lista))
