"""Construye el manual desde manual/src/orden.txt (núcleo) y manual/src/volatil/<tema>/ (páginas volátiles).
  python -I manual/build.py [salida.html]            → modo externo (F2): index.html + css/ + js/ + volatil/ junto a la salida
  python -I manual/build.py salida.html --completo   → UN solo archivo con núcleo y volátil en su sitio (manual/src/completo/posiciones.json)
  python -I manual/build.py salida.html --inline     → reintegra CSS/JS inline del núcleo; con --verify compara con v189 (SHA-256)
F5: los enlaces '#id' se escriben siempre igual en los fragmentos; el build los reescribe entre archivos según dónde viva el id.
El build también deduce y comprueba las dependencias de cada página volátil (CSS de widgets, funciones de onclick)."""
import sys, hashlib, pathlib, json, shutil, re
raiz = pathlib.Path(__file__).resolve().parent; src = raiz / "src"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
completo = "--completo" in sys.argv          # archivo único: núcleo + volátil en su sitio, enlaces como anclas internas
inline = "--inline" in sys.argv or completo
out = pathlib.Path(args[0]) if args else raiz.parent / "build" / "index.html"
ext = {e["fragmento"]: e for e in json.loads((src / "externos.json").read_text("utf-8"))} if (src / "externos.json").exists() else {}
ed = json.loads((src / "edicion.json").read_text("utf-8")) if (src / "edicion.json").exists() else None
orden_n = [l for l in (src / "orden.txt").read_text("utf-8").splitlines() if l.strip()]
ID_RE = re.compile(r'\sid="([^"]+)"')
# ---------- cifras de tiempo (F5): las calcula el build, no se teclean ----------
import html as _html
def _palabras(t):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S); t = re.sub(r"<[^>]+>", " ", t)
    return len(re.findall(r"\S+", _html.unescape(t)))
def _fmt_t(min_):                    # tiempo de lectura de un capítulo: múltiplos de 5 min; «2 h 20 min» a partir de 90 min
    m = max(5, int(round(min_ / 5.0)) * 5)
    if m < 90: return "%d min" % m
    h, r = divmod(m, 60); return "%d h %02d min" % (h, r) if r else "%d h" % h
def _fmt_h(min_):                    # horas redondeadas a la media hora más cercana, con coma decimal
    h = round(min_ / 30) / 2; return str(int(h)) if h == int(h) else ("%.1f" % h).replace(".", ",")
dur = json.loads((src / "duraciones.json").read_text("utf-8")) if (src / "duraciones.json").exists() else None
cifras = {}
def calcular_cifras(orden_nucleo, temas_vol):
    """minutos de cada capítulo = minutos declarados por el autor × (palabras que quedan ÷ palabras de v189 del capítulo): el ritmo de lectura
    implícito de cada capítulo se conserva. completo = suma de minutos declarados; núcleo = sin el volátil; modo núcleo = además sin las secciones de profundidad."""
    pal = {}; 
    for n in orden_nucleo:
        c = dur["fragmentos"].get(n)
        if c: w = _palabras((src / "frag" / n).read_text("utf-8")); d = pal.setdefault(c[0], {"nuc": 0, "modo": 0, "vol": 0}); d["nuc"] += w; d["modo"] += 0 if c[1] else w
    for t in temas_vol.values():
        for n, cont in t["frs"]:
            c = dur["fragmentos"].get(n)
            if c: pal.setdefault(c[0], {"nuc": 0, "modo": 0, "vol": 0})["vol"] += _palabras(cont)
    res = {"capitulos": {}, "modulos": {}, "volatil": {}}
    for c, d in dur["capitulos"].items():
        if "min" not in d: continue
        base = d["palabras_v189"]; p = pal.get(c, {"nuc": 0, "modo": 0, "vol": 0}); m_ = max(d["min"], base / dur.get("ritmo_ppm", 1e9))   # v191: nunca por debajo de lo que permiten las palabras
        res["capitulos"][c] = {"completo": m_, "nucleo": m_ * p["nuc"] / base, "modo_nucleo": m_ * p["modo"] / base, "volatil": m_ * p["vol"] / base, "palabras": p}
    for mod, caps in dur["modulos"].items():
        res["modulos"][mod] = {k: sum(res["capitulos"][c][k] for c in caps if c in res["capitulos"]) for k in ("completo", "nucleo", "modo_nucleo")}
    return res, pal
