"""Comprobación de dos cifras de §1.5 que hoy son derivadas o no verificadas.
Uso:  python test_chroma_distancias.py [A|B|AB] [--comun]  (por defecto B)   · --comun usa solo los documentos que existen en los tres idiomas (mismo corpus en en/es/fr: aísla el efecto del idioma del tamaño del corpus; las preguntas se filtran a esos documentos)   · con --stub usa un codificador y un Chroma falsos (solo prueba de humo)
Parte 1 · límite de tokens: para cada modelo del banco de pruebas imprime max_seq_length (tal como lo declara el modelo cargado) y, para trozos de
  150 palabras (paso 120, la regla de test_recuperacion.py), los tokens medios y el % de trozos que superan el límite, por idioma.
Parte 2 · distancias reales de Chroma: replica el ejemplo de §1.5 (SentenceTransformer('all-MiniLM-L6-v2'), encode sin normalize_embeddings, chromadb.Client(),
  coleccion.add(embeddings=...), coleccion.query(n_results=1)) sobre los trozos del banco, por idioma (pregunta e idioma del corpus iguales), y mide la distancia que
  devuelve Chroma al trozo más cercano para tres grupos: preguntas con respuesta, ajenas (C1) y cercanas (C2). Imprime media, mediana, mín–máx y el % de preguntas
  con distancia > 1,5 (el umbral del ejemplo). Comprueba también que la distancia de Chroma coincide con 2 × distancia coseno (conversión usada en el manual).
Nada se corrige: es una medición. Datos sintéticos. Guarda resultados_chroma_distancias_<fuente>[_comun].txt."""
import json, re, sys, pathlib, statistics as st, numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
LANGS = ("en", "es", "fr")
TAM, PASO = 150, 120
UMBRAL = 1.5
MODELOS = [("all-MiniLM-L6-v2", ""), ("paraphrase-multilingual-MiniLM-L12-v2", ""), ("intfloat/multilingual-e5-small", "passage: ")]
STUB = "--stub" in sys.argv
COMUN = "--comun" in sys.argv
SUF = "_comun" if COMUN else ""
args = [a for a in sys.argv[1:] if not a.startswith("--")]
FUENTE = args[0].upper() if args else "B"
out = []
def P(s=""):
    print(s); out.append(s)

def trozos(texto):
    pal = list(re.finditer(r"\S+", texto)); res = []; i = 0
    while True:
        seg = pal[i:i + TAM]
        if not seg: break
        res.append(texto[seg[0].start():seg[-1].end()])
        if i + TAM >= len(pal): break
        i += PASO
    return res

class Falso:
    max_seq_length = 256
    class tokenizer:
        @staticmethod
        def __call__(t, **kw): return {"input_ids": list(range(int(len(t.split()) * 1.5)))}
    tokenizer = tokenizer()
    def encode(self, textos, **kw):
        M = np.zeros((len(textos), 256))
        for i, t in enumerate(textos):
            for w in re.findall(r"\w+", t.lower()): M[i, hash(w) % 256] += 1
        return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)

class ColeccionFalsa:  # imita la distancia L2 al cuadrado por defecto de Chroma
    def add(self, documents, embeddings, ids): self.E = np.array(embeddings)
    def query(self, query_embeddings, n_results=1):
        Q = np.array(query_embeddings); D = ((Q[:, None, :] - self.E[None, :, :]) ** 2).sum(-1)
        return {"distances": [sorted(r)[:n_results] for r in D]}

def cargar(fuente):
    return json.load(open(AQUI / f"corpus_{fuente}.json", encoding="utf-8"))

def corpus_por_idioma(datos):
    res = {}
    for l in LANGS:
        t = []
        for d in datos["documents"]:
            if COMUN and not all(x in d["text"] for x in LANGS): continue
            if l in d["text"]: t += trozos(d["text"][l])
        if t: res[l] = t
    return res

def resumen(v):
    if not v: return "sin datos"
    return f"media {np.mean(v):.2f} · mediana {np.median(v):.2f} · mín–máx {min(v):.2f}–{max(v):.2f} · > {UMBRAL}: {100*np.mean([x > UMBRAL for x in v]):.0f} % (n={len(v)})"

