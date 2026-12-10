"""Faithfulness con descomposición en afirmaciones por LLM (manual, Cap. 3, §3.4 y §3.7). Segunda parte de test_faithfulness.py.
Pregunta que responde: las cifras de la parte 1 contaban cada FRASE como una afirmación. RAGAS (y DeepEval) hacen otra cosa: un LLM descompone la
respuesta en afirmaciones atómicas y otro paso comprueba cada una contra el contexto (faithfulness = respaldadas / totales). ¿Cambian las conclusiones
sobre el umbral (0,70/0,75 frente a 1,00) cuando se mide así?
Uso (Windows, con Ollama en marcha):
    python test_faithfulness_2.py --juez qwen2.5:14b --corpus B
    python test_faithfulness_2.py --juez llama3.1:8b --descomponedor qwen2.5:14b --corpus B     (otro modelo para descomponer)
    python test_faithfulness_2.py --stub                                                           (prueba de humo SIN modelo)
Diseño:
  - Mismas preguntas y mismas respuestas buenas/malas que test_faithfulness.py (misma semilla y n): así las dos formas de medir son comparables
    respuesta a respuesta. Se importa la construcción de casos de ese script.
  - Paso 1 · descomposición (LLM, temperatura 0, semilla 0): la respuesta se convierte en afirmaciones atómicas, independientes y sin pronombres.
  - Paso 2 · verificación (el mismo prompt del juez de la parte 1, una afirmación cada vez).
  - Comprobaciones deterministas de la descomposición (se informa de todas, también si salen mal): (a) cifras de la respuesta que ninguna afirmación
    conserva (el descomponedor «corrigió» o perdió una cifra); (b) afirmaciones con cifras que la respuesta no contenía (inventadas por el descomponedor);
    (c) nº de afirmaciones por respuesta frente a nº de frases.
  - Estadística: IC95 % de la AUC por bootstrap POR PREGUNTA (las tres variantes de una pregunta comparten base, no son independientes); comparación pareada
    con la medición por frases (si existe resultados_faithfulness_<juez>_<corpus>.csv de la parte 1): diferencia de AUC con IC pareado y, por umbral,
    concordancia de la decisión «bloquear / aceptar» entre las dos formas de medir.
Qué NO es: no usa el código de RAGAS (su prompt, su esquema ni su juez); las respuestas malas siguen siendo fabricadas con reglas fijas; datos sintéticos;
  un solo juez a la vez; la descomposición depende del modelo y del prompt (la versión del prompt va en la clave de la caché).
Salidas: resultados_faithfulness2_<juez>[+<descomponedor>]_<corpus>.txt y .csv; caché cache_faithfulness2_<juez>.json (se puede interrumpir y relanzar)."""
import json, re, sys, pathlib, argparse, urllib.request, urllib.error, hashlib, csv, time
import numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import test_faithfulness as T1

VERSION_PROMPT = "d1"
PROMPT_DESC = ("Descompón la RESPUESTA en afirmaciones atómicas. Reglas: (1) cada afirmación contiene un solo hecho; (2) debe entenderse sin las demás: "
               "sustituye pronombres y referencias («esta norma», «ello») por el sujeto concreto; (3) conserva las cifras, nombres y condiciones tal como "
               "aparecen en la respuesta, sin corregirlas; (4) no añadas nada que la respuesta no diga.\n\n"
               "PREGUNTA:\n{preg}\n\nRESPUESTA:\n{resp}\n\n"
               "Responde SOLO con JSON: {{\"afirmaciones\": [\"...\", \"...\"]}}")

