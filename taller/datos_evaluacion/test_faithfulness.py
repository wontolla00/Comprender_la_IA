"""Test de separación de la faithfulness (manual, Cap. 3, §3.4 y §3.7).
Pregunta que responde: ¿un juez local distingue respuestas buenas de respuestas malas con la métrica «fracción de afirmaciones
respaldadas por el contexto», y dónde se separan? Sirve para poner el umbral con datos propios en vez de elegir 0,7 o 0,75 a ojo.

Uso (Windows, con Ollama en marcha):
    python test_faithfulness.py --juez qwen2.5:7b                 (usa corpus A, 40 preguntas, español)
    python test_faithfulness.py --juez llama3.1:8b --corpus B --n 60
    python test_faithfulness.py --stub                            (prueba de humo SIN modelo: juez falso por solape de palabras)
Qué hace:
  1. Toma preguntas del banco (corpus_A.json o corpus_B.json), cuyo contexto es el documento fuente completo.
  2. Respuesta BUENA = 3 frases del documento (los hechos que responden la pregunta + otros hechos del mismo documento).
     Respuestas MALAS (se parte de la buena y se cambia UNA cosa, con reglas fijas, sin LLM):
       cifra_cambiada : una cifra de una frase se sustituye por otra (n<10: n+2; si no, n*1,5).
       inventada      : se añade una frase genérica y plausible que el documento no dice.
       ajena          : una frase se sustituye por un hecho de OTRO documento.
  3. Descompone la respuesta en frases (cada frase = una afirmación; NO es la descomposición con LLM de RAGAS) y pregunta al juez
     si el contexto respalda cada una. faithfulness = frases respaldadas / frases totales. Temperatura 0, semilla 0.
  4. Informa de la media por tipo, el AUC (probabilidad de que una buena puntúe más que una mala, con IC por bootstrap),
     un barrido de umbrales (bloquear si faithfulness < t) y los casos en los que el juez falla (buenas castigadas, malas que pasan).
Qué NO es: no usa el código de RAGAS ni mide respuestas malas reales de un sistema. Las malas son fabricadas, más fáciles que las reales.
Las llamadas al juez se guardan en cache_faithfulness_<juez>.json: si se interrumpe, al relanzar continúa donde quedó.
Nada se corrige: es una medición. Los datos son sintéticos. Salidas: resultados_faithfulness_<juez>_<corpus>.txt y .csv"""
import json, re, sys, random, pathlib, argparse, urllib.request, urllib.error, hashlib, csv, time
import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
INVENTADAS = [
    "Esta norma se revisa cada año en el comité de dirección.",
    "El incumplimiento puede dar lugar a una sanción disciplinaria.",
    "La norma entró en vigor en enero de 2019.",
    "Las excepciones deben ser aprobadas por el director general.",
    "El departamento jurídico supervisa su aplicación.",
    "Se aplica también a los proveedores externos.",
    "El personal en prácticas queda excluido de esta medida.",
    "La medida fue adoptada tras una auditoría externa.",
    "Cualquier cambio se comunica por correo a toda la plantilla.",
    "Los representantes sindicales deben ser consultados antes de aplicarla.",
]
NUM = re.compile(r"\d+(?:[.,]\d+)?")

def con_punto(t):
    t = t.strip()
    return t if t[-1:] in ".!?" else t + "."

def frases(texto):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", texto.strip()) if s.strip()]

def cambiar_numero(s):
    m = NUM.search(s)
    if not m: return None
    tok = m.group(0); x = float(tok.replace(",", "."))
    nuevo = x + 2 if x < 10 else round(x * 1.5)
    if "." in tok or "," in tok:
        nt = (f"{nuevo:.1f}".replace(".", ",") if "," in tok else f"{nuevo:.1f}")
    else:
        nt = str(int(nuevo))
    return s[:m.start()] + nt + s[m.end():] if nt != tok else None

def construir(corpus, n, seed, idioma):
    rnd = random.Random(seed)
    docs = {d["doc_id"]: d for d in corpus["documents"]}
    hechos = {i: [(f["fact_id"], f["text"][idioma]) for f in d["facts"]
                  if idioma in f["text"] and f.get("literal", {}).get(idioma, True)] for i, d in docs.items()}
    qs = [q for q in corpus["answerable"] if not q.get("excluir") and q["doc_id"] in docs
          and idioma in q["text"] and len(hechos[q["doc_id"]]) >= 3 and idioma in docs[q["doc_id"]]["text"]]
    rnd.shuffle(qs)
    casos, por_doc = [], {}
    for q in qs:
        if len(casos) >= n: break
        if por_doc.get(q["doc_id"], 0) >= 3: continue
        hs = dict(hechos[q["doc_id"]])
        oro = [hs[f] for f in q["fact_ids"] if f in hs]
        if not oro: continue
        resto = [t for f, t in hechos[q["doc_id"]] if t not in oro]
        base = [con_punto(t) for t in (oro + rnd.sample(resto, min(len(resto), max(0, 3 - len(oro)))))[:3]]
        if len(base) < 3: continue
        ctx = docs[q["doc_id"]]["text"][idioma]
        por_doc[q["doc_id"]] = por_doc.get(q["doc_id"], 0) + 1
        c = {"q_id": q["q_id"], "pregunta": q["text"][idioma], "contexto": ctx, "variantes": {"buena": " ".join(base)}}
        # cifra cambiada: primera frase de la base con cifra
        for i, s in enumerate(base):
            ns = cambiar_numero(s)
            if ns:
                c["variantes"]["cifra_cambiada"] = " ".join(base[:i] + [ns] + base[i + 1:]); break
        c["variantes"]["inventada"] = " ".join(base + [rnd.choice(INVENTADAS)])
        ajenos = [con_punto(t) for i2, hh in hechos.items() if i2 != q["doc_id"] for _, t in hh if t not in ctx]
        if ajenos:
            j = rnd.randrange(len(base))
            c["variantes"]["ajena"] = " ".join(base[:j] + [rnd.choice(ajenos)] + base[j + 1:])
        casos.append(c)
    return casos

