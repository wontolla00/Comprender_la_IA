"""F5 parte 2 · tema modelos (una sola vez). Al volátil: 2.4b, 5.7b, 5.7c, 5.7d, 5.7e, 5.7g, 9.5 y 9.7b. Enteras con git mv: 2.4b, 5.7b, 5.7c, 5.7d, 5.7e (5.7b y 5.7c dejan su <hr> final en el núcleo).
Cortadas en el límite exacto: 5.7g (el núcleo conserva «Resultado de este capítulo», la navegación y la apertura del Cap. 6), 9.5 (el núcleo conserva el separador y el puente hacia 9.6) y 9.7b
(el núcleo conserva el separador final). Bytes movidos; solo se añaden data-vida, sellos (si no tienen ya el suyo con mes) y los enlaces del hueco."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/modelos"; d.mkdir(parents=True, exist_ok=True)
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
def wr(p, s): pathlib.Path(p).write_bytes(s.encode("utf-8"))
def bal(t):
    t = re.sub(r"<(script|style|pre)\b.*?</\1>", "", t, flags=re.S); t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    return len(re.findall(r"<div\b", t)) - len(re.findall(r"</div>", t)), len(re.findall(r"<details\b", t)) - len(re.findall(r"</details>", t))
def marcar(s):
    mh = re.search(r'<h2( id="([^"]+)")?([^>]*)>(.*?)</h2>', s); assert mh and not s[:mh.start()].strip().replace("<!--", "").count("<"), s[:80]
    sello = "" if "version-badge" in mh.group(4) else " " + SELLO
    return s[:mh.start()] + '<h2 id="%s" data-vida="volatil"%s>%s%s</h2>' % (mh.group(2), mh.group(3), mh.group(4), sello) + s[mh.end():]
def stub(id_, num, txt): return '<p class="vida-enlace"><em>Material volátil: <a href="#%s">§%s (%s)</a>, en volatil/modelos.</em></p>\n' % (id_, num, txt)
orden = []; D = json.load(open(raiz / "src/duraciones.json", encoding="utf-8")); F = D["fragmentos"]
def mover(n, i_, num, txt, cola="", nuevo=None, cortar=None):
    """cola: texto final que se queda en el núcleo; cortar: marca donde empieza lo que se queda (None = hasta el final, menos la cola)."""
    s = rd(n)
    if cortar is not None: k = s.index(cortar); assert s.count(cortar) == 1 or cortar == '<hr class="sep"/>'; pieza, resto = s[:k], s[k:]
    elif cola: assert s.rstrip().endswith(cola); k = s.rindex(cola); pieza, resto = s[:k], s[k:]
    else: pieza, resto = s, ""
    assert bal(pieza) == (0, 0), (n, bal(pieza))
    if nuevo is None:
        subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); wr(d / n, marcar(pieza)); nombre = n
    else: wr(d / nuevo, marcar(pieza)); nombre = nuevo; F[nuevo] = [F[n][0], 1]
    wr(frag / n, stub(i_, num, txt) + resto); orden.append(nombre); F[n] = [F[n][0], 0]   # lo que queda en el núcleo ya no cuelga de un <h2> de profundidad
HR = '<hr class="sep"/>'
mover("0065_html_s24b.html", "s24b", "2.4b", "elegir un modelo de embedding")
mover("0124_html_s57b.html", "s57b", "5.7b", "MoE: cuando el tamaño nominal engaña", cola=HR)
mover("0125_html_s57c.html", "s57c", "5.7c", "cuantización y destilación", cola=HR)
mover("0126_html_s57d.html", "s57d", "5.7d", "optimización de inferencia: FlashAttention e inferencia especulativa")
mover("0127_html_s57e.html", "s57e", "5.7e", "arquitecturas de hardware")
mover("0129_html_s57g.html", "s57g", "5.7g", "cómo se sirve un modelo MoE", cortar='<div class="resultado-final">', nuevo="0129_s57g_modelos.html")
mover("0215_html_s95.html", "s95", "9.5", "guía de selección de modelo", cortar=HR, nuevo="0215_s95_modelos.html")
mover("0220_html_s97b.html", "s97b", "9.7b", "cómputo en inferencia: generar y elegir", cola=HR)
(d / "orden.txt").write_text("\n".join(orden) + "\n", encoding="utf-8", newline="")
json.dump({"tema": "modelos", "titulo": "Modelos y su servicio: embeddings, MoE, cuantización, inferencia, hardware y cómputo en inferencia",
           "revision": "pendiente", "publico": "Ingenieros de producción, arquitectos y quien elige o sirve modelos", "prerrequisito": "Caps. 2, 5 y 9",
           "descripcion": "Lo que depende de qué modelo, chip o servidor exista hoy: la elección de un modelo de embedding, la guía de selección de modelos de razonamiento, MoE y su servicio, cuantización y destilación, optimización de inferencia, arquitecturas de hardware y el cómputo en inferencia. Los principios (qué es un embedding, cómo funciona la atención, qué hace un modelo de razonamiento) siguen en el cuerpo del manual."},
          open(d / "tema.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(D, open(raiz / "src/duraciones.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("página con", len(orden), "piezas:", orden)
