"""Recuperación multilingüe sobre Belebele (pasajes y preguntas reales, escritos por humanos, paralelos en en/es/fr).
Uso:  python test_belebele.py [--modelos a,b,c|todos|rapidos] [--reranker] [--semillas 5] [--B 2000] [--stub]
Datos: ../Belebele/{eng_Latn,spa_Latn,fra_Latn}.jsonl (CC-BY-SA 4.0). 488 pasajes distintos y 900 preguntas, alineadas entre idiomas.
Diseño (decidido antes de ver resultados):
  Parte A · Recuperación. Corpus = los 488 pasajes (unidad de recuperación = pasaje completo; no hay chunking: miden ~80-95 palabras). Consulta = la pregunta
    (sin las opciones). Acierto = recuperar el pasaje de la pregunta. 9 combinaciones idioma de pregunta -> idioma del corpus. Métricas por consulta:
    Recall@1/3/10, MRR@10, nDCG@10. MÉTRICA PRIMARIA para los contrastes: MRR@10. Configuraciones: cada modelo denso, BM25 (control léxico), híbrido
    denso+BM25 por fusión de rangos (RRF, k=60) y, con --reranker, denso + reordenador (top-20, solo misma lengua).
    Estadística: IC95 % por bootstrap por bloques (bloque = pasaje, porque cada pasaje tiene 1-2 preguntas); diferencias pareadas contra la línea base
    (all-MiniLM-L6-v2 denso) con p por bootstrap pareado por bloques y corrección de Holm por familia (una por combinación de idiomas); y la mejor
    configuración contra todas las demás (Holm). Los empates se cuentan con rango medio.
  Parte B · Preguntas sin respuesta. Por cada semilla se retiran al azar el 20 % de los pasajes del corpus: sus preguntas pasan a ser «sin respuesta» (siguen
    siendo preguntas reales sobre otros textos), las demás son «con respuesta». El umbral de aceptación (aceptar si la similitud máxima >= t) se fija en
    la mitad de los pasajes (desarrollo) y se evalúa en la otra mitad (prueba): exactitud equilibrada y AUC. Se repite con varias semillas (media y desviación).
    Solo configuraciones densas y BM25 (la puntuación RRF no mide confianza).
Límites declarados: pasajes cortos (no se prueba chunking); las preguntas son de comprensión lectora y algunas no son autosuficientes («según el pasaje…»);
  textos de Wikipedia/Wikinews/Wikibooks (FLORES), no documentos corporativos; BM25 sin lematizar; los modelos se cargan con su configuración por defecto.
Cada modelo que no se pueda cargar se anota como fallo (también es un resultado). Todo se guarda en resultados_belebele/ (o --salida). Una ejecución parcial
(--modelos a,b) solo contiene esos modelos: usa --salida para no sobrescribir la completa."""
import json, re, sys, os, time, argparse, pathlib, unicodedata, platform, csv
import numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
BEL = AQUI.parent / "Belebele"
CACHE = AQUI / "cache_belebele"
LANGS = {"en": "eng_Latn", "es": "spa_Latn", "fr": "fra_Latn"}
PARES = [(q, d) for q in LANGS for d in LANGS]

# id de Hugging Face, prefijo de consulta, prefijo de documento, opciones. Cualquier id incorrecto o inaccesible se registra como fallo.
MODELOS = {
 "all-MiniLM-L6-v2": dict(id="sentence-transformers/all-MiniLM-L6-v2"),
 "paraphrase-multilingual-MiniLM-L12-v2": dict(id="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"),
 "multilingual-e5-small": dict(id="intfloat/multilingual-e5-small", qp="query: ", dp="passage: "),
 "multilingual-e5-base": dict(id="intfloat/multilingual-e5-base", qp="query: ", dp="passage: "),
 "multilingual-e5-large": dict(id="intfloat/multilingual-e5-large", qp="query: ", dp="passage: "),
 "bge-m3": dict(id="BAAI/bge-m3"),
 "gte-multilingual-base": dict(id="Alibaba-NLP/gte-multilingual-base", trc=True),
 "jina-embeddings-v3": dict(id="jinaai/jina-embeddings-v3", trc=True, task={"q": "retrieval.query", "d": "retrieval.passage"}),
 "nomic-embed-text-v1.5": dict(id="nomic-ai/nomic-embed-text-v1.5", qp="search_query: ", dp="search_document: ", trc=True),
 "snowflake-arctic-embed-l-v2.0": dict(id="Snowflake/snowflake-arctic-embed-l-v2.0", prompt={"q": "query", "d": None}),
 "Qwen3-Embedding-0.6B": dict(id="Qwen/Qwen3-Embedding-0.6B", prompt={"q": "query", "d": None}),
 "embeddinggemma-300m": dict(id="google/embeddinggemma-300m", prompt={"q": "query", "d": "document"}),
}
RAPIDOS = ["all-MiniLM-L6-v2", "paraphrase-multilingual-MiniLM-L12-v2", "multilingual-e5-small", "multilingual-e5-base", "bge-m3"]
BASE = "all-MiniLM-L6-v2|denso"
RERANKER_ID = "BAAI/bge-reranker-v2-m3"