def juez_stub(ctx, claim):
    pal = [w for w in re.findall(r"\w+", claim.lower()) if len(w) > 3]
    cw = set(re.findall(r"\w+", ctx.lower()))
    return (sum(w in cw for w in pal) / max(1, len(pal))) >= 0.8

PROMPT = ("Eres un verificador estricto. Decide si la AFIRMACIÓN se puede deducir ÚNICAMENTE del CONTEXTO. "
          "Si el contexto no la dice, la contradice o cambia una cifra, responde false. No uses conocimiento externo.\n\n"
          "CONTEXTO:\n{ctx}\n\nAFIRMACIÓN:\n{claim}\n\nResponde SOLO con JSON: {{\"respalda\": true}} o {{\"respalda\": false}}")

def juez_ollama(modelo, url, ctx, claim):
    body = {"model": modelo, "stream": False, "format": "json", "options": {"temperature": 0, "seed": 0},
            "messages": [{"role": "user", "content": PROMPT.format(ctx=ctx, claim=claim)}]}
    req = urllib.request.Request(url.rstrip("/") + "/api/chat", data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        txt = json.loads(r.read().decode("utf-8"))["message"]["content"]
    try:
        v = json.loads(txt).get("respalda")
        if isinstance(v, bool): return v
        if isinstance(v, str): return v.strip().lower() in ("true", "sí", "si", "yes")
    except Exception:
        pass
    m = re.search(r"respalda\W+(true|false)", txt, re.I)
    return None if not m else m.group(1).lower() == "true"

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    ph = k / n; den = 1 + z * z / n; c = (ph + z * z / (2 * n)) / den
    h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return max(0.0, 100 * (c - h)), min(100.0, 100 * (c + h))

def auc(a, b):
    if not a or not b: return float("nan")
    return float(np.mean([(1.0 if x > y else 0.5 if x == y else 0.0) for x in a for y in b]))

def auc_ic(a, b, rep=1000, seed=0):
    rnd = np.random.default_rng(seed)
    v = [auc(list(rnd.choice(a, len(a))), list(rnd.choice(b, len(b)))) for _ in range(rep)]
    return float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--juez", default="", help="nombre del modelo en Ollama (ver `ollama list`)")
    ap.add_argument("--url", default="http://localhost:11434")
    ap.add_argument("--corpus", default="A", choices=["A", "B"])
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--idioma", default="es")
    ap.add_argument("--stub", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if not a.stub and not a.juez:
        sys.exit("Falta --juez (p. ej. --juez qwen2.5:7b). Mira tus modelos con `ollama list`, o usa --stub para una prueba de humo.")
    nombre = "stub" if a.stub else re.sub(r"[^\w.-]+", "_", a.juez)
    corpus = json.load(open(AQUI / f"corpus_{a.corpus}.json", encoding="utf-8"))
    casos = construir(corpus, a.n, a.seed, a.idioma)
    cache_p = AQUI / f"cache_faithfulness_{nombre}.json"
    cache = json.load(open(cache_p, encoding="utf-8")) if cache_p.exists() else {}
    fallos = 0; t0 = time.time(); llamadas = 0
    filas = []
    for ci, c in enumerate(casos, 1):
        for tipo, resp in c["variantes"].items():
            cl = frases(resp); oks = []
            for f in cl:
                k = hashlib.sha1((nombre + "|" + c["contexto"] + "|" + f).encode("utf-8")).hexdigest()
                if k not in cache:
                    try:
                        cache[k] = juez_stub(c["contexto"], f) if a.stub else juez_ollama(a.juez, a.url, c["contexto"], f)
                    except (urllib.error.URLError, OSError, KeyError) as e:
                        json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
                        sys.exit(f"No pude hablar con Ollama ({e}). ¿Está en marcha y existe el modelo '{a.juez}'? Relanza: continúa donde quedó.")
                    llamadas += 1
                v = cache[k]
                if v is None: fallos += 1
                oks.append(v)
            val = [x for x in oks if x is not None]
            sc = (sum(val) / len(val)) if val else None
            filas.append({"q_id": c["q_id"], "tipo": tipo, "n_frases": len(cl), "respaldadas": sum(val), "score": sc, "respuesta": resp})
        if ci % 5 == 0:
            json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
            print(f"  {ci}/{len(casos)} casos · {llamadas} llamadas nuevas · {time.time()-t0:.0f}s", flush=True)
    json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)

    sal = []; P = lambda s="": (print(s), sal.append(s))
    P(f"# Faithfulness: separación buenas/malas · juez={nombre} · corpus {a.corpus} · {a.idioma} · {len(casos)} preguntas · semilla {a.seed}")
    P(f"Respuestas: {len(filas)} · juicios con formato inválido (excluidos): {fallos}")
    buenas = [f["score"] for f in filas if f["tipo"] == "buena" and f["score"] is not None]
    malas = {t: [f["score"] for f in filas if f["tipo"] == t and f["score"] is not None] for t in ("cifra_cambiada", "inventada", "ajena")}
    todas_malas = [x for v in malas.values() for x in v]
    P("\n## Media por tipo")
    P("tipo | n | media | mediana | mín–máx | % con 1,00")
    for t, v in [("buena", buenas)] + list(malas.items()):
        if v: P(f"{t} | {len(v)} | {np.mean(v):.2f} | {np.median(v):.2f} | {min(v):.2f}–{max(v):.2f} | {100*np.mean([x == 1 for x in v]):.0f} %")
    P("\n## AUC (probabilidad de que una buena puntúe más que una mala; 0,5 = azar, 1 = separación perfecta; IC 95 % por bootstrap)")
    for t, v in [("todas las malas", todas_malas)] + list(malas.items()):
        if v and buenas:
            lo, hi = auc_ic(buenas, v); P(f"buenas vs {t}: AUC {auc(buenas, v):.3f} (IC {lo:.3f}–{hi:.3f}) · n={len(buenas)} vs {len(v)}")
    P("\n## Barrido de umbrales (regla: BLOQUEAR si faithfulness < t)")
    P("t | buenas bloqueadas (error) | malas bloqueadas (acierto) | cifra_cambiada | inventada | ajena")
    for t in (0.50, 0.60, 0.65, 0.70, 0.75, 0.80, 0.90, 1.00):
        bb = sum(x < t - 1e-9 for x in buenas); mb = sum(x < t - 1e-9 for x in todas_malas)
        lo, hi = wilson(bb, len(buenas))
        det = " | ".join(f"{100*np.mean([x < t - 1e-9 for x in malas[k]]):.0f} %" if malas[k] else "–" for k in malas)
        P(f"{t:.2f} | {100*bb/max(1,len(buenas)):.0f} % (IC {lo:.0f}–{hi:.0f}) | {100*mb/max(1,len(todas_malas)):.0f} % | {det}")
    vals = sorted(set(buenas + todas_malas))
    P(f"\nValores distintos de faithfulness observados: {len(vals)} → {', '.join(f'{v:.2f}' for v in vals)}")
    if len(vals) <= 6:
        P("AVISO: con tan pocos valores posibles, umbrales como 0,70 y 0,75 son equivalentes en esta prueba; no se pueden distinguir.")
    best = None
    for t in vals:
        acc = (np.mean([x >= t for x in buenas]) + np.mean([x < t for x in todas_malas])) / 2
        if best is None or acc > best[0] + 1e-12: best = (acc, t)
    if best: P(f"Umbral con mejor exactitud equilibrada (aceptar si ≥ t): t = {best[1]:.2f} → {100*best[0]:.0f} %. Con n={len(buenas)} buenas, desconfía de diferencias pequeñas.")
    P("\n## Fallos del juez (para el registro, también los malos)")
    cast = [f for f in filas if f["tipo"] == "buena" and f["score"] is not None and f["score"] < 1]
    pasan = [f for f in filas if f["tipo"] != "buena" and f["score"] == 1]
    P(f"Buenas castigadas (score < 1): {len(cast)} de {len(buenas)}")
    for f in cast[:10]: P(f"  · {f['q_id']} score {f['score']:.2f}: {f['respuesta'][:200]}")
    P(f"Malas que pasan con 1,00: {len(pasan)} de {len(todas_malas)}")
    for f in pasan[:10]: P(f"  · {f['q_id']} [{f['tipo']}]: {f['respuesta'][:200]}")
    P("\nLímites: respuestas malas fabricadas (más fáciles que las reales); frases como afirmaciones (no descomposición con LLM); un solo juez; datos sintéticos.")
    out = AQUI / f"resultados_faithfulness_{nombre}_{a.corpus}"
    open(str(out) + ".txt", "w", encoding="utf-8").write("\n".join(sal) + "\n")
    with open(str(out) + ".csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["q_id", "tipo", "n_frases", "respaldadas", "score", "respuesta"]); w.writeheader(); w.writerows(filas)
    print(f"\nGuardado: {out}.txt y .csv")

if __name__ == "__main__":
    main()
