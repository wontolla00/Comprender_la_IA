"""F5 parte 2 · tema modelos-multimodales (una sola vez). Al volátil: 22.2, 22.4, 22.6, 22.7 enteras; 22.3 salvo la «Lección del mundo real»;
22.10 hasta su </details> (el cierre del capítulo y la cabecera del Apéndice A, que viven en el mismo fragmento, se quedan en el núcleo).
Bytes movidos, no reescritos; solo se añaden ids, data-vida, sellos, un h2 estructural «22.3 (continuación)» y párrafos de enlace."""
import pathlib, re, subprocess, json
raiz = pathlib.Path(__file__).resolve().parents[1]; frag = raiz / "src/frag"; d = raiz / "src/volatil/modelos-multimodales"; d.mkdir(parents=True, exist_ok=True)
SELLO = '<span class="vida-sello" style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ caduca rápido · revisión pendiente</span>'
def rd(n): return (frag / n).read_bytes().decode("utf-8")
def wr(p, s): pathlib.Path(p).write_bytes(s.encode("utf-8"))
def marcar(s):
    mh = re.match(r'<h2 id="([^"]+)"([^>]*)>(.*?)</h2>', s); assert mh, s[:80]
    sello = "" if "version-badge" in mh.group(3) else " " + SELLO
    return '<h2 id="%s" data-vida="volatil"%s>%s%s</h2>' % (mh.group(1), mh.group(2), mh.group(3), sello) + s[mh.end():]
def stub(id_, num, txt): return '<p class="vida-enlace"><em>§%s (%s): material volátil en <a href="#%s">volatil/modelos-multimodales</a>.</em></p>\n' % (num, txt, id_)
lista = []
# 1 · enteras (git mv) salvo 22.3 y 22.10; en su lugar queda un párrafo de enlace en el núcleo (el fragmento mantiene su nombre)
enteras = [("0409_html_mm2.html", "mm2", "22.2", "modelos de visión-lenguaje: CLIP, GPT-4V y Gemini"), ("0411_html_mm4.html", "mm4", "22.4", "generación de imagen y modelos de difusión"),
           ("0413_html_mm6.html", "mm6", "22.6", "modelos de vídeo y el horizonte 2025–2026"), ("0414_html_mm7.html", "mm7", "22.7", "LLaVA y modelos multimodales abiertos locales")]
partes = {}
t3 = rd("0410_html_mm3.html"); i = t3.index('<div class="leccion-real">'); j = t3.index('<h3 id="s2231">')
cab3, cuerpo3, leccion = t3[:j], t3[j:i], t3[i:]
assert cab3.startswith('<h2 id="mm3">') and cuerpo3.rstrip().endswith("</table>") and leccion.rstrip().endswith("</div>")
t10 = rd("0417_html_mm10.html"); k = t10.index("</details>\n") + len("</details>\n"); assert t10[k:].startswith('<hr class="sep"/>')
vol10, nuc10 = t10[:k], t10[k:]
orden_vol = {}
for n, id_, num, txt in enteras:
    s = rd(n); subprocess.run(["git", "mv", str(frag / n), str(d / n)], check=True, cwd=raiz)
    wr(d / n, marcar(s))
    wr(frag / n, stub(id_, num, txt))
    orden_vol[num] = n
# 22.3: continuación estructural + cuerpo (h3 s2231, s2232 con sus tablas)
c3 = ('<h2 id="mm3-detalle" data-vida="volatil">22.3 (continuación) Whisper y TTS: modelos, tablas de WER, precios y proveedores ' + SELLO + '</h2>\n'
      '<p><a href="#mm3">← volver a §22.3</a></p>\n' + cuerpo3)
wr(d / "0410_mm3_whisper-tts.html", c3); orden_vol["22.3"] = "0410_mm3_whisper-tts.html"
wr(frag / "0410_html_mm3.html", cab3 + '<p class="vida-enlace"><em>Whisper, los modelos TTS, sus tablas de WER y los precios de los proveedores caducan rápido y viven en <a href="#mm3-detalle">volatil/modelos-multimodales</a>. Lo que sigue es la lección que no caduca.</em></p>\n' + leccion)
# 22.10
wr(d / "0417_mm10_physical-ai.html", marcar(vol10)); orden_vol["22.10"] = "0417_mm10_physical-ai.html"
wr(frag / "0417_html_mm10.html", stub("mm10", "22.10", "Physical AI: cuando el modelo multimodal actúa en el mundo físico") + nuc10)
lista = [orden_vol[k] for k in ("22.2", "22.3", "22.4", "22.6", "22.7", "22.10")]
(d / "orden.txt").write_text("\n".join(lista) + "\n", encoding="utf-8", newline="")
json.dump({"tema": "modelos-multimodales", "titulo": "Modelos multimodales: visión, audio, imagen, vídeo y Physical AI",
           "revision": "pendiente", "publico": "Ingenieros, arquitectos, responsables de producto", "prerrequisito": "Caps. 5, 6 y 9 (Cap. 22, §22.1)",
           "descripcion": "Los modelos concretos de visión-lenguaje, voz (Whisper y TTS con sus tablas y precios), generación de imagen, vídeo, modelos abiertos locales y Physical AI. Lo estable del Cap. 22 (por qué es multimodal, patrones de producción, arquitectura de referencia, checklist) sigue en el cuerpo del manual."},
          open(d / "tema.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# duraciones: piezas nuevas con su capítulo y nivel de lectura
dj = raiz / "src/duraciones.json"; D = json.load(open(dj, encoding="utf-8"))
D["fragmentos"]["0410_mm3_whisper-tts.html"] = ["cap22", 0]; D["fragmentos"]["0417_mm10_physical-ai.html"] = ["cap22", 1]
json.dump(D, open(dj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("movidos", len(enteras), "enteros; 22.3 y 22.10 partidos; página con", len(lista))