# ---------- núcleo ----------
def _bytes(n, ruta):
    b = ruta.read_bytes()
    if inline and n in ext:
        e = ext[n]; b = e["abre"].encode() + (src / e["ruta"]).read_bytes() + e["cierra"].encode()
    return b
def montar_completo():
    """Archivo único: cada pieza volátil vuelve a su sitio. Las remisiones y los avisos breves del núcleo desaparecen (el contenido está ahí);
    los «← volver a §…» sobran. La cabecera del Cap. 16 es la original de v189."""
    pos = json.loads((src / "completo" / "posiciones.json").read_text("utf-8"))
    pref = lambda n: (lambda m: int(m.group(1)) if m else None)(re.match(r"(\d{4})_", n))
    texto = {n: (src / "frag" / n).read_text("utf-8") for n in orden_n}
    for n, c in pos["_cabeceras"].items(): texto[n] = (src / "completo" / c).read_text("utf-8")
    core_pref = {pref(n): n for n in orden_n if pref(n) is not None}
    STUB = re.compile(r'<p class="vida-enlace">.*?</p>\n?', re.S)
    AVISO = re.compile(r'<div class="aviso-ejemplos".*?</div>\n?', re.S)
    piezas = []   # (prefijo, tema, nombre, texto)
    for t in sorted(p for p in (src / "volatil").iterdir() if p.is_dir()):
        for n in (t / "orden.txt").read_text("utf-8").split():
            clave = "%s/%s" % (t.name, n)
            if "omitir" in pos.get(clave, {}): continue
            piezas.append((pref(n), t.name, n, (t / n).read_text("utf-8"), pos.get(clave, {})))
    sust = {}; despues = {}; avisos = {}
    for p_, tema, n, c, esp in piezas:
        c = re.sub(r'<p><a href="#[^"]+">← volver[^<]*</a></p>\n?', "", c)
        if "aviso" in esp: avisos.setdefault(esp["aviso"], []).append((tema, n, c)); continue
        if "sustituye" in esp: sust.setdefault(esp["sustituye"], []).append((tema, n, c)); continue
        if p_ in core_pref and STUB.search(texto[core_pref[p_]]): sust.setdefault(core_pref[p_], []).append((tema, n, c)); continue
        menores = [q for q in core_pref if q < (p_ or 0)]
        assert menores, "sin sitio para " + n
        despues.setdefault(core_pref[max(menores)], []).append((p_, tema, n, c))
    trozos = []; usados = set()
    for n in orden_n:
        t = texto[n]
        if n in sust:   # las remisiones se sustituyen por la pieza (la que contiene el id al que apunta, y las demás en orden)
            lista = list(sust[n]); stubs = list(STUB.finditer(t))
            assert stubs, "sin remisión en " + n
            bloques = []
            for m in stubs:
                ids = re.findall(r'href="(?:[^"#]*)#([^"]+)"', m.group(0)); mio = [x for x in lista if any(('id="%s"' % i) in x[2] for i in ids)]
                bloques.append(mio); lista = [x for x in lista if x not in mio]
            bloques[0] += lista   # piezas sin id enlazado: tras la primera remisión, en orden
            out_, ult = "", 0
            for m, bl in zip(stubs, bloques):
                out_ += t[ult:m.start()] + "".join(c if c.endswith("\n") else c + "\n" for _, _, c in bl); ult = m.end()
            t = out_ + t[ult:]
        t = STUB.sub("", t)
        for clave, lista in avisos.items():
            for m in AVISO.finditer(t):
                if clave in re.sub(r"<[^>]+>", "", m.group(0)):
                    t = t[:m.start()] + "".join(c if c.endswith("\n") else c + "\n" for _, _, c in lista) + t[m.end():]; usados.add(clave); break
        t = AVISO.sub("", t)
        t = re.sub(r'href="volatil/[\w-]+\.html#', 'href="#', t)   # enlaces a páginas volátiles escritos a mano → anclas internas
        for a_, b_ in pos.get("_textos", {}).get(n, []):
            assert t.count(a_) == 1, "texto no encontrado una vez en %s: %s" % (n, a_[:60])
            t = t.replace(a_, b_)
        b = t.encode("utf-8")
        if inline and n in ext and n not in pos["_cabeceras"]:
            e = ext[n]; b = e["abre"].encode() + (src / e["ruta"]).read_bytes() + e["cierra"].encode()
        trozos.append(b)
        for p_, tema, nn, c in sorted(despues.get(n, []), key=lambda x: (x[0], x[2])):
            bb = c.encode("utf-8")
            if nn in ext: e = ext[nn]; bb = e["abre"].encode() + (src / e["ruta"]).read_bytes() + e["cierra"].encode()
            trozos.append(bb if bb.endswith(b"\n") else bb + b"\n")
    assert usados == set(avisos), "avisos sin sitio: %s" % (set(avisos) - usados)
    return trozos