def chat_json(modelo, url, prompt):
    body = {"model": modelo, "stream": False, "format": "json", "options": {"temperature": 0, "seed": 0},
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request(url.rstrip("/") + "/api/chat", data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode("utf-8"))["message"]["content"]

def descomponer_ollama(modelo, url, preg, resp):
    txt = chat_json(modelo, url, PROMPT_DESC.format(preg=preg, resp=resp))
    try:
        v = json.loads(txt).get("afirmaciones")
        if isinstance(v, list):
            v = [str(x).strip() for x in v if str(x).strip()]
            return v if v else None
    except Exception:
        pass
    return None   # formato inválido: se cuenta y se excluye

def descomponer_stub(preg, resp):
    out = []
    for f in T1.frases(resp):
        out += [p.strip(" ,;.") + "." for p in re.split(r",|;| y ", f) if len(p.strip()) > 8]
    return out or None

NUM = re.compile(r"\d+(?:[.,]\d+)?")
def cifras(t): return sorted(set(x.replace(",", ".") for x in NUM.findall(t)))

def auc_cluster_ic(filas_score, rep=2000, seed=0):
    """filas_score: lista (q_id, tipo, score). IC95 % del AUC (buena vs todas las malas) remuestreando preguntas."""
    por_q = {}
    for q, t, s in filas_score:
        if s is not None: por_q.setdefault(q, []).append((t, s))
    qs = list(por_q); rnd = np.random.default_rng(seed); vals = []
    for _ in range(rep):
        pick = rnd.choice(len(qs), len(qs))
        b = [s for i in pick for t, s in por_q[qs[i]] if t == "buena"]
        m = [s for i in pick for t, s in por_q[qs[i]] if t != "buena"]
        if b and m: vals.append(T1.auc(b, m))
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))

