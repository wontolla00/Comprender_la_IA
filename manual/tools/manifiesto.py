"""F5 · manifiesto (solo lectura): clasifica cada unidad (fragmento HTML + sus <style>/<script> posteriores) como
núcleo / volátil / parte-por-dentro a partir de los sellos de caducidad de los h2 y de la propuesta de partida del encargo.
No mueve nada. Salida: manual/informes/f5-manifiesto.json y .md.  Uso: python -I manual/tools/manifiesto.py"""
import re, json, html, pathlib, collections
raiz = pathlib.Path(__file__).resolve().parents[2]; src = raiz / "manual/src"
orden = (src / "orden.txt").read_text("utf-8").split()
def texto(h):
    h = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I); h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", h))
def palabras(h): return len(re.findall(r"\S+", texto(h)))
# --- propuesta de partida del encargo (§7), sin verificar; el autor la valida
def rango(pref, letras): return [pref + c for c in letras]
VOLATIL = {"A.2","A.3","D.1","21.2","21.12","R.4","15.4b","15.4c","8.8","2.4b","9.5","15.6",*rango("5.7","bcdefg"),"22.2","22.4","22.6","22.7","21.8","21.11","D.2","13.11","13.14"}
VOLATIL_CAP = {16}
NUCLEO = {"D.3"}
MIXTO = {"9.1","6.10","13.3","3.4","5.7f","8.8"}
# decisiones del autor (documento de respuestas + encargo v2)
OVERRIDE = {
  "4.5": ("se parte por dentro", "autor: núcleo corto (qué te afecta) + calendario y actualización al volátil", ["una sola fuente de verdad del AI Act en volatil/ai-act"]),
  "A.1": ("núcleo", "autor: la fórmula es matemática, no caduca (los precios sí, A.2)", ["leída: la calculadora y el ejemplo llevan precios y modelos con fecha (consultado 23/10/2026): marcar data-vida en esos tramos; no separar el widget de su CSS/JS"]),
  "3.5": ("núcleo", "autor: <200 palabras, se queda en núcleo con data-vida en las frases volátiles", ["marcar data-vida en frases volátiles"]),
  "5.5": ("núcleo", "autor: <200 palabras, se queda en núcleo con data-vida en las frases volátiles", ["marcar data-vida en frases volátiles"]),
  "15.3": ("núcleo", "autor: <200 palabras, se queda en núcleo con data-vida en las frases volátiles", ["marcar data-vida en frases volátiles"]),
  "3.2": ("núcleo", "autor: definición canónica (par 3.2↔13.1)", []),
  "13.1": ("núcleo", "autor: puente corto hacia 3.2 con su ángulo de producción", ["cambiar el título repetido y acortar (edición: aprobación aparte)"]),
  "21.1": ("núcleo", "reparto Cap. 21 del encargo", []), "21.3": ("núcleo", "reparto Cap. 21 del encargo", []),
  "21.4": ("núcleo", "leída completa: mecanismo y límites, sin hechos con fecha que mover", []),
  "21.5": ("se parte por dentro", "leída: principio (tríada letal, canales) al núcleo; Caso 4 EchoLeak y dos recuadros «Matiz» fechados al volátil", ["decisión A (autor, 07/12/2026): la «Lección de diseño» del Caso 4 se queda en núcleo como recuadro «Por qué el clasificador no basta»; su línea de fuente (CVE-2025-32711, MSRC, Aim Labs) viaja al volátil con el caso y el núcleo deja un enlace", "marcar data-vida en 3 bloques (Caso 4 sin la lección, Matiz 2026-10, Matiz 2026-11); enlace desde la fila «La salida del agente…» que cita «el matiz tras el Caso 4»"]),
  "21.6": ("núcleo", "leída completa: taxonomía de ataques estable (las demostraciones de 2025 son citas)", []),
  "21.7": ("núcleo", "reparto Cap. 21 del encargo", []), "21.9": ("núcleo", "reparto Cap. 21 del encargo", []), "21.10": ("núcleo", "reparto Cap. 21 del encargo", []),
  "21.11": ("volátil", "reparto Cap. 21: fusionar con el AI Act del Cap. 16 (fuente única)", []),
  "22.1": ("núcleo", "reparto Cap. 22 del encargo", []), "22.5": ("núcleo", "reparto Cap. 22 del encargo", []), "22.8": ("núcleo", "reparto Cap. 22 del encargo", []), "22.9": ("núcleo", "reparto Cap. 22 del encargo", []),
  "22.3": ("se parte por dentro", "leída: Whisper, tabla WER, precios y proveedores TTS al volátil; la «Lección del mundo real» (latencia percibida y streaming) al núcleo", ["marcar data-vida; el texto no tiene un apartado de pipeline STT/TTS genérico: lo estable es solo la lección"]),
  "22.10": ("volátil", "autor: Physical AI, tema de frontera; va al volátil y conserva data-nivel=profundidad", []),
  "5.7f": ("núcleo", "leída completa: leyes de escalado (Kaplan, Chinchilla) y su lectura práctica; sin datos que caduquen", []),
  "8.8": ("se parte por dentro", "leída: técnicas (compresión, caching, caché semántica) al núcleo; solo el bloque «proxies transparentes» (categoría reciente) al volátil", ["el caching de prefijo ya está en 15.4b/c: dejar el enlace, no mover"]),
  "16.x": ("núcleo", "leída: técnica de detección de proxies; además contiene el «Laboratorio de errores — Módulo 3» (no es regulación)", ["la unidad arrastra el laboratorio del Módulo 3 tras el pie de navegación del Cap. 16: no debe viajar con el volátil", "las referencias a los artículos 10 y 26.4 del AI Act enlazan a volatil/ai-act"]),
}
LEER = set()
DESTINO = {"A.2": "precios-costes", "A.3": "precios-costes", "8.8": "herramientas", "15.4b": "precios-costes", "15.4c": "precios-costes", "D.1": "precios-costes",
  "2.4b": "modelos", "9.5": "modelos", "9.7b": "modelos", "5.7b": "modelos", "5.7c": "modelos", "5.7d": "modelos", "5.7e": "modelos", "5.7g": "modelos",
  "22.10": "modelos-multimodales", "22.2": "modelos-multimodales", "22.4": "modelos-multimodales", "22.6": "modelos-multimodales", "22.7": "modelos-multimodales", "22.3": "modelos-multimodales",
  "15.6": "herramientas", "13.11": "herramientas", "13.14": "herramientas", "D.2": "herramientas", "21.5": "ciberseguridad-casos", "21.2": "ciberseguridad-casos", "21.8": "ciberseguridad-casos", "21.12": "ciberseguridad-casos",
  "4.5": "ai-act", "21.11": "ai-act", "R.4": "ai-act"}