if completo: trozos = montar_completo()
else:
    trozos = []
    for n in orden_n: trozos.append(_bytes(n, src / "frag" / n))
datos = b"".join(trozos)
if ed:
    txt = datos.decode("utf-8")
    ini = txt.index('<div class="chapter-header cglos" id="glosario">'); fin = txt.index('<div class="chapter-header', ini + 50)
    n_term = txt[ini:fin].count('class="gterm"')
    for k, v in {"VERSION": ed["version"], "EDICION_MES": ed["mes"], "EDICION_CORTA": ed["mes_corto"], "N_TERMINOS": str(n_term)}.items():
        txt = txt.replace("{{" + k + "}}", v)
    assert not re.search(r"\{\{(VERSION|EDICION_MES|EDICION_CORTA|N_TERMINOS)\}\}", txt), "quedan plantillas sin resolver"
    datos = txt.encode("utf-8")
# ---------- volátil: lectura de temas ----------
vol = src / "volatil"; temas = {}
if vol.exists():
    for t in sorted(p for p in vol.iterdir() if p.is_dir()):
        meta = json.loads((t / "tema.json").read_text("utf-8"))
        frs = [(n, (t / n).read_text("utf-8")) for n in (t / "orden.txt").read_text("utf-8").split()]
        temas[meta["tema"]] = {"meta": meta, "frs": frs, "ids": set(i for _, c in frs for i in ID_RE.findall(c))}
id_tema = {}
for k, v in temas.items():
    for i in v["ids"]:
        assert i not in id_tema, "id duplicado entre temas volátiles: " + i
        id_tema[i] = k
