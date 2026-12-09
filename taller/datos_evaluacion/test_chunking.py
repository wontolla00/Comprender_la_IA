"""Test de chunking sobre el banco normalizado (por defecto solo la fuente B).
Uso:  python test_chunking.py [B|A|AB]        STUB=1 -> codificador falso (solo prueba de humo)
Qué hace: MISMO corpus, MISMAS preguntas, MISMOS modelos; lo único que cambia es cómo se trocean los documentos.
Para cada estrategia de troceo mide, solo con pregunta y corpus en el mismo idioma:
  - hechos intactos: % de preguntas cuyos hechos caben ENTEROS en algún trozo (techo de lo que cualquier buscador puede lograr con ese troceo)
  - acierto estricto top1/top3: el trozo recuperado contiene ENTEROS todos los hechos que la pregunta necesita
  - acierto laxo top1 (el de test_recuperacion.py): basta con que el trozo toque el hecho (cuenta como acierto un hecho partido por la mitad; sobreestima los trozos pequeños)
  - acierto de documento top3
  - coste: nº de trozos y palabras medias que entran en el contexto con top3 (trozos grandes acierta más fácil pero gasta más contexto)
  - AUC de detección de preguntas sin respuesta (C1 generales, C2 cercanas)
Cortes: por longitud de documento (medio, largo) y por tipo de pregunta (dos-hechos, cifra, resto). Los documentos cortos (<50 palabras) caben en un trozo en casi todas las estrategias: no informan sobre el troceo, se reportan aparte.
Distancia = coseno. Nada se corrige: es una medición. Datos sintéticos. Un solo conjunto de datos y una sola ejecución: las diferencias menores que el IC95 no son concluyentes."""
import json, re, sys, os, pathlib, numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
LANGS = ("en", "es", "fr")
MODELOS = [("all-MiniLM-L6-v2", "", ""), ("intfloat/multilingual-e5-small", "query: ", "passage: ")]

def palabras(t): return list(re.finditer(r"\S+", t))

def ventana(tam, paso):
    def f(texto):
        pal = palabras(texto); out = []; i = 0
        while True:
            seg = pal[i:i + tam]
            if not seg: break
            out.append((seg[0].start(), seg[-1].end()))
            if i + tam >= len(pal): break
            i += paso
        return out
    return f

def frases_spans(texto):
    out = []; ini = 0
    for m in re.finditer(r"(?<=[.!?])\s+", texto):
        out.append((ini, m.start())); ini = m.end()
    if ini < len(texto.rstrip()): out.append((ini, len(texto.rstrip())))
    return out

def por_frases(objetivo, solape):
    def f(texto):
        fr = frases_spans(texto); out = []; i = 0
        while i < len(fr):
            j = i; n = 0
            while j < len(fr):
                w = len(texto[fr[j][0]:fr[j][1]].split())
                if n and n + w > objetivo: break
                n += w; j += 1
            out.append((fr[i][0], fr[j - 1][1]))
            if j >= len(fr): break
            i = max(i + 1, j - solape)
        return out
    return f

def entero(texto): return [(0, len(texto.rstrip()))]

ESTRATEGIAS = [
    ("V50 (50/40)", ventana(50, 40)), ("V100 (100/80)", ventana(100, 80)),
    ("V150 (150/120) [base]", ventana(150, 120)), ("V250 (250/200)", ventana(250, 200)), ("V400 (400/320)", ventana(400, 320)),
    ("V150 sin solape (150/150)", ventana(150, 150)), ("V150 solape 50% (150/75)", ventana(150, 75)),
    ("F60 frases ~60", por_frases(60, 0)), ("F150 frases ~150", por_frases(150, 0)), ("F150 frases ~150 +1 frase de solape", por_frases(150, 1)),
    ("DOC documento entero", entero),
]

def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    ph = k / n; den = 1 + z * z / n; c = (ph + z * z / (2 * n)) / den
    h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)

def auc(a, b): return float(np.mean([x < y for x in a for y in b])) if a and b else float("nan")

class Falso:
    def encode(self, textos, normalize_embeddings=True, **kw):
        M = np.zeros((len(textos), 256))
        for i, t in enumerate(textos):
            for w in re.findall(r"\w+", t.lower()): M[i, hash(w) % 256] += 1
        return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)

def tipo_corte(q): return "dos-hechos" if q["type"] == "dos-hechos" else ("cifra" if q["type"] == "cifra" else "resto")