unidades = []; cur_cap = None; cur_cap_n = None; pend = None
for nom in orden:
    raw = (src / "frag" / nom).read_bytes().decode("utf-8")
    es_html = nom.endswith("_html_" + nom.split("_html_")[-1]) and "_html_" in nom
    if not es_html:
        if unidades: unidades[-1]["fragmentos"].append(nom)
        continue
    m = re.search(r"<h([12])\b([^>]*)>(.*?)</h\1>", raw, re.S)
    if not m and unidades:   # continuación (tras un <style>/<script>): pertenece a la unidad anterior
        unidades[-1]["fragmentos"].append(nom); unidades[-1]["html"] += raw; continue
    u = {"fragmentos": [nom], "capitulo": cur_cap, "html": raw}
    if m:
        u["nivel"] = "h" + m.group(1) + (".h1" if 'class="h1"' in m.group(2) or m.group(1) == "1" else "")
        u["id"] = (re.search(r'id="([^"]+)"', m.group(2)) or [None, None])[1]
        inner = m.group(3); u["titulo"] = re.sub(r"\s+", " ", texto(re.sub(r'<span class="version-badge[^>]*>.*?</span>', "", inner, flags=re.S))).strip()
        u["sellos"] = [re.sub(r"\s+", " ", texto(s)).strip() for s in re.findall(r'<span class="version-badge[^"]*"[^>]*>(.*?)</span>', inner, re.S)]
    else: u["nivel"] = "preambulo"; u["id"] = None; u["titulo"] = ""; u["sellos"] = []
    for c in re.finditer(r'<div class="chapter-header[^"]*" id="([^"]+)"', raw):
        cur_cap = c.group(1)
    u["nivel_lectura"] = (re.search(r'data-nivel="(\w+)"', raw[:600]) or [None, None])[1]
    unidades.append(u)
# capítulo efectivo: el id visto antes del encabezado de la unidad
cap = None
for u in unidades:
    pass
# recalcular capítulo por posición (el chapter-header de una unidad aparece al final de la anterior)
cap = None
for i, u in enumerate(unidades):
    u["capitulo"] = cap
    for c in re.finditer(r'<div class="(?:chapter-header|part-header)[^"]*" id="([^"]+)"', u["html"]): cap = c.group(1)
for u in unidades:
    if u["nivel"] == "h2.h1" and u["capitulo"] is None: u["capitulo"] = u["id"]
