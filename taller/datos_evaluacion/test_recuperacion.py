"""Test de recuperación sobre los bancos normalizados (corpus_A.json, corpus_B.json).
Uso:  python test_recuperacion.py [A|B|AB]     (por defecto AB)      · con STUB=1 usa un codificador falso (solo prueba de humo)
Qué hace: trocea cada documento con la MISMA regla (ventanas de 150 palabras, paso 120), indexa los trozos en cada idioma disponible,
y para cada modelo de embeddings y cada combinación idioma-pregunta -> idioma-corpus mide:
  - acierto de trozo: el trozo recuperado contiene el hecho que responde la pregunta (top1 y top3) + intervalo de confianza al 95 %
  - acierto de documento (top3): algún trozo recuperado es del documento correcto
  - detección de preguntas sin respuesta: AUC de la distancia mínima (con respuesta vs C1 generales vs C2 cercanas) y mejor umbral
Se ejecuta en dos modos: "comun" (solo documentos que existen en los 3 idiomas: corpus idéntico, idiomas comparables) y "todos" (incluye los largos solo en inglés, que hacen el corpus inglés más grande y difícil).
Distancia = coseno. Solo se usan preguntas con 'excluir' vacío. Los documentos que no existen en un idioma (los largos solo en inglés) se omiten en ese idioma.
Nada se corrige: es una medición. Los datos son sintéticos."""
import json, re, sys, os, pathlib, numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
LANGS = ("en", "es", "fr")
TAM, PASO = 150, 120
MODELOS = [("all-MiniLM-L6-v2", "", ""), ("paraphrase-multilingual-MiniLM-L12-v2", "", ""), ("intfloat/multilingual-e5-small", "query: ", "passage: ")]

def trozos(texto):
    pal = list(re.finditer(r"\S+", texto)); out = []; i = 0
    while True:
        seg = pal[i:i + TAM]
        if not seg: break
        out.append((seg[0].start(), seg[-1].end()))
        if i + TAM >= len(pal): break
        i += PASO
    return out

def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    ph = k / n; den = 1 + z * z / n; c = (ph + z * z / (2 * n)) / den
    h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return 100 * (c - h), 100 * (c + h)

def auc(a, b):
    return float(np.mean([x < y for x in a for y in b])) if a and b else float("nan")

def mejor_umbral(a, b):
    best = (0, None)
    for t in sorted(set(a) | set(b)):
        bal = (np.mean([x <= t for x in a]) + np.mean([y > t for y in b])) / 2
        if bal > best[0]: best = (bal, t)
    return best

class Falso:  # solo para probar el código sin descargar modelos
    def encode(self, textos, normalize_embeddings=True, **kw):
        M = np.zeros((len(textos), 256))
        for i, t in enumerate(textos):
            for w in re.findall(r"\w+", t.lower()): M[i, hash(w) % 256] += 1
        return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)