nuc_txt = datos.decode("utf-8")
# cifras de tiempo y etiquetas derivadas (F5)
if dur:
    cifras, _pal = calcular_cifras(orden_n, temas)
    rep = {}
    for c, d in cifras["capitulos"].items():
        rep["MIN_NUCLEO_" + c.upper()] = str(max(1, round(d["completo" if completo else "nucleo"])))
        rep["T_" + c.upper()] = _fmt_t(d["completo" if completo else "nucleo"])
    for mod, d in cifras["modulos"].items():
        rep["H_M%s_COMPLETO" % mod] = _fmt_h(d["completo"]); rep["H_M%s_NUCLEO" % mod] = _fmt_h(d["nucleo"]); rep["H_M%s_MODO" % mod] = _fmt_h(d["modo_nucleo"])
    for r_, v_ in dur.get("rutas", {}).items():   # rutas de lectura del Módulo 0: horas de lectura y semanas a 1,5–3 h/semana
        m_ = sum(cifras["capitulos"]["cap%s" % i]["completo"] for i in v_["caps"]) + sum(dur["apendices"][x] / dur["ritmo_ppm"] for x in v_["apendices"])
        rep["H_RUTA_" + r_] = _fmt_h(m_); rep["S_RUTA_" + r_] = "%d–%d" % (int(m_ / 60 / 3 + .5), int(m_ / 60 / 1.5 + .5))
    _h14 = sum(d["completo"] for d in cifras["modulos"].values()) / 60   # horas de los Módulos 1–4 → meses a 1,5–3 h/semana; íntegro = + 4–8 semanas de Módulos 5 y 6 (texto de «Gestión del tiempo»)
    rep["MESES_M14"] = "%d–%d" % (int(_h14 / 3 / 4.345 + .5), int(_h14 / 1.5 / 4.345 + .5)); rep["MESES_TOTAL"] = "%d–%d" % (int(_h14 / 3 / 4.345 + 4 / 4.345 + .5), int(_h14 / 1.5 / 4.345 + 8 / 4.345 + .5))
    rep["H_M14_COMPLETO"] = _fmt_h(sum(d["completo"] for d in cifras["modulos"].values()))
    for k, v in rep.items(): nuc_txt = nuc_txt.replace("{{" + k + "}}", v)
    assert not re.search(r"\{\{(MIN_NUCLEO_\w+|T_CAP\d+[BC]?|H_M\d_\w+|H_M14_\w+|[HS]_RUTA_\w+|MESES_\w+)\}\}", nuc_txt), "quedan cifras sin resolver"
    for tema, v in temas.items():   # minutos del material volátil de cada tema, por el ritmo de cada capítulo de origen
        m_ = 0.0; sin = []
        for n, cont in v["frs"]:
            c = dur["fragmentos"].get(n)
            if not c: sin.append(n); continue
            if c[0] in cifras["capitulos"]: m_ += cifras["capitulos"][c[0]]["completo"] * _palabras(cont) / dur["capitulos"][c[0]]["palabras_v189"]
            else: sin.append(n)
        cifras["volatil"][tema] = {"minutos": m_, "sin_ritmo": sin}
# etiqueta «⚡ Alta caducidad» de los capítulos del TOC: derivada de los sellos «caduca rápido» que hay dentro del capítulo (en el núcleo)
BADGE = '<span style="background:#fef9c3;color:#854d0e;padding:1px 6px;border-radius:4px;font-size:.72rem;margin-left:6px;">⚡ Alta caducidad</span>'
manual_pend = set(json.loads((src / "caducidad-pendiente.json").read_text("utf-8"))["conservar"]) if (src / "caducidad-pendiente.json").exists() else set()
def _region(txt, i):
    m = re.search(r'<div class="chapter-header[^>]*id="%s"' % re.escape(i), txt)
    if not m: return None
    n = re.search(r'<div class="chapter-header', txt[m.end():]); return txt[m.start(): m.end() + (n.start() if n else len(txt))]
def toc_etiquetas(txt):
    def f(m):
        i = m.group(2); reg = _region(txt, i)
        if reg is None: return m.group(0)
        tiene = bool(re.search(r"caduca r[aá]pido", re.sub(r'<p class="vida-enlace">.*?</p>', "", reg, flags=re.S))); rest = m.group(3)
        hay = BADGE in rest
        if hay and not tiene and i not in manual_pend: rest = rest.replace(BADGE, "")
        elif tiene and not hay: rest = BADGE + rest
        elif hay and not tiene: print("AVISO: badge manual sin sello en #%s (en caducidad-pendiente.json)" % i)
        return m.group(1) + rest
    return re.sub(r'(<div class="toc-item"[^>]*><a href="#((?:cap\d+[bc]?|apendice-[\w-]+))">.*?</a>)(.*?)(?=</div>)', f, txt, flags=re.S)
nuc_txt = toc_etiquetas(nuc_txt); datos = nuc_txt.encode("utf-8")
ids_nucleo = set(ID_RE.findall(nuc_txt))
if completo:
    todos = ID_RE.findall(nuc_txt); dup = sorted({i for i in todos if todos.count(i) > 1})
    assert not dup, "ids duplicados en el archivo único: %s" % dup[:10]