def main():
    fuentes = list(FUENTE) if FUENTE in ("A", "B") else ["A", "B"]
    P(f"# Comprobación de límite de tokens y distancias de Chroma · fuente(s) {'+'.join(fuentes)} · {'modo común · ' if COMUN else ''}{'STUB' if STUB else 'real'}")
    if not STUB:
        import sentence_transformers, chromadb
        P(f"sentence-transformers {sentence_transformers.__version__} · chromadb {chromadb.__version__}")
    for fu in fuentes:
        datos = cargar(fu); corp = corpus_por_idioma(datos)
        P(f"\n## Fuente {fu}: trozos de 150 palabras (paso 120) por idioma: " + ", ".join(f"{l} {len(t)}" for l, t in corp.items()))
        P("\n### Parte 1 · límite de tokens por modelo")
        P("modelo | max_seq_length | idioma | tokens medios por trozo | % de trozos por encima del límite")
        for nombre, pref in MODELOS:
            m = Falso() if STUB else __import__("sentence_transformers").SentenceTransformer(nombre)
            lim = m.max_seq_length
            for l, t in corp.items():
                n = [len(m.tokenizer(pref + x, truncation=False, add_special_tokens=True)["input_ids"]) for x in t]
                P(f"{nombre} | {lim} | {l} | {np.mean(n):.0f} | {100*np.mean([k > lim for k in n]):.0f} %")
        P("\n### Parte 2 · distancias devueltas por Chroma con all-MiniLM-L6-v2 (como en §1.5)")
        m = Falso() if STUB else __import__("sentence_transformers").SentenceTransformer("all-MiniLM-L6-v2")
        preg = [q for q in datos["answerable"] if not q["excluir"]]
        un = [u for u in datos["unanswerable"] if not u["excluir"]]
        if COMUN:
            ok = {d["doc_id"] for d in datos["documents"] if all(x in d["text"] for x in LANGS)}
            preg = [q for q in preg if q["doc_id"] in ok]
            P(f"Modo común: {len(ok)} documentos en los tres idiomas; {len(preg)} preguntas con respuesta sobre ellos (las ajenas no dependen del documento).")
        P("idioma | grupo | distancia de Chroma al trozo más cercano")
        for l, t in corp.items():
            E = m.encode(t).tolist()
            if STUB: col = ColeccionFalsa()
            else:
                import chromadb; col = chromadb.Client().create_collection(f"c_{fu}_{l}")
            for i in range(0, len(t), 2000):
                col.add(documents=t[i:i+2000], embeddings=E[i:i+2000], ids=[f"{l}_{j}" for j in range(i, min(i + 2000, len(t)))])
            grupos = {"con respuesta": [q["text"][l] for q in preg if l in q["text"]],
                      "ajenas C1": [u["text"][l] for u in un if u["group"] == "C1" and l in u["text"]],
                      "cercanas C2": [u["text"][l] for u in un if u["group"] == "C2" and l in u["text"]]}
            maxdif = 0.0
            for g, textos in grupos.items():
                if not textos: continue
                Q = m.encode(textos)
                d = [r[0] for r in col.query(query_embeddings=Q.tolist(), n_results=1)["distances"]]
                P(f"{l} | {g} | {resumen(d)}")
                En = np.array(E); En = En / np.linalg.norm(En, axis=1, keepdims=True)
                Qn = Q / np.linalg.norm(Q, axis=1, keepdims=True)
                cos = (1 - Qn @ En.T).min(axis=1)
                maxdif = max(maxdif, float(np.max(np.abs(np.array(d) - 2 * cos))))
            P(f"{l} | comprobación L2² = 2 × coseno (vectores normalizados): diferencia máxima {maxdif:.4f}")
    P("\nLímites: banco sintético; trozos de 150 palabras; un solo modelo en la parte 2; la distancia al trozo más cercano no es la media sobre todos los trozos.")
    if not STUB:
        (AQUI / f"resultados_chroma_distancias_{FUENTE}{SUF}.txt").write_text("\n".join(out), encoding="utf-8")
        print(f"\nGuardado: {AQUI / f'resultados_chroma_distancias_{FUENTE}{SUF}.txt'}")

main()
