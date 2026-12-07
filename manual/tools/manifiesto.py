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
VOLATIL = {"A.1","A.2","A.3","D.1","15.4b","15.4c","8.8","2.4b","9.5","15.6",*rango("5.7","bcdefg"),"22.2","22.4","22.6","22.7","21.8","21.11","D.2","13.11","13.14"}
VOLATIL_CAP = {16}
NUCLEO_CAP = {0, 1, 2, 3, 4, 5}; NUCLEO = {"D.3"}
MIXTO = {"5.5","9.1","6.10","13.3","15.3","3.4","3.5"}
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
    razon = []
    if n in VOLATIL: etiqueta = "volátil"; razon.append("lista del encargo")
    elif c in VOLATIL_CAP: etiqueta = "volátil"; razon.append("Cap. 16 completo (encargo)")
    elif n in MIXTO: etiqueta = "se parte por dentro"; razon.append("lista del encargo")
    elif n in NUCLEO or (c in NUCLEO_CAP): etiqueta = "núcleo"; razon.append("Cap. 0–5 o D.3 (encargo)")
    elif rapido: etiqueta = "volátil"; razon.append("sello «caduca rápido»")
    else: etiqueta = "núcleo"; razon.append("por defecto")
    avisos = []
    if rapido and etiqueta == "núcleo": avisos.append("tiene sello «caduca rápido» pero el encargo lo deja en núcleo")
    if rapido and etiqueta == "volátil" and "sello" not in " ".join(razon): razon.append("y sello «caduca rápido»")
    if etiqueta == "volátil" and not rapido and n in VOLATIL: avisos.append("en la lista de volátil pero sin sello «caduca rápido»")
    if etiqueta == "núcleo" and u["senal_volatil"] >= 15 and u["palabras"] > 150: avisos.append(f"densidad de señales volátiles alta ({u['senal_volatil']}/1000 palabras): ¿mixta?")
    if etiqueta == "volátil" and n is None and "Cap. 16" in razon[0]: avisos.append("unidad sin número dentro del Cap. 16 que quizá no es regulación (checkpoint, encabezado de parte…)")
    if u["nivel_lectura"] == "profundidad": razon.append("data-nivel=profundidad")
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
