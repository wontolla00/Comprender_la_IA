"""F5 · caja del Cap. 9 («Capítulo de alta caducidad — Verificar antes de aplicar»). El Cap. 9 se parte (9.5 y 9.7b pasan a volatil/modelos): la caja viaja literal a esa página, la primera
(como las de los Caps. 15 y 22; antes de 9.5 colgaría del <h2> de profundidad de 5.7g y el modo núcleo la ocultaría), y el núcleo recibe un aviso nuevo y breve, sin fecha de verificación (el núcleo no se ha revisado). Se ejecuta una sola vez."""
import re, pathlib, json
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "src"
f = src / "frag" / "0210_html_modelos-de-razonamiento-nativo.html"; t = f.read_bytes().decode("utf-8")
m = re.search(r'<div class="warning">\n<strong>⚡ Capítulo de alta caducidad — Verificar antes de aplicar</strong>.*?\n  </div>\n', t, re.S); assert m and t.count("Capítulo de alta caducidad") == 1
caja = m.group(0); d = src / "volatil" / "modelos"
(d / "00_caja-alta-caducidad-cap9.html").write_bytes(caja.encode("utf-8"))
o = d / "orden.txt"; L = o.read_text("utf-8").splitlines(); L.insert(0, "00_caja-alta-caducidad-cap9.html"); o.write_text("\n".join(L) + "\n", "utf-8")
l = 'style="color:inherit;text-decoration:underline;"'
aviso = ('<div class="aviso-ejemplos" style="background:rgba(251,191,36,.08);border:1px solid rgba(251,191,36,.35);border-radius:8px;padding:10px 16px;margin:16px 0 24px;font-size:.78rem;display:flex;align-items:center;gap:10px;">\n'
         '<span style="font-size:1rem;">⚡</span>\n'
         '<span><strong>Los modelos de razonamiento evolucionan rápidamente.</strong> El marco conceptual de este capítulo es estable; los nombres de modelos concretos son ejemplos, no una lista vigente. Lo que más caduca (la guía de selección, <a href="#s95" %s>9.5</a>, y el cómputo en inferencia, <a href="#s97b" %s>9.7b</a>) está en <a href="#s95" %s>volatil/modelos</a>, donde también está el aviso de caducidad que tenía este capítulo.</span>\n</div>\n') % (l, l, l)
f.write_bytes(t.replace(caja, aviso, 1).encode("utf-8"))
dj = src / "duraciones.json"; D = json.load(open(dj, encoding="utf-8")); D["fragmentos"]["00_caja-alta-caducidad-cap9.html"] = ["cap9", 0]
json.dump(D, open(dj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