ap = argparse.ArgumentParser()
ap.add_argument("--modelos", default="rapidos"); ap.add_argument("--reranker", action="store_true")
ap.add_argument("--semillas", type=int, default=5); ap.add_argument("--B", type=int, default=2000)
ap.add_argument("--stub", action="store_true")
ap.add_argument("--salida", default="resultados_belebele", help="carpeta de salida (evita sobrescribir una ejecución completa con una parcial)")
A = ap.parse_args()
SAL = AQUI / A.salida
LOG = []
def P(s=""): print(s); LOG.append(s)

# ---------- datos ----------
def cargar():
    filas = {l: [json.loads(x) for x in open(BEL / f"{c}.jsonl", encoding="utf-8")] for l, c in LANGS.items()}
    n = len(filas["en"])
    for i in range(n):
        k = {(filas[l][i]["link"], filas[l][i]["question_number"]) for l in LANGS}
        assert len(k) == 1, f"fila {i} no alineada entre idiomas"
    links = []
    for r in filas["en"]:
        if r["link"] not in links: links.append(r["link"])
    idx = {k: i for i, k in enumerate(links)}
    pas = {l: [None] * len(links) for l in LANGS}
    for l in LANGS:
        for r in filas[l]:
            j = idx[r["link"]]
            if pas[l][j] is None: pas[l][j] = r["flores_passage"]
            else: assert pas[l][j] == r["flores_passage"]
    g = np.array([idx[r["link"]] for r in filas["en"]])
    qs = {l: [r["question"] for r in filas[l]] for l in LANGS}
    return pas, qs, g

# ---------- recuperación ----------
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", t)

def bm25(docs, queries, k1=1.2, b=0.75):
    D = [norm(d) for d in docs]; N = len(D); avg = np.mean([len(d) for d in D])
    tf = [dict() for _ in D]; df = {}
    for i, d in enumerate(D):
        for w in d: tf[i][w] = tf[i].get(w, 0) + 1
        for w in tf[i]: df[w] = df.get(w, 0) + 1
    S = np.zeros((len(queries), N))
    for qi, q in enumerate(queries):
        for w in set(norm(q)):
            if w not in df: continue
            idf = np.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
            for i in range(N):
                f = tf[i].get(w, 0)
                if f: S[qi, i] += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(D[i]) / avg))
    return S

def rangos_ord(S): return (-S).argsort(1, kind="stable").argsort(1, kind="stable") + 1
def rrf(*Ss, k=60): return sum(1.0 / (k + rangos_ord(S)) for S in Ss)

def rango_gold(S, g):
    sg = S[np.arange(len(g)), g][:, None]
    return 1 + (S > sg).sum(1) + 0.5 * ((S == sg).sum(1) - 1)

def metricas(S, g):
    r = rango_gold(S, g)
    return {"R@1": (r <= 1).astype(float), "R@3": (r <= 3).astype(float), "R@10": (r <= 10).astype(float),
            "MRR@10": np.where(r <= 10, 1.0 / r, 0.0), "nDCG@10": np.where(r <= 10, 1.0 / np.log2(r + 1), 0.0)}