def num(u):
    mm = re.match(r"\s*(?:Apéndice\s+)?([A-Z]|\d+)\.(\d+)([a-z]?)", u["titulo"])
    return f"{mm.group(1)}.{mm.group(2)}{mm.group(3)}" if mm else None
def capn(u):
    mm = re.fullmatch(r"cap(\d+)", u["capitulo"] or ""); return int(mm.group(1)) if mm else None
dup_ia = {}
salida = []
for u in unidades:
    t = texto(u["html"]); n = num(u); c = capn(u)
    u["numero"] = n; u["palabras"] = palabras(u["html"]); 
    u["caduc"] = len(re.findall(r"caduc", t, re.I)); u["autor"] = len(re.findall(r"propuesta del autor|★", t, re.I))
    u["ai_act"] = len(re.findall(r"AI Act|Reglamento \(UE\) 2024/1689", t))
    sen = " ".join(u["sellos"]); rapido = "caduca rápido" in sen
    # señales de volatilidad en el texto (modelos, precios, fechas con año actual) por 1.000 palabras
    sig = len(re.findall(r"\b(?:GPT-?\d|Claude|Gemini|Llama|Mistral|Qwen|DeepSeek|o[134]\b)", t)) + len(re.findall(r"[€$]\s?\d|\d\s?(?:€|USD|\$)", t)) + len(re.findall(r"\b2026\b", t))
    u["senal_volatil"] = round(sig * 1000 / max(1, u["palabras"]), 1)
    razon = []; avisos = []; pendiente = []
    titulo_l = u["titulo"].lower()
    if n in OVERRIDE: etiqueta, why, pend = OVERRIDE[n]; razon.append(why); pendiente += pend
    elif "checkpoint del módulo 3" in titulo_l: etiqueta = "núcleo"; razon.append("autor: cierre del Módulo 3, fuera del Cap. 16"); pendiente.append("Escenario 3 y entregable «Clasificación AI Act» dependen del AI Act (volátil): enlazar y revisar con la normativa")
    elif n is None and c == 16 and "16.x" in u["titulo"]: etiqueta = "núcleo"; razon.append("autor: técnica, núcleo por defecto"); pendiente.append("leer el cuerpo antes de mover; si es sobre todo legal, volátil")
    elif n is None and c == 16: etiqueta = "volátil"; razon.append("cabecera del Cap. 16 (AI Act en la práctica)")
    elif n in VOLATIL: etiqueta = "volátil"; razon.append("lista del encargo")
    elif c in VOLATIL_CAP: etiqueta = "volátil"; razon.append("Cap. 16 (regulación)")
    elif n in MIXTO: etiqueta = "se parte por dentro"; razon.append("lista del encargo")
    elif c in (21, 22) and n is not None: etiqueta = "núcleo"; razon.append("Cap. 21/22: por defecto núcleo (no está en el reparto)"); avisos.append("sección del Cap. 21/22 sin asignar en el reparto del encargo")
    elif rapido and n not in NUCLEO: etiqueta = "volátil"; razon.append("sello «caduca rápido» (no estaba en la lista del encargo)")
    elif n in NUCLEO or (c is not None and c <= 20) or u["capitulo"] in ("apendice-costes", "autoevaluacion"): etiqueta = "núcleo"; razon.append("Módulos 0–5 = cap. 0–20, o D.3")
    elif rapido: etiqueta = "volátil"; razon.append("sello «caduca rápido»")
    else: etiqueta = "núcleo"; razon.append("por defecto")
    if n in LEER: pendiente.append("leer el cuerpo y partir si mezcla principio y dato con fecha")
    if etiqueta == "volátil" and not u["sellos"]: pendiente.append("sello «caduca rápido · revisión pendiente» (sin mes: nadie ha verificado; solo se mueve el sello)")
    if etiqueta == "se parte por dentro": pendiente.append("sello «caduca rápido · revisión pendiente» solo en el fragmento volátil")
    if rapido and etiqueta == "núcleo" and n not in OVERRIDE: avisos.append("tiene sello «caduca rápido» pero se deja en núcleo")
    if etiqueta == "núcleo" and u["senal_volatil"] >= 15 and u["palabras"] > 150: avisos.append(f"densidad de señales volátiles alta ({u['senal_volatil']}/1000): el autor la deja en núcleo; anotar para data-vida")
    if u["nivel_lectura"] == "profundidad": razon.append("data-nivel=profundidad")
    u["destino"] = DESTINO.get(n) or ("ai-act" if (c == 16 and etiqueta == "volátil") else None) if etiqueta != "núcleo" else None
    u["pendiente"] = pendiente
    u["etiqueta"] = etiqueta; u["razon"] = "; ".join(razon); u["avisos"] = avisos
    del u["html"]; salida.append(u)