def evaluar(nombre, datos, modelo, qp, dp, salida):
    docs = {d["doc_id"]: d for d in datos["documents"]}
    preg = [q for q in datos["answerable"] if not q["excluir"]]
    un = [u for u in datos["unanswerable"] if not u["excluir"]]
    corpus = {}
    for dl in LANGS:
        items = []
        for d in docs.values():
            if dl not in d["text"]: continue
            for (s, e) in trozos(d["text"][dl]):
                items.append((d["doc_id"], s, e, d["text"][dl][s:e]))
        if items:
            corpus[dl] = (items, modelo.encode([dp + it[3] for it in items], normalize_embeddings=True))
    for ql in LANGS:
        if ql not in corpus: continue
        Qa = modelo.encode([qp + q["text"][ql] for q in preg], normalize_embeddings=True)
        Qg = modelo.encode([qp + u["text"][ql] for u in un if u["group"] == "C1"], normalize_embeddings=True)
        Qc = modelo.encode([qp + u["text"][ql] for u in un if u["group"] == "C2"], normalize_embeddings=True)
        for dl in LANGS:
            if dl not in corpus: continue
            items, E = corpus[dl]
            D = 1 - Qa @ E.T; orden = np.argsort(D, axis=1)
            n = k1 = k3 = d3 = 0; dmin_a = []
            for qi, q in enumerate(preg):
                d = docs[q["doc_id"]]
                if dl not in d["text"]: continue
                spans = []
                for fid in q["fact_ids"]:
                    f = next((x for x in d["facts"] if x["fact_id"] == fid), None)
                    if f and dl in f["text"]:
                        p = d["text"][dl].find(f["text"][dl])
                        if p >= 0: spans.append((p, p + len(f["text"][dl])))
                if not spans: continue
                gold = {j for j, it in enumerate(items) if it[0] == q["doc_id"] and any(it[1] < e and it[2] > s for s, e in spans)}
                if not gold: continue
                n += 1; top = list(orden[qi, :3])
                k1 += top[0] in gold; k3 += any(j in gold for j in top)
                d3 += any(items[j][0] == q["doc_id"] for j in top); dmin_a.append(float(D[qi, orden[qi, 0]]))
            dg = list((1 - Qg @ E.T).min(axis=1)); dc = list((1 - Qc @ E.T).min(axis=1))
            bal, t = mejor_umbral(dmin_a, dg + dc)
            f = lambda k: f"{100*k/max(n,1):.0f}% [{wilson(k,n)[0]:.0f}-{wilson(k,n)[1]:.0f}]"
            linea = (f"{nombre} | {nom_corto(modelo_nombre)} | {ql}->{dl} | n={n} trozos={len(items)} | trozo top1 {f(k1)} top3 {f(k3)} | doc top3 {f(d3)} "
                     f"| dmin con resp {np.mean(dmin_a):.3f} C1 {np.mean(dg):.3f} C2 {np.mean(dc):.3f} | AUC C1 {auc(dmin_a, dg):.2f} C2 {auc(dmin_a, dc):.2f} "
                     f"| umbral {t if t is None else round(t,3)} exact.equil. {bal:.2f}")
            print(linea); salida.append(linea)

def nom_corto(n): return n.split("/")[-1]
fuentes = sys.argv[1] if len(sys.argv) > 1 else "AB"
salida = ["fuente | modelo | pregunta->corpus | n | acierto (IC95) | detección sin respuesta"]
for nombre in fuentes:
    datos = json.loads((AQUI / f"corpus_{nombre}.json").read_text(encoding="utf-8"))
    for modelo_nombre, qp, dp in (MODELOS if not os.environ.get("STUB") else [("stub", "", "")]):
        try:
            if os.environ.get("STUB"): m = Falso()
            else:
                from sentence_transformers import SentenceTransformer
                m = SentenceTransformer(modelo_nombre)
        except Exception as e:
            print(f"{modelo_nombre}: NO SE PUDO PROBAR ({type(e).__name__}: {str(e)[:100]})"); continue
        for modo in ("comun", "todos"):
            if modo == "comun":   # solo documentos presentes en los 3 idiomas: así el corpus es idéntico en los 3 y los idiomas son comparables
                ids = {d["doc_id"] for d in datos["documents"] if all(l in d["text"] for l in LANGS)}
                dd = {"documents": [d for d in datos["documents"] if d["doc_id"] in ids],
                      "answerable": [q for q in datos["answerable"] if q["doc_id"] in ids], "unanswerable": datos["unanswerable"]}
            else: dd = datos
            evaluar(f"{nombre}/{modo}", dd, m, qp, dp, salida)
salida.append("\nLectura: IC95 entre corchetes (diferencias menores que su anchura no son concluyentes). 'trozo' = el trozo recuperado contiene el hecho; "
              "AUC 1.00 = las preguntas sin respuesta siempre quedan más lejos; el umbral se elige con los mismos datos (optimista). Datos sintéticos.")
(AQUI / ("resultados_recuperacion_STUB.txt" if os.environ.get("STUB") else "resultados_recuperacion.txt")).write_text("\n".join(salida), encoding="utf-8")
