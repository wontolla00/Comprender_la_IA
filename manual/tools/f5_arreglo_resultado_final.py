"""F5 · ARREGLO de marcado de v189 (no es una partición; el resultado ya no es byte a byte v189). El <div class="resultado-final"> del «Resultado de este capítulo» del Cap. 13
estaba abierto en 13.14.6 (fragmento 0311) y se cerraba tras el párrafo del resultado (fragmento 0313): 13.14.6, 13.15 y 13.16 quedaban dentro del recuadro. Se traslada la etiqueta
de apertura, sin tocar ningún texto ni ningún </div>: se quita de 0311 y se pone justo antes de «<h3>✅ Resultado de este capítulo</h3>» en 0313. Idempotente."""
import pathlib
frag = pathlib.Path(__file__).resolve().parents[1] / "src/frag"
A = '<!-- ═══ FIN SECCIÓN 13.14 ═══ -->\n<div class="resultado-final">\n<h3 id="s13146">'
B = '<!-- ═══ FIN SECCIÓN 13.14 ═══ -->\n<h3 id="s13146">'
p = frag / "0311_html_s1314.html"; s = p.read_bytes().decode("utf-8")
if A in s:
    assert s.count(A) == 1; p.write_bytes(s.replace(A, B, 1).encode("utf-8")); print("0311: apertura quitada")
q = frag / "0313_html_s1316.html"; t = q.read_bytes().decode("utf-8")
X = "</div>\n<h3>✅ Resultado de este capítulo</h3>"
if X in t:
    assert t.count(X) == 1; q.write_bytes(t.replace(X, '</div>\n<div class="resultado-final">\n<h3>✅ Resultado de este capítulo</h3>', 1).encode("utf-8")); print("0313: apertura puesta")