# bloques de texto largos (≥400 palabras de texto propio)
from html.parser import HTMLParser
class P(HTMLParser):
    BL = {"p","div","li","td","th","blockquote","pre","section","h1","h2","h3","h4","ul","ol","table","tr","details","summary"}
    def __init__(s): super().__init__(); s.pila=[]; s.largos=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ("script","style"): s.skip+=1; return
        if t in s.BL: s.pila.append({"t":t,"id":dict(a).get("id"),"cls":dict(a).get("class"),"w":0})
    def handle_endtag(s,t):
        if t in ("script","style"): s.skip=max(0,s.skip-1); return
        if t in s.BL and s.pila:
            while s.pila and s.pila[-1]["t"]!=t: s.pila.pop()
            if s.pila:
                b=s.pila.pop()
                if b["w"]>=400: s.largos.append(b)
    def handle_data(s,d):
        if s.skip or not s.pila: return
        s.pila[-1]["w"]+=len(d.split())
largos = []
for u in unidades:
    pass
for nom in orden:
    if "_html_" not in nom: continue
    pr = P(); pr.feed((src/"frag"/nom).read_bytes().decode("utf-8"))
    for b in pr.largos: largos.append({"fragmento": nom, "etiqueta": b["t"], "id": b["id"], "clase": b["cls"], "palabras": b["w"]})
# duplicados por título normalizado y por mención del AI Act
def norm(s): return re.sub(r"[^a-záéíóúñ0-9 ]", "", re.sub(r"^\s*(?:Apéndice\s+)?[A-Z\d]+\.\d+[a-z]?\s*", "", s.lower())).strip()
por_titulo = collections.defaultdict(list)
for u in salida:
    if u["titulo"] and u["numero"]: por_titulo[norm(u["titulo"])].append(f'{u["numero"]} {u["titulo"][:60]}')