def boot(m, cl, C, B, seed=12345):
    rng = np.random.default_rng(seed)
    s = np.bincount(cl, weights=m, minlength=C); n = np.bincount(cl, minlength=C).astype(float)
    idx = rng.integers(0, C, (B, C)); return s[idx].sum(1) / n[idx].sum(1)

def ic(m, cl, C, B):
    e = boot(m, cl, C, B); return float(m.mean()), float(np.percentile(e, 2.5)), float(np.percentile(e, 97.5))

def p_pareado(d, cl, C, B):
    e = boot(d, cl, C, B); lo, hi = np.percentile(e, [2.5, 97.5])
    p = min(1.0, 2 * (min((e <= 0).sum(), (e >= 0).sum()) + 1) / (B + 1))
    return float(d.mean()), float(lo), float(hi), p

def holm(ps):
    o = np.argsort(ps); n = len(ps); adj = np.empty(n); run = 0.0
    for k, i in enumerate(o): run = max(run, (n - k) * ps[i]); adj[i] = min(1.0, run)
    return adj

# ---------- modelos ----------
def stub_enc(textos, dim):
    M = np.zeros((len(textos), dim))
    for i, t in enumerate(textos):
        for w in norm(t): M[i, hash((w, dim)) % dim] += 1
    return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)

def codificar_todo(nombre, pas, qs):
    """Devuelve (E_docs{lang}, E_q{lang}, info) con caché en disco."""
    CACHE.mkdir(exist_ok=True); seguro = re.sub(r"[^A-Za-z0-9._-]", "_", nombre)
    f = CACHE / f"{seguro}.npz"
    if f.exists() and not A.stub:
        z = np.load(f); info = json.loads(str(z["info"]))
        return {l: z["d_" + l] for l in LANGS}, {l: z["q_" + l] for l in LANGS}, info
    if A.stub:
        dim = 64 if nombre.endswith("1") else 128
        return ({l: stub_enc(pas[l], dim) for l in LANGS}, {l: stub_enc(qs[l], dim) for l in LANGS},
                {"max_seq_length": 256, "pct_truncados": {l: 0.0 for l in LANGS}, "segundos": 0.0})
    import torch
    from sentence_transformers import SentenceTransformer
    sp = MODELOS[nombre]; t0 = time.time()
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    m = SentenceTransformer(sp["id"], trust_remote_code=sp.get("trc", False), device=dev)
    def enc(textos, tipo):
        kw = {}
        if "task" in sp: kw["task"] = sp["task"][tipo]; kw["prompt_name"] = sp["task"][tipo]
        if "prompt" in sp and sp["prompt"][tipo]: kw["prompt_name"] = sp["prompt"][tipo]
        pref = sp.get("qp", "") if tipo == "q" else sp.get("dp", "")
        return m.encode([pref + t for t in textos], normalize_embeddings=True, batch_size=16, show_progress_bar=False, **kw)
    ED = {l: enc(pas[l], "d") for l in LANGS}; EQ = {l: enc(qs[l], "q") for l in LANGS}
    lim = m.max_seq_length; trunc = {}
    for l in LANGS:
        n = [len(m.tokenizer(sp.get("dp", "") + p, truncation=False, add_special_tokens=True)["input_ids"]) for p in pas[l]]
        trunc[l] = float(100 * np.mean([k > lim for k in n])) if lim else float("nan")
    info = {"max_seq_length": lim, "pct_truncados": trunc, "segundos": round(time.time() - t0), "dispositivo": dev}
    np.savez(f, info=json.dumps(info), **{"d_" + l: ED[l] for l in LANGS}, **{"q_" + l: EQ[l] for l in LANGS})
    del m
    try: torch.cuda.empty_cache()
    except Exception: pass
    return ED, EQ, info