else:
    assert not (set(id_tema) & ids_nucleo), "id presente a la vez en núcleo y volátil: %s" % sorted(set(id_tema) & ids_nucleo)

def reescribir_nucleo(t):          # '#id' que vive en un tema volátil → volatil/tema.html#id
    return re.sub(r'(href\s*[=:]\s*["\'])#([^"\']+)(["\'])', lambda m: m.group(1) + ("volatil/%s.html" % id_tema[m.group(2)] if m.group(2) in id_tema else "") + "#" + m.group(2) + m.group(3), t)
def reescribir_volatil(t, tema):   # en una página volátil: local → '#id'; núcleo → ../index.html#id; otro tema → otro.html#id
    def f(m):
        i = m.group(2); d = id_tema.get(i)
        if d == tema: return m.group(0)
        if d: return m.group(1) + "%s.html#%s" % (d, i) + m.group(3)
        if i in ids_nucleo: return m.group(1) + "../index.html#" + i + m.group(3)
        return m.group(0)
    return re.sub(r'(href\s*=\s*["\'])#([^"\']+)(["\'])', f, t)

datos = (nuc_txt if completo else reescribir_nucleo(nuc_txt)).encode("utf-8")
out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(datos)
# ---------- copia de css/js y reescritura en los JS (índice temático) ----------
if not inline:
    for d in ("css", "js"):
        if (src / d).exists():
            if (out.parent / d).exists(): shutil.rmtree(out.parent / d)
            shutil.copytree(src / d, out.parent / d)
    for p in (out.parent / "js").rglob("*.js"):
        s = p.read_text("utf-8"); r = reescribir_nucleo(s)
        if r != s: p.write_text(r, "utf-8")