dups = {k: v for k, v in por_titulo.items() if len(v) > 1}
pares = {"3.2↔13.1": ("3.2","13.1"), "3.3↔13.2": ("3.3","13.2"), "10.5↔12.2/12.3": ("10.5","12.2","12.3"), "2.4↔2.4b": ("2.4","2.4b"), "20.1–20.3": ("20.1","20.2","20.3"), "AI Act (4.5, Cap.16, 21.11, R.4)": ("4.5","16.1","21.11","R.4")}
bn = {u["numero"]: u for u in salida if u["numero"]}
par_info = {k: [{"numero": x, "titulo": bn[x]["titulo"] if x in bn else None, "palabras": bn[x]["palabras"] if x in bn else None} for x in v] for k, v in pares.items()}
aia = [{"numero": u["numero"], "capitulo": u["capitulo"], "titulo": u["titulo"][:60], "menciones": u["ai_act"]} for u in salida if u["ai_act"] >= 3]
res = collections.Counter(u["etiqueta"] for u in salida); pal = collections.Counter()
for u in salida: pal[u["etiqueta"]] += u["palabras"]
obj = {"resumen": {"unidades": len(salida), "por_etiqueta": dict(res), "palabras_por_etiqueta": dict(pal)}, "unidades": salida, "bloques_largos": largos, "titulos_repetidos": dups, "pares_del_encargo": par_info, "menciones_ai_act": aia}
(raiz / "manual/informes/f5-manifiesto.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
L = ["# F5 · Manifiesto de partición núcleo / volátil (propuesta, sin mover nada)\n", f"Generado por `manual/tools/manifiesto.py`. Unidades: {len(salida)} · " + " · ".join(f"{k}: {v} ({pal[k]:,} palabras)".replace(",", ".") for k, v in res.items()) + "\n",
     "## Unidades con aviso (para decidir)\n", "| N.º | Unidad | Etiqueta propuesta | Aviso |", "|---|---|---|---|"]
for u in salida:
    for a in u["avisos"]: L.append(f'| {u["numero"] or "—"} | {u["titulo"][:55]} ({u["capitulo"]}) | {u["etiqueta"]} | {a} |')
L += ["\n## Resultado de la lectura completa (tramos concretos)\n",
 "- **21.4** (808 pal.): núcleo entera. **21.6** (449): núcleo entera (las demostraciones de Invariant Labs, 2025, son citas dentro de una taxonomía estable).",
 "- **21.5** (1.352): se parte. Núcleo: tríada letal y tabla de canales. Volátil: «Caso 4 — EchoLeak» (CVE-2025-32711, jun. 2025), «Matiz (2026-10) La inyección que se copia» y «Matiz (2026-11) la guía de la AEPD». Decidido (autor, opción A): la «Lección de diseño» del Caso 4 se queda en núcleo como recuadro «Por qué el clasificador no basta»; la línea de fuente va al volátil y el núcleo enlaza.",
 "- **22.3** (700): se parte. Volátil: 22.3.1 Whisper entera (modelos, tabla WER, Matiz, Faster-Whisper), arquitecturas y precios TTS, tabla de elección. Núcleo: «🔴 Lección del mundo real» (latencia percibida y streaming). No hay en el texto un apartado de pipeline STT/TTS genérico que mover al núcleo, solo esa lección.",
 "- **22.10** (969): volátil con data-nivel=profundidad (decisión del autor); sin lectura adicional.",
 "- **8.8** (1.470): se parte, mayoría núcleo. Volátil: solo «Caching como capa externa: proxies transparentes» y su nota. El caching de prefijo ya está en 15.4b/c (tabla Anthropic ~90 % / OpenAI ~50 %): se deja con enlace. La caché semántica (con el caso de HyperRAG y el matiz 2026-12) es diseño: núcleo. El bloque «Laboratorio de errores — Prompt engineering» (casos P-1 a P-4) cae dentro de esta unidad por posición.",
 "- **5.7f** (647): núcleo (era del volátil en la lista del encargo; se retira). **16.x** (2.182): núcleo, pero la unidad arrastra el «Laboratorio de errores — Módulo 3» (casos 3-1 y 3-2, con código Ollama) tras el pie de navegación del Cap. 16: al partir hay que separarlo del volátil. **A.1** (476): núcleo; los precios de la calculadora y del ejemplo llevan `data-vida`.",
 ]
L += ["\n## Pendiente antes de mover (lectura del cuerpo, sellos y data-vida)\n", "| N.º | Unidad | Etiqueta | Pendiente |", "|---|---|---|---|"]
for u in salida:
    for x in u["pendiente"]: L.append(f'| {u["numero"] or "—"} | {u["titulo"][:50]} | {u["etiqueta"]} | {x} |')
L += ["\n## Destino sugerido en volatil/ (un archivo por tema; la fecha va dentro, no en el nombre)\n"]
dd = collections.defaultdict(list)
for u in salida:
    if u["destino"]: dd[u["destino"]].append(u["numero"] or u["titulo"][:25])
L += [f"- `volatil/{k}.html`: " + ", ".join(v) for k, v in dd.items()]
L += ["\n## Volátil propuesto\n", "| N.º | Unidad | Cap. | Sello | Palabras | Razón |", "|---|---|---|---|---|---|"]
for u in salida:
    if u["etiqueta"] == "volátil": L.append(f'| {u["numero"] or "—"} | {u["titulo"][:55]} | {u["capitulo"]} | {" ".join(u["sellos"])} | {u["palabras"]} | {u["razon"]} |')
L += ["\n## Se parten por dentro\n", "| N.º | Unidad | Cap. | Sello | Palabras |", "|---|---|---|---|---|"]
for u in salida:
    if u["etiqueta"] == "se parte por dentro": L.append(f'| {u["numero"]} | {u["titulo"][:55]} | {u["capitulo"]} | {" ".join(u["sellos"])} | {u["palabras"]} |')
L += ["\n## Pares duplicados del encargo (a decidir por el autor)\n"]
for k, v in par_info.items(): L.append(f"- **{k}**: " + "; ".join(f'{x["numero"]} «{(x["titulo"] or "NO ENCONTRADA")[:50]}» ({x["palabras"]} pal.)' for x in v))
L += ["\n## Menciones del AI Act (unidades con ≥3)\n"] + [f'- {a["numero"] or "—"} {a["titulo"]} ({a["capitulo"]}): {a["menciones"]}' for a in aia]
L += ["\n## Títulos repetidos detectados automáticamente\n"] + ([f"- {v}" for v in dups.values()] or ["- ninguno"])
L += ["\n## Bloques de texto ≥ 400 palabras (no se editan sin aprobación)\n"] + [f'- `{b["fragmento"]}` <{b["etiqueta"]}> id={b["id"]} clase={b["clase"]}: {b["palabras"]} palabras' for b in largos]
(raiz / "manual/informes/f5-manifiesto.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(obj["resumen"], ensure_ascii=False)); print("avisos:", sum(len(u["avisos"]) for u in salida), "| largos:", len(largos), "| títulos repetidos:", len(dups))