def evaluar(fuente, modo, datos, lang, modelo, mnombre, qp, dp, salida):
    docs = {d["doc_id"]: d for d in datos["documents"] if lang in d["text"]}
    preg = [q for q in datos["answerable"] if not q["excluir"] and q["doc_id"] in docs]
    un = [u for u in datos["unanswerable"] if not u["excluir"]]
    Qa = modelo.encode([qp + q["text"][lang] for q in preg], normalize_embeddings=True)
    Qg = modelo.encode([qp + u["text"][lang] for u in un if u["group"] == "C1"], normalize_embeddings=True)
    Qc = modelo.encode([qp + u["text"][lang] for u in un if u["group"] == "C2"], normalize_embeddings=True)
    # spans de hechos, solo literales (los que no se encuentran se omiten, igual que en test_recuperacion.py)
    spans = {}
    for qi, q in enumerate(preg):
        d = docs[q["doc_id"]]; sp = []; ok = True
        for fid in q["fact_ids"]:
            f = next((x for x in d["facts"] if x["fact_id"] == fid), None)
            p = d["text"][lang].find(f["text"][lang]) if f and lang in f["text"] else -1
            if p < 0: ok = False; break
            sp.append((p, p + len(f["text"][lang])))
        if ok and sp: spans[qi] = sp
    cortes = {"todos": lambda q, d: True, "documentos medios": lambda q, d: d["length"] == "medium", "documentos largos": lambda q, d: d["length"] == "long",
              "documentos cortos": lambda q, d: d["length"] == "short", "dos-hechos": lambda q, d: tipo_corte(q) == "dos-hechos",
              "cifra": lambda q, d: tipo_corte(q) == "cifra"}
    for enom, ef in ESTRATEGIAS:
        items = []
        for d in docs.values():
            for (s, e) in ef(d["text"][lang]): items.append((d["doc_id"], s, e, d["text"][lang][s:e]))
        E = modelo.encode([dp + it[3] for it in items], normalize_embeddings=True)
        D = 1 - Qa @ E.T; orden = np.argsort(D, axis=1)
        pal_medias = np.mean([len(it[3].split()) for it in items])
        res = {c: dict(n=0, intactos=0, s1=0, s3=0, l1=0, d3=0, ctx=[]) for c in cortes}
        for qi, q in enumerate(preg):
            if qi not in spans: continue
            d = docs[q["doc_id"]]; sp = spans[qi]; top = list(orden[qi, :3])
            def estricto(j): it = items[j]; return it[0] == q["doc_id"] and all(it[1] <= s and e <= it[2] for s, e in sp)
            def laxo(j): it = items[j]; return it[0] == q["doc_id"] and any(it[1] < e and it[2] > s for s, e in sp)
            intacto = any(estricto(j) for j in range(len(items)) if items[j][0] == q["doc_id"])
            for c, cf in cortes.items():
                if not cf(q, d): continue
                r = res[c]; r["n"] += 1; r["intactos"] += intacto; r["s1"] += estricto(top[0]); r["s3"] += any(estricto(j) for j in top)
                r["l1"] += laxo(top[0]); r["d3"] += any(items[j][0] == q["doc_id"] for j in top); r["ctx"].append(sum(len(items[j][3].split()) for j in top))
        dm = [float(D[qi, orden[qi, 0]]) for qi in spans]
        dg = list((1 - Qg @ E.T).min(axis=1)); dc = list((1 - Qc @ E.T).min(axis=1))
        for c, r in res.items():
            n = r["n"]
            if n == 0: continue
            f = lambda k: f"{100*k/n:.0f}% [{wilson(k,n)[0]:.0f}-{wilson(k,n)[1]:.0f}]"
            extra = f" | AUC C1 {auc(dm, dg):.2f} C2 {auc(dm, dc):.2f}" if c == "todos" else ""
            linea = (f"{fuente}/{modo} | {mnombre.split('/')[-1]} | {lang} | {enom} | corte: {c} | n={n} trozos={len(items)} (~{pal_medias:.0f} pal) | "
                     f"intactos {f(r['intactos'])} | estricto top1 {f(r['s1'])} top3 {f(r['s3'])} | laxo top1 {f(r['l1'])} | doc top3 {f(r['d3'])} | "
                     f"contexto top3 ~{np.mean(r['ctx']):.0f} pal{extra}")
            print(linea); salida.append(linea)

if __name__ == "__main__":
    fuentes = sys.argv[1] if len(sys.argv) > 1 else "B"
    salida = ["fuente/modo | modelo | idioma | estrategia | corte | n | acierto (IC95) | contexto | AUC"]
    for nombre in fuentes:
        datos = json.loads((AQUI / f"corpus_{nombre}.json").read_text(encoding="utf-8"))
        for mn, qp, dp in (MODELOS if not os.environ.get("STUB") else [("stub", "", "")]):
            try:
                if os.environ.get("STUB"): m = Falso()
                else:
                    from sentence_transformers import SentenceTransformer
                    m = SentenceTransformer(mn)
            except Exception as e:
                print(f"{mn}: NO SE PUDO PROBAR ({type(e).__name__}: {str(e)[:100]})"); continue
            ids = {d["doc_id"] for d in datos["documents"] if all(l in d["text"] for l in LANGS)}
            comun = {"documents": [d for d in datos["documents"] if d["doc_id"] in ids], "answerable": [q for q in datos["answerable"] if q["doc_id"] in ids], "unanswerable": datos["unanswerable"]}
            for lang in LANGS: evaluar(nombre, "comun", comun, lang, m, mn, qp, dp, salida)
            evaluar(nombre, "todos-en", datos, "en", m, mn, qp, dp, salida)   # incluye los 6 documentos largos que solo existen en inglés
    salida.append("\nLectura: IC95 entre corchetes. 'intactos' = techo del troceo (hechos enteros en algún trozo). 'estricto' exige hechos enteros en el trozo recuperado; "
                  "'laxo' es la métrica anterior (cuenta hechos cortados). Trozos grandes aciertan más fácil pero gastan más contexto. Datos sintéticos, una ejecución.")
    (AQUI / ("resultados_chunking_STUB.txt" if os.environ.get("STUB") else "resultados_chunking.txt")).write_text("\n".join(salida), encoding="utf-8")
