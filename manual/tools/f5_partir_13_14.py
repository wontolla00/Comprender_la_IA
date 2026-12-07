"""F5 parte 2 · tema herramientas, 13.14 (una sola vez, tras el arreglo de marcado del Cap. 13). Mueve 13.14 entera (13.14.1–13.14.7) a volatil/herramientas
con git mv y deja un párrafo de enlace en su hueco. Bytes movidos; solo se añaden data-vida y el sello al <h2>. El <h2> conserva data-nivel="profundidad"
y el badge «★ Propuesta del autor»."""
import pathlib, re, subprocess, json, sys
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/herramientas"
sys.path.insert(0, str(pathlib.Path(__file__).parent))
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
n = "0311_html_s1314.html"; s = (frag / n).read_bytes().decode("utf-8")
assert s.count("<h2") == 1 and 'id="s1314" data-nivel="profundidad"' in s and "badge-propuesta" in s and '<div class="resultado-final">' not in s
mh = re.search(r'<h2 id="s1314"([^>]*)>(.*?)</h2>', s)
nuevo = s[:mh.start()] + '<h2 id="s1314" data-vida="volatil"%s>%s %s</h2>' % (mh.group(1), mh.group(2), SELLO) + s[mh.end():]
subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz)
(d / n).write_bytes(nuevo.encode("utf-8"))
(frag / n).write_bytes('<p class="vida-enlace"><em>Material volátil: <a href="#s1314">§13.14 (crítica multi-modelo: el protocolo de intersección verificada)</a>, en volatil/herramientas.</em></p>\n'.encode("utf-8"))
o = d / "orden.txt"; L = o.read_text("utf-8").splitlines(); L.insert(L.index("0308_html_s1311.html") + 1, n); o.write_text("\n".join(L) + "\n", "utf-8")
t = json.loads((d / "tema.json").read_text("utf-8"))
t["descripcion"] = t["descripcion"].replace("RAGAS y su geometría,", "RAGAS y su geometría, el protocolo de crítica multi-modelo (13.14, propuesta del autor, con el caso de IBM watsonx.governance de agosto 2026),")
assert "13.14" in t["descripcion"]
(d / "tema.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), "utf-8")
print("ok", (d / "orden.txt").read_text("utf-8").split())
