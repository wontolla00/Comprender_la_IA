"""F5 · los recuadros «Resultado de este capítulo/apéndice» del núcleo enumeran lo que el lector sabrá hacer. Si el capítulo tiene secciones movidas a volatil/, esa lista puede
prometer algo que ya vive en otra página. El test extrae palabras clave de los títulos (h2/h3 con id) de las páginas volátiles y marca, en cada recuadro del núcleo, las frases
que las nombran fuera de un enlace. Se corrige enlazando la frase, sin cambiar palabras (el texto es del autor).
 --lista  muestra todas las coincidencias.   REVISADAS: frases examinadas que no remiten a la sección movida."""
import re, sys, pathlib, html
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "manual" / "src"
GENERICAS = {"LLM","RAG","API","LLMs","RAGAS_"}
STOP = set("arquitectura diseñar riesgo riesgos métricas decisión elegir evidencia gobernanza contexto mundo pasos protocolo token genera mecanismo problema concretas dashboard operacional regulatoria lista precios dimensión viabilidad evaluación límites propios obligaciones pipelines pipeline multimodal nativo visión lista ".split()) | set("para como sobre entre desde hasta cuando donde porque aunque cuál cuáles esto esta este estos estas otros otras puede pueden tiene tienen mismo misma modelo modelos sistema sistemas capítulo sección producción práctica real reales caso casos manual cómo qué".split())
REVISADAS = [  # (fragmento, frase[:60]) revisadas a mano: no remiten a la sección movida
    # Cap. 3: RAGAS se explica en §3.4/§3.5 (núcleo); §13.11 es la ampliación, no lo que la caja promete.
    ('0082', 'Sabes qué medir (las cuatro dimensiones), con qué (golden dataset'),
]
def txt(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
secciones = []   # (id, titulo, claves)
for f in sorted((src / "volatil").rglob("*.html")):
    for m in re.finditer(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', f.read_text("utf-8"), re.S):
        t = txt(re.sub(r'<span class="(?:vida-sello|badge-propuesta|version-badge)[^>]*>.*?</span>', "", m.group(3)))
        t = re.sub(r"^\(?\d+(?:\.\d+)*[a-z]?\)?\s*(\(continuación\))?\s*", "", t)
        claves = {w.lower() for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑ0-9\-]{5,}", t) if w.lower() not in STOP} | {w for w in re.findall(r"\b[A-Z][A-Z0-9\-]{2,}\b", t)}
        if claves: secciones.append((m.group(2), t, claves))
hall = []
for f in sorted((src / "frag").glob("*.html")):
    t = f.read_bytes().decode("utf-8")
    for m in re.finditer(r"Resultado de (?:este|esta) (?:capítulo|apéndice)", t):
        seg = re.split(r'<div class="nav-caps"|<div class="chapter-header|<hr class="sep"', t[m.start():m.start() + 5000])[0]
        sin = re.sub(r"<a\b.*?</a>", " ", seg, flags=re.S)           # lo que no está enlazado
        plano = txt(sin)
        for i, tit, claves in secciones:
            fuertes = [c for c in claves if c.isupper() or (len(c) >= 6 and c.lower() == c and False)]
            hit = [c for c in claves if re.search(r"(?<!\w)%s(?!\w)" % re.escape(c), plano, re.I if not c.isupper() else 0)]
            hit = [c for c in hit if c not in GENERICAS]
            if len(hit) >= 2 or any(c.isupper() for c in hit):
                frase = next(s for s in re.split(r"(?<=[.;:])\s", plano) if hit[0].lower() in s.lower())
                if not any(f.name[:4] == a and frase.startswith(b) for a, b in REVISADAS): hall.append((f.name[:34], i, sorted(hit), frase[:150]))
if "--lista" in sys.argv:
    for h in hall: print("%-34s → #%-14s %s\n    «%s»" % h)
print("frases de recuadros de resultado que nombran material movido sin enlazar:", len(hall)); sys.exit(1 if hall else 0)
