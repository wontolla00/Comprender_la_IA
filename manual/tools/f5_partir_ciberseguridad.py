"""F5 parte 2 · tema ciberseguridad-casos, segunda tanda (una sola vez): 21.2 y 21.8 enteras (git mv), 21.12 cortada antes de «Resultado de este capítulo»
(el núcleo conserva el resultado, la navegación y la cabecera del Cap. 22). Bytes movidos; solo se añaden data-vida y sellos; 21.12 conserva data-nivel="profundidad"."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/ciberseguridad-casos"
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
def stub(id_, num, txt): return '<p class="vida-enlace"><em>Material volátil: <a href="#%s">§%s (%s)</a>, en volatil/ciberseguridad-casos.</em></p>\n' % (id_, num, txt)
D = json.load(open(raiz / "src/duraciones.json", encoding="utf-8")); F = D["fragmentos"]
orden = (d / "orden.txt").read_text("utf-8").split()
def mover(n, i_, num, txt, cortar=None, nuevo=None):
    s = rd(n); k = s.index(cortar) if cortar else len(s); assert not cortar or s.count(cortar) == 1
    pieza, resto = s[:k], s[k:]; assert bal(pieza) == (0, 0), (n, bal(pieza))
    if nuevo is None: subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz); nombre = n
    else: nombre = nuevo; F[nuevo] = [F[n][0], 1]
    wr(d / nombre, marcar(pieza)); wr(frag / n, stub(i_, num, txt) + resto); F[n] = [F[n][0], 0]; return nombre
n212 = mover("0390_html_s212.html", "s212", "21.2", "casos reales documentados")
n218 = mover("0396_html_s218.html", "s218", "21.8", "mapa OWASP Top 10 para aplicaciones LLM")
n2112 = mover("0402_html_s2112.html", "s2112", "21.12", "referencias", cortar='<div class="callout" style="border-left:3px solid #6366f1;background:rgba(99,102,241,.06);padding:16px 20px;margin:32px 0;">\n<strong>✅ Resultado de este capítulo</strong>', nuevo="0402_s2112_ciberseguridad.html")
orden = [n212] + orden + [n218, n2112]
(d / "orden.txt").write_text("\n".join(orden) + "\n", "utf-8")
t = json.loads((d / "tema.json").read_text("utf-8"))
t["titulo"] = "Ciberseguridad: casos documentados, matices fechados, mapa OWASP y referencias"
t["prerrequisito"] = "Cap. 21 (21.2, 21.5, 21.8 y 21.12)"
t["descripcion"] = "Casos reales, citas, guías y mapas con fecha que acompañan al Cap. 21 (casos documentados, la tríada letal, el mapa OWASP Top 10 para aplicaciones LLM y las referencias). Caducan antes que el resto del manual: cada bloque lleva su sello y la cabecera de la página indica la próxima revisión prevista."
(d / "tema.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), "utf-8")
json.dump(D, open(raiz / "src/duraciones.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(orden)