def auc_pair_diff(f1, f2, rep=2000, seed=0):
    """Diferencia de AUC (f2 - f1) pareada, remuestreando preguntas. f1/f2: dict (q,tipo)->score."""
    claves = [k for k in f1 if k in f2 and f1[k] is not None and f2[k] is not None]
    qs = sorted(set(q for q, _ in claves))
    def auc_de(d, sel):
        b = [d[(q, t)] for q in sel for t in ["buena"] if (q, t) in d and (q, t) in f1 and (q, t) in f2 and f1[(q, t)] is not None and f2[(q, t)] is not None]
        m = [d[(q, t)] for q in sel for t in ("cifra_cambiada", "inventada", "ajena") if (q, t) in d and (q, t) in f1 and (q, t) in f2 and f1[(q, t)] is not None and f2[(q, t)] is not None]
        return T1.auc(b, m)
    base = auc_de(f2, qs) - auc_de(f1, qs)
    rnd = np.random.default_rng(seed); v = []
    for _ in range(rep):
        sel = [qs[i] for i in rnd.choice(len(qs), len(qs))]
        v.append(auc_de(f2, sel) - auc_de(f1, sel))
    return base, float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--juez", default=""); ap.add_argument("--descomponedor", default="", help="por defecto, el mismo que el juez")
    ap.add_argument("--url", default="http://localhost:11434"); ap.add_argument("--corpus", default="A", choices=["A", "B"])
    ap.add_argument("--n", type=int, default=40); ap.add_argument("--seed", type=int, default=0); ap.add_argument("--idioma", default="es")
    ap.add_argument("--stub", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if not a.stub and not a.juez: sys.exit("Falta --juez (p. ej. --juez qwen2.5:14b), o usa --stub.")
    desc_modelo = a.descomponedor or a.juez
    nombre = "stub" if a.stub else re.sub(r"[^\w.-]+", "_", a.juez)
    etiqueta = nombre + ("" if (a.stub or desc_modelo == a.juez) else "+" + re.sub(r"[^\w.-]+", "_", desc_modelo))
    corpus = json.load(open(AQUI / f"corpus_{a.corpus}.json", encoding="utf-8"))
    casos = T1.construir(corpus, a.n, a.seed, a.idioma)
    cache_p = AQUI / f"cache_faithfulness2_{etiqueta}.json"
    cache = json.load(open(cache_p, encoding="utf-8")) if cache_p.exists() else {}
    guardar = lambda: json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
    fallos_desc = fallos_juez = llam = 0; t0 = time.time(); filas = []; detalle = []
    for ci, c in enumerate(casos, 1):
        for tipo, resp in c["variantes"].items():
            kd = "D|" + VERSION_PROMPT + "|" + hashlib.sha1((desc_modelo + "|" + c["pregunta"] + "|" + resp).encode("utf-8")).hexdigest()
            try:
                if kd not in cache:
                    cache[kd] = descomponer_stub(c["pregunta"], resp) if a.stub else descomponer_ollama(desc_modelo, a.url, c["pregunta"], resp); llam += 1
            except (urllib.error.URLError, OSError, KeyError) as e:
                guardar(); sys.exit(f"No pude hablar con Ollama ({e}). Relanza: continúa donde quedó.")
            cl = cache[kd]
            if not cl:
                fallos_desc += 1; filas.append({"q_id": c["q_id"], "tipo": tipo, "n_frases": len(T1.frases(resp)), "n_afirm": 0, "respaldadas": 0, "score": None, "respuesta": resp}); continue
            oks = []
            for f in cl:
                kj = "J|" + hashlib.sha1((nombre + "|" + c["contexto"] + "|" + f).encode("utf-8")).hexdigest()
                if kj not in cache:
                    try:
                        cache[kj] = T1.juez_stub(c["contexto"], f) if a.stub else T1.juez_ollama(a.juez, a.url, c["contexto"], f); llam += 1
                    except (urllib.error.URLError, OSError, KeyError) as e:
                        guardar(); sys.exit(f"No pude hablar con Ollama ({e}). Relanza: continúa donde quedó.")
                v = cache[kj]
                if v is None: fallos_juez += 1
                oks.append(v)
            val = [x for x in oks if x is not None]
            sc = (sum(val) / len(val)) if val else None
            filas.append({"q_id": c["q_id"], "tipo": tipo, "n_frases": len(T1.frases(resp)), "n_afirm": len(cl), "respaldadas": sum(val), "score": sc, "respuesta": resp})
            detalle.append((tipo, resp, cl, oks))
        if ci % 5 == 0:
            guardar(); print(f"  {ci}/{len(casos)} casos · {llam} llamadas nuevas · {time.time()-t0:.0f}s", flush=True)
    guardar()

    sal = []; P = lambda s="": (print(s), sal.append(s))
    P(f"# Faithfulness con descomposición por LLM · juez={nombre} · descomponedor={desc_modelo if not a.stub else 'stub'} · corpus {a.corpus} · {a.idioma} · {len(casos)} preguntas · semilla {a.seed} · prompt {VERSION_PROMPT}")
    P(f"Respuestas: {len(filas)} · descomposiciones inválidas (excluidas): {fallos_desc} · juicios inválidos (excluidos): {fallos_juez}")
    buenas = [f["score"] for f in filas if f["tipo"] == "buena" and f["score"] is not None]
    malas = {t: [f["score"] for f in filas if f["tipo"] == t and f["score"] is not None] for t in ("cifra_cambiada", "inventada", "ajena")}
    todas_malas = [x for v in malas.values() for x in v]
    P("\n## Calidad de la descomposición (comprobaciones deterministas)")
    nf = [f["n_frases"] for f in filas if f["n_afirm"]]; na = [f["n_afirm"] for f in filas if f["n_afirm"]]
    if na: P(f"frases por respuesta: media {np.mean(nf):.1f} · afirmaciones por respuesta: media {np.mean(na):.1f} (mín {min(na)}, máx {max(na)})")
    perdidas = inventadas = 0
    for tipo, resp, cl, _ in detalle:
        cr = set(cifras(resp)); cc = set(cifras(" ".join(cl)))
        if cr - cc: perdidas += 1
        if cc - cr: inventadas += 1
    P(f"respuestas en las que alguna cifra se perdió o cambió en la descomposición: {perdidas} de {len(detalle)}")
    P(f"respuestas con cifras en las afirmaciones que la respuesta no contenía: {inventadas} de {len(detalle)}")
    P("\n## Media por tipo")
    P("tipo | n | media | mediana | mín–máx | % con 1,00")
    for t, v in [("buena", buenas)] + list(malas.items()):
        if v: P(f"{t} | {len(v)} | {np.mean(v):.2f} | {np.median(v):.2f} | {min(v):.2f}–{max(v):.2f} | {100*np.mean([x == 1 for x in v]):.0f} %")
    P("\n## AUC (buena vs mala; IC95 % por bootstrap por pregunta para el conjunto de las malas, por respuesta para cada tipo)")
    sc3 = [(f["q_id"], f["tipo"], f["score"]) for f in filas]
    if buenas and todas_malas:
        lo, hi = auc_cluster_ic(sc3); P(f"buenas vs todas las malas: AUC {T1.auc(buenas, todas_malas):.3f} (IC por pregunta {lo:.3f}–{hi:.3f}) · n={len(buenas)} vs {len(todas_malas)}")
    for t, v in malas.items():
        if v and buenas:
            lo, hi = T1.auc_ic(buenas, v); P(f"buenas vs {t}: AUC {T1.auc(buenas, v):.3f} (IC {lo:.3f}–{hi:.3f}) · n={len(buenas)} vs {len(v)}")
    P("\n## Barrido de umbrales (BLOQUEAR si faithfulness < t)")
    P("t | buenas bloqueadas (error) | malas bloqueadas (acierto) | cifra_cambiada | inventada | ajena")
    for t in (0.50, 0.60, 0.70, 0.75, 0.80, 0.90, 1.00):
        bb = sum(x < t - 1e-9 for x in buenas); mb = sum(x < t - 1e-9 for x in todas_malas); lo, hi = T1.wilson(bb, len(buenas))
        det = " | ".join(f"{100*np.mean([x < t - 1e-9 for x in malas[k]]):.0f} %" if malas[k] else "–" for k in malas)
        P(f"{t:.2f} | {100*bb/max(1,len(buenas)):.0f} % (IC {lo:.0f}–{hi:.0f}) | {100*mb/max(1,len(todas_malas)):.0f} % | {det}")
    vals = sorted(set(buenas + todas_malas)); P(f"\nValores distintos de faithfulness observados: {len(vals)}")
    # comparación con la parte 1
    p1 = AQUI / f"resultados_faithfulness_{nombre}_{a.corpus}.csv"
    if p1.exists() and not a.stub:
        old = {}
        for r in csv.DictReader(open(p1, encoding="utf-8")):
            old[(r["q_id"], r["tipo"])] = float(r["score"]) if r["score"] not in ("", "None") else None
        new = {(f["q_id"], f["tipo"]): f["score"] for f in filas}
        par = [k for k in new if k in old and new[k] is not None and old[k] is not None]
        P(f"\n## Comparación pareada con la medición por frases (parte 1; {len(par)} respuestas comunes)")
        if len(par) > 5:
            d, lo, hi = auc_pair_diff(old, new)
            P(f"diferencia de AUC (descomposición − frases) = {d:+.3f} (IC por pregunta {lo:+.3f}, {hi:+.3f})")
            P("t | % de respuestas con decisión distinta entre las dos formas de medir (bloquear si < t)")
            for t in (0.70, 0.75, 1.00):
                dif = sum((new[k] < t - 1e-9) != (old[k] < t - 1e-9) for k in par); P(f"{t:.2f} | {100*dif/len(par):.0f} %")
            P(f"correlación de Spearman entre los dos scores: {float(np.corrcoef(np.argsort(np.argsort([old[k] for k in par])), np.argsort(np.argsort([new[k] for k in par])))[0,1]):.2f}")
    else:
        P("\n(Sin comparación pareada: no se encontró el CSV de la parte 1 para este juez y corpus.)")
    P("\n## Fallos (para el registro, también los malos)")
    cast = [f for f in filas if f["tipo"] == "buena" and f["score"] is not None and f["score"] < 1]
    pasan = [f for f in filas if f["tipo"] != "buena" and f["score"] == 1]
    P(f"Buenas castigadas (score < 1): {len(cast)} de {len(buenas)}")
    for f in cast[:8]: P(f"  · {f['q_id']} score {f['score']:.2f}: {f['respuesta'][:200]}")
    P(f"Malas que pasan con 1,00: {len(pasan)} de {len(todas_malas)}")
    for f in pasan[:8]: P(f"  · {f['q_id']} [{f['tipo']}]: {f['respuesta'][:200]}")
    P("\nMuestra de descomposiciones (primeras 3 respuestas distintas):")
    for tipo, resp, cl, oks in detalle[:3]: P(f"  [{tipo}] {resp[:160]}\n     → " + " | ".join(f"{'✔' if o else '✘' if o is False else '?'} {x[:90]}" for x, o in zip(cl, oks)))
    P("\nLímites: no es el código ni el prompt de RAGAS; malas fabricadas; datos sintéticos; un juez; la descomposición depende del modelo y del prompt.")
    out = AQUI / f"resultados_faithfulness2_{etiqueta}_{a.corpus}"
    open(str(out) + ".txt", "w", encoding="utf-8").write("\n".join(sal) + "\n")
    with open(str(out) + ".csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["q_id", "tipo", "n_frases", "n_afirm", "respaldadas", "score", "respuesta"]); w.writeheader(); w.writerows(filas)
    print(f"\nGuardado: {out}.txt y .csv")

if __name__ == "__main__":
    main()