# ---------- páginas volátiles ----------
CSS_WID = {p.name: set(re.findall(r"#([A-Za-z][\w-]*)", re.sub(r"/\*.*?\*/", "", p.read_text("utf-8"), flags=re.S))) for p in sorted((src / "css/widgets").glob("*.css"))}
def globales_js(texto): return set(re.findall(r"function\s+([A-Za-z_$][\w$]*)", texto)) | set(re.findall(r"window\.([A-Za-z_$][\w$]*)\s*=", texto))
INFRA_JS = ["js/core/00-almacen.js", "js/core/50-progreso-lectura.js", "js/core/55-abrir-destino.js", "js/core/57-modo-lectura.js"]
errores = []
for tema, v in ({} if completo else temas).items():
    meta = v["meta"]; cuerpo = ""; css_inc = []; js_inc = list(INFRA_JS)
    for n, c in v["frs"]:
        c = re.sub(r'((?:href|src)=")((?:css|js)/)', r"\1../\2", c)
        for m in re.finditer(r'(?:href|src)="\.\./((?:css|js)/[^"]+)"', c):
            (css_inc if m.group(1).endswith(".css") else js_inc).append(m.group(1))
        cuerpo += reescribir_volatil(c, tema) + ("" if c.endswith("\n") else "\n")
    ids_pag = v["ids"]
    for css, ids in CSS_WID.items():   # dependencias de CSS deducidas de los ids presentes
        ruta = "css/widgets/" + css
        if ids & ids_pag and ruta not in css_inc: css_inc.append(ruta)
    css_inc = sorted(set(css_inc), key=lambda r: (not r.startswith("css/widgets"), r))
    # funciones globales de onclick/onchange...: deben estar definidas por algún script de la página
    usadas = set(re.findall(r'\son[a-z]+="\s*(?:return\s+)?([A-Za-z_$][\w$]*)\(', cuerpo))
    definidas = set()
    for j in js_inc: definidas |= globales_js((src / j).read_text("utf-8"))
    definidas |= globales_js("\n".join(re.findall(r"<script>(.*?)</script>", cuerpo, re.S)))
    for fn in sorted(usadas - definidas - {"event", "this", "alert", "confirm"}): errores.append("%s: el HTML llama a %s() y ningún script de la página la define" % (tema, fn))
    cv = cifras.get("volatil", {}).get(tema); metaline = ""
    if cv:
        etiquetas = sorted({("Cap. " + dur["fragmentos"][n][0][3:]) if n in dur["fragmentos"] else "apéndices" for n in cv["sin_ritmo"]})
        extra = " (sin contar %s: no tienen tiempo declarado)" % ", ".join(etiquetas) if etiquetas else ""
        mins = ("≈ %d min de lectura" % round(cv["minutos"])) if cv["minutos"] >= 0.5 else "tiempo de lectura no declarado"
        metaline = '<div class="chapter-meta" style="color:var(--muted);border-top:1px solid var(--border);margin:8px 0 14px;padding-top:10px;"><span>⏱ %s%s</span><span>🎯 %s</span><span>📋 Prerrequisito: %s</span></div>\n' % (mins, extra if cv["minutos"] >= 0.5 else "", meta.get("publico", ""), meta.get("prerrequisito", ""))
    rev = meta["revision"]; rev_txt = "pendiente de verificar" if rev == "pendiente" else rev
    links = "".join('<link rel="stylesheet" href="../%s">\n' % c for c in css_inc) + '<link rel="stylesheet" href="../css/parche-v146-contraste-widgets-oscuros.css">\n'
    scripts_pie = "".join('<script src="../%s"></script>\n' % j for j in js_inc[1:] if j not in cuerpo)
    pag = ('<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8"/>\n<meta content="width=device-width, initial-scale=1.0" name="viewport"/>\n<title>%s · Comprender la IA</title>\n'
           '<link rel="stylesheet" href="../css/base.css">\n%s</head>\n<body>\n<script src="../js/core/00-almacen.js"></script>\n'
           '<div class="topbar"><span class="topbar-title"><a href="../index.html">← Comprender la IA</a> · material de vigencia corta</span>'
           '<button class="modo-btn" id="btn-modo" title="Alterna entre el núcleo obligatorio y el manual completo">📖 Núcleo</button>'
           '<button aria-label="Cambiar entre tema claro y oscuro">🌙</button></div>\n'
           '<div id="prog" style="position:sticky;top:45px;z-index:99;height:4px;background:var(--border);"><div id="prog-fill" style="height:100%%;background:var(--accent);width:0%%;transition:width .3s;"></div></div>\n'
           '<div class="container">\n<h1 style="font-size:1.8rem;">%s%s</h1>\n<p><em>%s</em></p>\n%s<p><strong>Revisión: %s.</strong> Edición %s.</p>\n%s</div>\n%s</body>\n</html>\n'
           ) % (meta["titulo"], links, meta["titulo"], (BADGE if re.search(r"caduca r[aá]pido", cuerpo) else ""), meta["descripcion"], metaline, rev_txt, ed["mes"] if ed else "", cuerpo, scripts_pie)
    (out.parent / "volatil").mkdir(exist_ok=True); (out.parent / "volatil" / (tema + ".html")).write_text(pag, "utf-8")
    print("volátil →", tema + ".html", len(pag), "bytes | css:", [c.split("/")[-1] for c in css_inc if "widgets" in c], "| js:", [j.split("/")[-1] for j in js_inc[4:]])
if dur: (out.parent / "cifras.json").write_text(json.dumps(cifras, ensure_ascii=False, indent=1), "utf-8")
if errores: print("\n".join("ERROR " + e for e in errores)); sys.exit(2)
h = hashlib.sha256(datos).hexdigest(); print(len(trozos), "fragmentos →", out, len(datos), "bytes", h, "(inline)" if inline else "(externo)")
if "--verify" in sys.argv:
    esperado = (raiz.parent / "tests" / "baseline" / "index.v189.sha256").read_text().split()[0]
    print("OK idéntico a v189" if h == esperado else "FALLA: no coincide con v189"); sys.exit(0 if h == esperado else 1)
