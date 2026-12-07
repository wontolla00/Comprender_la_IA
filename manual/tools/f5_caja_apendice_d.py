"""F5 · caja del Apéndice D («Naturaleza de este apéndice»): se copia literal a las dos páginas volátiles (D.1 en precios-costes, D.2 en herramientas),
se quita del núcleo y se pone un aviso nuevo y breve (sin fecha de verificación) para D.3. Se ejecuta una sola vez."""
import re, pathlib
src = pathlib.Path(__file__).resolve().parents[1] / "src"
f = src / "frag" / "0457_html_junio-2026-lo-que-cambio-mientras-imprim.html"
t = f.read_text("utf-8")
m = re.search(r'<div style="background:linear-gradient\(135deg,rgba\(245,158,11,\.12\).*?</p>\n</div>\n', t, re.S)
assert m and t.count("Naturaleza de este apéndice") == 1
caja = m.group(0)
for tema, antes in (("precios-costes", "0458_html_apd-reasoning.html"), ("herramientas", "0459_html_apd-agentid.html")):
    d = src / "volatil" / tema
    (d / "00_caja-alta-caducidad-apd.html").write_text(caja, "utf-8")
    o = d / "orden.txt"; L = o.read_text("utf-8").splitlines()
    L.insert(L.index(antes), "00_caja-alta-caducidad-apd.html"); o.write_text("\n".join(L) + "\n", "utf-8")
link = 'style="color:inherit;text-decoration:underline;"'
aviso = ('<div class="aviso-ejemplos" style="background:rgba(251,191,36,.08);border:1px solid rgba(251,191,36,.35);border-radius:8px;padding:10px 16px;margin:16px 0 24px;font-size:.78rem;display:flex;align-items:center;gap:10px;">\n'
 '<span style="font-size:1rem;">⚡</span>\n'
 '<span><strong>Este apéndice se ha dividido.</strong> D.1 (<a href="#apd-reasoning" %s>facturación de razonamiento</a>) está en <a href="#apd-reasoning" %s>volatil/precios-costes</a> y D.2 (<a href="#apd-agentid" %s>identidad de agente</a>), en <a href="#apd-agentid" %s>volatil/herramientas</a>, donde llevan el aviso de caducidad que tenía el apéndice. D.3 es un patrón de diseño; las fechas que cita («auditorías Q3 2026», «antes de diciembre 2026») son las de la redacción de v189 y no se han revisado.</span>\n'
 '</div>\n') % (link, link, link, link)
t = t.replace(caja, aviso)
n = t.count('<span>⚠️ Alta caducidad — revisar enero 2027</span>'); assert n == 1
t = t.replace('<span>⚠️ Alta caducidad — revisar enero 2027</span>', "")
f.write_text(t, "utf-8")
print("ok")
