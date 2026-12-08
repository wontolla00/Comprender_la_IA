"""F5 parte 2 · tema herramientas (una sola vez). Al volátil: el bloque «proxies transparentes» de 8.8 (bajo un <h2> estructural «8.8 (continuación)»), 13.11 (git mv; 13.14 se queda, ver abajo),
15.6 hasta su separador, y D.2 sin el separador final. En el núcleo quedan: el resto de 8.8 con su laboratorio, el «Resultado de este capítulo», la navegación y la cabecera del Cap. 16
(que viven en el fragmento de 15.6), y un párrafo de enlace en cada hueco. Bytes movidos; solo se añaden ids, data-vida, sellos y enlaces."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/herramientas"; d.mkdir(parents=True, exist_ok=True)
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
def wr(p, s): pathlib.Path(p).write_bytes(s.encode("utf-8"))
def marcar(s, nuevo_id=None):
    mh = re.search(r'<h2( id="([^"]+)")?([^>]*)>(.*?)</h2>', s); assert mh and not s[:mh.start()].strip().replace("<!--", "").count("<"), s[:80]
    i = mh.group(2) or nuevo_id; assert i
    sello = "" if "version-badge" in mh.group(4) else " " + SELLO
    return s[:mh.start()] + '<h2 id="%s" data-vida="volatil"%s>%s%s</h2>' % (i, mh.group(3), mh.group(4), sello) + s[mh.end():]
def stub(id_, num, txt): return '<p class="vida-enlace"><em>Material volátil: <a href="#%s">§%s (%s)</a>, en volatil/herramientas.</em></p>\n' % (id_, num, txt)
orden = []
# 1 · 8.8: el bloque «proxies transparentes»
n = "0207_html_s88.html"; s = rd(n)
i = s.index('<div class="callout concept">\n<strong>🧩 Caching como capa externa: proxies transparentes</strong>'); j = s.index("</div>\n", i) + len("</div>\n")
blq = s[i:j]; assert blq.count("<div") == 1 and "tokensave" in blq
wr(d / "0207_s88-proxies.html", '<h2 id="s88-proxies" data-vida="volatil">8.8 (continuación) Caching como capa externa: proxies transparentes ' + SELLO + '</h2>\n<p><a href="#s88">← volver a §8.8</a></p>\n' + blq); orden.append("0207_s88-proxies.html")
wr(frag / n, s[:i] + stub("s88-proxies", "8.8", "caching como capa externa: proxies transparentes") + s[j:])
# 2 · 13.11 y 13.14 enteras (13.11 deja su separador final)
# 13.14 NO se mueve: v189 abre un <div class="resultado-final"> en 13.14.6 que no cierra (lo cierra un </div> suelto en la cabecera del Cap. 14); decisión del autor
for n, i_, num, txt, hr in (("0308_html_s1311.html", "s1311", "13.11", "RAGAS en profundidad", True),):
    s = rd(n); subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); cola = ""
    if hr: assert s.rstrip().endswith('<hr class="sep"/>'); k = s.rindex('<hr class="sep"/>'); s, cola = s[:k], s[k:]
    wr(d / n, marcar(s)); wr(frag / n, stub(i_, num, txt) + cola); orden.append(n)
# 3 · 15.6: hasta el separador (después vienen el resultado del capítulo, la navegación y la cabecera del Cap. 16)
n = "0339_html_s156.html"; s = rd(n); k = s.index('<hr class="sep"/>\n<div class="resultado-final">')
wr(d / "0339_s156_herramientas.html", marcar(s[:k])); wr(frag / n, stub("s156", "15.6", "herramientas del ecosistema MLOps para IA") + s[k:]); orden.append("0339_s156_herramientas.html")
# 4 · D.2 sin el <hr> final
n = "0459_html_apd-agentid.html"; s = rd(n); assert s.rstrip().endswith('<hr class="sep"/>'); k = s.rindex('<hr class="sep"/>')
subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); wr(d / n, marcar(s[:k])); wr(frag / n, stub("apd-agentid", "D.2", "identidad de agente") + s[k:]); orden.append(n)
(d / "orden.txt").write_text("\n".join(orden) + "\n", encoding="utf-8", newline="")
json.dump({"tema": "herramientas", "titulo": "Herramientas y estándares en evolución: ecosistema MLOps, RAGAS, proxies de caching e identidad de agente",
           "revision": "pendiente", "publico": "Ingenieros de producción, arquitectos, evaluación y gobernanza", "prerrequisito": "Caps. 8 (8.8), 13 y 15, y Apéndice D",
           "descripcion": "Lo que depende de qué herramienta o estándar exista hoy: la tabla de herramientas del ecosistema MLOps, RAGAS y su geometría, los proxies transparentes de caching y la identidad de agente. Los principios de evaluación, caching y trazabilidad siguen en el cuerpo del manual."},
          open(d / "tema.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
dj = raiz / "src/duraciones.json"; D = json.load(open(dj, encoding="utf-8")); D["fragmentos"]["0207_s88-proxies.html"] = ["cap8", 0]; D["fragmentos"]["0339_s156_herramientas.html"] = ["cap15", 0]
json.dump(D, open(dj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# aviso del Cap. 15: la tercera frase pasa a nombrar también 15.6
p = frag / "0325_html_mlops-para-sistemas-rag.html"; t = p.read_bytes().decode("utf-8")
old = 'está en <a href="#s154b" style="color:inherit;text-decoration:underline;">volatil/precios-costes</a>, junto con el aviso de caducidad que tenía este capítulo.'
assert old in t
new = 'está en <a href="#s154b" style="color:inherit;text-decoration:underline;">volatil/precios-costes</a> (donde también está el aviso de caducidad que tenía este capítulo), y las herramientas del ecosistema (<a href="#s156" style="color:inherit;text-decoration:underline;">15.6</a>), en <a href="#s156" style="color:inherit;text-decoration:underline;">volatil/herramientas</a>.'
wr(p, t.replace(old, new, 1))
print("página con", len(orden), "piezas")