def reordenar(S_base, qs_q, pas_d, K=20, clave=""):
    f = CACHE / f"rerank_{re.sub(r'[^A-Za-z0-9._-]', '_', clave)}.npy"
    if f.exists(): return np.load(f)
    from sentence_transformers import CrossEncoder
    import torch
    ce = CrossEncoder(RERANKER_ID, device="cuda" if torch.cuda.is_available() else "cpu")
    out = np.full_like(S_base, -1e9)
    top = (-S_base).argsort(1)[:, :K]
    pares = [(qs_q[i], pas_d[j]) for i in range(len(top)) for j in top[i]]
    sc = []
    for i in range(0, len(pares), 2000):
        sc.append(np.asarray(ce.predict(pares[i:i + 2000], batch_size=16, show_progress_bar=False)))
        print(f"  reordenador {clave}: {min(i + 2000, len(pares))}/{len(pares)} pares", flush=True)
    sc = np.concatenate(sc).reshape(len(top), K)
    for i in range(len(top)): out[i, top[i]] = sc[i]
    CACHE.mkdir(exist_ok=True); np.save(f, out)
    return out

# ---------- parte B ----------
def parte_b(S, g, seed, C, B=500):
    rng = np.random.default_rng(1000 + seed); n_p = S.shape[1]
    held = np.zeros(n_p, bool); held[rng.permutation(n_p)[:int(0.2 * n_p)]] = True
    dev = np.zeros(n_p, bool); dev[rng.permutation(n_p)[:n_p // 2]] = True
    top1 = np.where(held[None, :], -np.inf, S).max(1)
    unans = held[g]; endev = dev[g]
    def ba(t, msk):
        a = msk & ~unans; u = msk & unans
        return (np.mean(top1[a] >= t) + np.mean(top1[u] < t)) / 2
    cand = np.unique(top1[endev]); bas = np.array([ba(t, endev) for t in cand]); t = cand[bas.argmax()]
    te = ~endev; a = top1[te & ~unans]; u = top1[te & unans]
    auc = float((a[:, None] > u[None, :]).mean() + 0.5 * (a[:, None] == u[None, :]).mean())
    tpr = float(np.mean(top1[te & ~unans] >= t)); tnr = float(np.mean(top1[te & unans] < t))
    bal = (tpr + tnr) / 2
    # IC de la exactitud equilibrada (umbral fijo) por bootstrap de bloques (bloque = pasaje)
    ok_a = ((top1 >= t) & te & ~unans).astype(float); ok_u = ((top1 < t) & te & unans).astype(float)
    na = np.bincount(g, weights=(te & ~unans).astype(float), minlength=C); nu = np.bincount(g, weights=(te & unans).astype(float), minlength=C)
    sa = np.bincount(g, weights=ok_a, minlength=C); su = np.bincount(g, weights=ok_u, minlength=C)
    idx = np.random.default_rng(seed).integers(0, C, (B, C))
    e = (sa[idx].sum(1) / np.maximum(na[idx].sum(1), 1) + su[idx].sum(1) / np.maximum(nu[idx].sum(1), 1)) / 2
    return dict(umbral=float(t), BA=bal, AUC=auc, TPR=tpr, TNR=tnr, nA=int((te & ~unans).sum()), nU=int((te & unans).sum()),
                BA_lo=float(np.percentile(e, 2.5)), BA_hi=float(np.percentile(e, 97.5)))

# ---------- principal ----------
def main():
    SAL.mkdir(exist_ok=True)
    pas, qs, g = cargar(); C = len(pas["en"]); nq = len(g)
    P(f"# Belebele · {nq} preguntas · {C} pasajes · idiomas en/es/fr · {'STUB' if A.stub else 'real'}")
    entorno = {"python": platform.python_version(), "numpy": np.__version__, "so": platform.platform()}
    if not A.stub:
        import torch, sentence_transformers
        entorno.update(torch=torch.__version__, sentence_transformers=sentence_transformers.__version__, cuda=bool(torch.cuda.is_available()))
        if torch.cuda.is_available(): entorno["gpu"] = torch.cuda.get_device_name(0)
    P("Entorno: " + json.dumps(entorno, ensure_ascii=False))
    nombres = list(MODELOS) if A.modelos == "todos" else RAPIDOS if A.modelos == "rapidos" else [x.strip() for x in A.modelos.split(",")]
    if A.stub: nombres = ["stub1", "stub2"]
    mats = {}; info = {}; fallos = []
    S_bm = {(q, d): bm25(pas[d], qs[q]) for q, d in PARES}; mats["BM25"] = S_bm
    for nom in nombres:
        try:
            ED, EQ, inf = codificar_todo(nom, pas, qs); info[nom] = inf
            Sd = {(q, d): EQ[q] @ ED[d].T for q, d in PARES}
            mats[nom + "|denso"] = Sd
            mats[nom + "|híbrido"] = {p: rrf(Sd[p], S_bm[p]) for p in PARES}
            P(f"modelo {nom}: cargado ({inf.get('segundos')} s; max_seq_length {inf.get('max_seq_length')}; truncados % {inf.get('pct_truncados')})")
        except Exception as e:
            fallos.append((nom, f"{type(e).__name__}: {str(e)[:200]}")); P(f"modelo {nom}: FALLO {type(e).__name__}: {str(e)[:160]}")
    base = BASE if BASE in mats else (BASE.replace("all-MiniLM-L6-v2", nombres[0]) if nombres else "BM25")
    if A.reranker and not A.stub:
        try:
            mejor = next(c for c in mats if c.endswith("|denso") and c.startswith(("bge-m3", "multilingual-e5-base")))
            S0 = mats[mejor]; mats[mejor.replace("|denso", "|denso+reordenador")] = {
                (q, d): reordenar(S0[(q, d)], qs[q], pas[d], clave=f"{mejor}_{q}") for q, d in PARES if q == d}
            P(f"reordenador {RERANKER_ID} sobre {mejor} (top-20, solo misma lengua)")
        except Exception as e:
            fallos.append(("reordenador", f"{type(e).__name__}: {str(e)[:200]}")); P(f"reordenador: FALLO {type(e).__name__}: {str(e)[:160]}")
    # parte A
    P("\n## Parte A · Recuperación (IC95 % por bootstrap por bloques; primaria MRR@10)")
    M = {}; filas = []; rangos = {}
    for c, Sd in mats.items():
        for p in PARES:
            if p not in Sd: continue
            m = metricas(Sd[p], g); M[(c, p)] = m; rangos[f"{c}|{p[0]}->{p[1]}"] = rango_gold(Sd[p], g)
            for k, v in m.items():
                mu, lo, hi = ic(v, g, C, A.B); filas.append([c, p[0], p[1], k, f"{mu:.4f}", f"{lo:.4f}", f"{hi:.4f}"])
    with open(SAL / "retrieval_por_config.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["config", "q", "d", "metrica", "media", "ic_lo", "ic_hi"]); w.writerows(filas)
    np.savez_compressed(SAL / "rangos_por_consulta.npz", g=g, **{re.sub(r"[^\w|>.-]", "_", k): v for k, v in rangos.items()})
    conf = sorted({c for c, _ in M}); same = [("en", "en"), ("es", "es"), ("fr", "fr")]; cross = [p for p in PARES if p[0] != p[1]]
    def mm(c, ps, k="MRR@10"): return np.mean([M[(c, p)][k].mean() for p in ps if (c, p) in M]) if any((c, p) in M for p in ps) else float("nan")
    orden = sorted(conf, key=lambda c: -mm(c, same))
    P("config | MRR@10 en→en [IC] | es→es [IC] | fr→fr [IC] | media misma lengua R@1 | R@10 | MRR@10 media idiomas cruzados (6 pares)")
    for c in orden:
        celdas = []
        for p in same:
            if (c, p) in M: mu, lo, hi = ic(M[(c, p)]["MRR@10"], g, C, A.B); celdas.append(f"{mu:.3f} [{lo:.3f}–{hi:.3f}]")
            else: celdas.append("—")
        cr = mm(c, cross)
        P(f"{c} | " + " | ".join(celdas) + f" | R@1 {mm(c, same, 'R@1'):.3f} | R@10 {mm(c, same, 'R@10'):.3f} | cruzados {'—' if np.isnan(cr) else f'{cr:.3f}'}")
    # contrastes
    comp = []
    P(f"\n## Contrastes pareados en MRR@10 contra la línea base ({base}); p por bootstrap pareado por bloques, ajustado con Holm por combinación de idiomas")
    for p in PARES:
        cs = [c for c in conf if c != base and (c, p) in M and (base, p) in M]
        res = [p_pareado(M[(c, p)]["MRR@10"] - M[(base, p)]["MRR@10"], g, C, A.B) for c in cs]
        adj = holm(np.array([r[3] for r in res])) if res else []
        for c, r, a in zip(cs, res, adj): comp.append(["base", p[0], p[1], c, f"{r[0]:.4f}", f"{r[1]:.4f}", f"{r[2]:.4f}", f"{r[3]:.4g}", f"{a:.4g}"])
        if p in same:
            for c, r, a in zip(cs, res, adj): P(f"{p[0]}→{p[1]} | {c} − base = {r[0]:+.3f} [IC {r[1]:+.3f}, {r[2]:+.3f}] · p {r[3]:.3g} · p(Holm) {a:.3g}" + ("  ← significativo" if a < 0.05 else ""))
    P("\n## La mejor configuración (por MRR@10 en la combinación) contra todas las demás, Holm")
    for p in PARES:
        cs = [c for c in conf if (c, p) in M]
        if len(cs) < 2: continue
        mejor = max(cs, key=lambda c: M[(c, p)]["MRR@10"].mean()); otros = [c for c in cs if c != mejor]
        res = [p_pareado(M[(mejor, p)]["MRR@10"] - M[(c, p)]["MRR@10"], g, C, A.B) for c in otros]; adj = holm(np.array([r[3] for r in res]))
        for c, r, a in zip(otros, res, adj): comp.append(["mejor:" + mejor, p[0], p[1], c, f"{r[0]:.4f}", f"{r[1]:.4f}", f"{r[2]:.4f}", f"{r[3]:.4g}", f"{a:.4g}"])
        indist = [c for c, a in zip(otros, adj) if a >= 0.05]
        P(f"{p[0]}→{p[1]} | mejor: {mejor} (MRR@10 {M[(mejor, p)]['MRR@10'].mean():.3f}) · no distinguibles de ella (Holm ≥ 0,05): {', '.join(indist) if indist else 'ninguna'}")
    with open(SAL / "comparaciones_pareadas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["referencia", "q", "d", "config", "dif_MRR@10", "ic_lo", "ic_hi", "p", "p_holm"]); w.writerows(comp)
    # parte B
    P(f"\n## Parte B · Preguntas sin respuesta (20 % de pasajes retirados; umbral en desarrollo, evaluación en prueba; {A.semillas} semillas)")
    fb = []
    for c in sorted(conf):
        if not (c.endswith("|denso") or c == "BM25"): continue
        for p in PARES:
            if p not in mats[c]: continue
            for s in range(A.semillas):
                r = parte_b(mats[c][p], g, s, C); fb.append([c, p[0], p[1], s] + [f"{r[k]:.4f}" if isinstance(r[k], float) else r[k] for k in ("umbral", "BA", "AUC", "TPR", "TNR", "nA", "nU", "BA_lo", "BA_hi")])
    with open(SAL / "sin_respuesta_por_semilla.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["config", "q", "d", "semilla", "umbral", "BA", "AUC", "TPR", "TNR", "nA_prueba", "nU_prueba", "BA_lo", "BA_hi"]); w.writerows(fb)
    P("config | par | exactitud equilibrada (media ± sd entre semillas) | AUC (media ± sd) | TNR: % de sin-respuesta rechazadas")
    agg = {}
    for r in fb: agg.setdefault((r[0], r[1], r[2]), []).append(r)
    for (c, q, d), rs in sorted(agg.items(), key=lambda kv: (kv[0][1] != kv[0][2], kv[0])):
        if q != d: continue
        ba = np.array([float(x[5]) for x in rs]); au = np.array([float(x[6]) for x in rs]); tn = np.array([float(x[8]) for x in rs])
        P(f"{c} | {q}→{d} | {ba.mean():.3f} ± {ba.std(ddof=1) if len(ba) > 1 else 0:.3f} | {au.mean():.3f} ± {au.std(ddof=1) if len(au) > 1 else 0:.3f} | {100 * tn.mean():.0f} %")
    if fallos:
        P("\n## Fallos de carga (también son resultado)")
        for n, e in fallos: P(f"- {n}: {e}")
    P("\nLímites: ver la cabecera del script. Todas las métricas y contrastes completos están en los CSV de esta carpeta.")
    (SAL / "resumen_belebele.txt").write_text("\n".join(LOG), encoding="utf-8")
    P(f"\nGuardado en {SAL}")

main()
