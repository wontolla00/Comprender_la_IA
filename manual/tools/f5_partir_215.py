"""F5 parte 2 · prueba con 21.5: parte el fragmento 0393 en núcleo + volatil/ciberseguridad-casos (una sola vez).
Mueve bytes existentes; solo añade ids, data-vida, sello, enlaces y el recuadro de núcleo decidido por el autor (opción A)."""
import pathlib, re
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag/0393_html_s215.html"
L = frag.read_bytes().decode("utf-8").split("\n")   # L[i] = línea i+1
assert L[20].startswith('<div class="callout concept">') and L[25].startswith('<p style="margin-bottom:0;"><strong>Lección de diseño') and L[28] == '<div class="nota">' and L[34].startswith('<div class="nota" id="s215-aepd-2026-11">'), "estructura inesperada"
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
VOL = "ciberseguridad-casos"; U = "volatil/%s.html" % VOL
# --- núcleo ---
nuc = L[:20]
assert "(ver el matiz tras el Caso 4)" in nuc[17]
nuc[17] = nuc[17].replace("(ver el matiz tras el Caso 4)", '(ver <a href="%s#s215-matiz-2026-10">el matiz sobre la autorreplicación</a>)' % U)
lec = L[25]
m = re.match(r'<p style="margin-bottom:0;"><strong>Lección de diseño:</strong> (.*?) Fuente: (.*?)</p>$', lec); assert m
texto, fuente = m.group(1), m.group(2)
nuc += ['<div class="callout concept">', '<h4>📐 Por qué el clasificador no basta</h4>',
        '<p style="margin-bottom:0;">%s Un caso real, <a href="%s#s215-caso4">EchoLeak (Microsoft 365 Copilot, 2025)</a>, lo muestra con las tres patas completas.</p>' % (texto, U), '</div>', '']
nuc += ['<p class="vida-enlace"><em>Casos y matices de vigencia corta de este apartado (EchoLeak, la inyección que se copia, la guía de la AEPD): <a href="%s#s215-caso4">volatil/%s</a>.</em></p>' % (U, VOL), '']
frag.write_bytes("\n".join(nuc).encode("utf-8"))
# --- volátil ---
d = raiz / "src/volatil" / VOL; d.mkdir(parents=True, exist_ok=True)
volta = L[20:25]
volta[0] = '<div class="callout concept" id="s215-caso4" data-vida="volatil">'
volta[1] = volta[1].replace("</h4>", " " + SELLO + "</h4>")
volta.append('<p style="margin-bottom:0;"><strong>Fuente:</strong> %s <a href="../index.html#s215">← volver a §21.5</a></p>' % fuente)
volta.append("</div>")
(d / "01_s215_caso4.html").write_text("\n".join(volta) + "\n", encoding="utf-8", newline="")
n1 = L[28:33]; n1[0] = '<div class="nota" id="s215-matiz-2026-10" data-vida="volatil">'; n1[1] = n1[1].replace("</strong>", "</strong> " + SELLO, 1)
n1.insert(len(n1) - 1, '<p><a href="../index.html#s215">← volver a §21.5</a></p>')
(d / "02_s215_matiz-2026-10.html").write_text("\n".join(n1) + "\n", encoding="utf-8", newline="")
n2 = L[34:40]; n2[0] = '<div class="nota" id="s215-aepd-2026-11" data-vida="volatil">'; n2[1] = n2[1].replace("</strong>", "</strong> " + SELLO, 1)
n2.insert(len(n2) - 1, '<p><a href="../index.html#s215">← volver a §21.5</a></p>')
(d / "03_s215_aepd-2026-11.html").write_text("\n".join(n2) + "\n", encoding="utf-8", newline="")
(d / "orden.txt").write_text("01_s215_caso4.html\n02_s215_matiz-2026-10.html\n03_s215_aepd-2026-11.html\n", encoding="utf-8", newline="")
print("hecho; núcleo", len(nuc), "líneas")
