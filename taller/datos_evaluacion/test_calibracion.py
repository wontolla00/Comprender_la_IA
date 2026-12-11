"""Calibración de la confianza de un LLM local (manual, Cap. 3, §3.1b). Apoya o refuta con datos tres frases del manual:
  (1) «cuando el sistema dice 80 % de confianza, ¿acierta 8 de cada 10 veces?» -> reliability diagram, ECE y Brier de un LLM local sobre preguntas reales;
  (2) «Platt scaling… la opción correcta cuando tienes pocos datos; regresión isotónica… con pocos datos sobreajusta» -> ECE de test tras calibrar con
      n = 30, 60, 120, 240, 450 ejemplos, en muchas particiones;
  (3) «calibra siempre sobre un conjunto separado» -> ECE medido sobre los mismos datos con que se calibró frente a ECE sobre datos nuevos.
Uso (Windows, con Ollama en marcha):
    python test_calibracion.py --modelo qwen2.5:7b                          (en, es, fr; confianza por logprobs y verbalizada)
    python test_calibracion.py --modelo llama3.1:8b --idiomas es --modo verbal
    python test_calibracion.py --stub                                        (prueba de humo SIN modelo: LLM simulado)
Datos: Belebele (../Belebele/{eng_Latn,spa_Latn,fra_Latn}.jsonl, CC-BY-SA 4.0): 900 preguntas de opción múltiple (4 opciones) por idioma, escritas por humanos.
  Tarea: elegir la opción correcta dado el pasaje. Dos fuentes de confianza (se informa de ambas por separado):
  - logprob : probabilidad de la letra elegida (softmax sobre las logprobs de A–D del primer token). Requiere una versión de Ollama que devuelva logprobs
              (≥ 0.12.11, dato no verificado por mí: si tu versión no los devuelve, el script lo dice y sigue con --modo verbal).
  - verbal  : el modelo escribe «confianza» de 0 a 100 en su respuesta JSON (es lo que el manual describe como «dicen 90 y aciertan 75»).
Diseño (decidido antes de ver resultados):
  - Unidad estadística = pasaje (cada pasaje tiene 1–2 preguntas): los IC y las particiones agrupan por pasaje.
  - Métricas: exactitud, ECE con 10 intervalos de igual anchura, Brier, confianza media menos exactitud (sobreconfianza), AUROC de la confianza como detector de
    aciertos (discriminación; la calibración NO la cambia).
  - Experimento de calibración: R particiones aleatorias por pasajes (mitad calibración, mitad prueba). Para cada n, se toman n ejemplos del conjunto de calibración,
    se ajustan Platt (sigmoide sobre el logit de la confianza) e isotónica (PAV) y se miden ECE y Brier en el conjunto de prueba (el mismo para todos los métodos).
    Se informa de la media y del intervalo central del 95 % de las R particiones, y de en qué fracción de particiones gana la isotónica a Platt.
  - Límites declarados: un solo modelo a la vez; tarea de comprensión lectora con 4 opciones (el 25 % es el azar); el ECE sobre ~1.350 ejemplos de prueba tiene ruido
    propio (por eso se compara siempre sobre el mismo conjunto de prueba); Belebele es público y puede estar en el entrenamiento del modelo; los prompts van en español.
Salidas: resultados_calibracion_<modelo>.txt y .csv (una fila por pregunta y modo); caché cache_calibracion_<modelo>.json (se puede interrumpir y relanzar)."""
import json, re, sys, pathlib, argparse, urllib.request, urllib.error, hashlib, csv, time, hashlib as H
import numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
BEL = AQUI.parent / "Belebele"
LANGS = {"en": "eng_Latn", "es": "spa_Latn", "fr": "fra_Latn"}
LET = "ABCD"
P_LOGPROB = ("Lee el pasaje y responde la pregunta de opción múltiple. Responde SOLO con la letra de la opción correcta (A, B, C o D).\n\n"
             "PASAJE:\n{p}\n\nPREGUNTA:\n{q}\n\nA) {a}\nB) {b}\nC) {c}\nD) {d}\n\nRespuesta:")
P_VERBAL = ("Lee el pasaje y responde la pregunta de opción múltiple. Indica la letra de la opción correcta y tu confianza de 0 a 100 en que esa letra es correcta.\n\n"
            "PASAJE:\n{p}\n\nPREGUNTA:\n{q}\n\nA) {a}\nB) {b}\nC) {c}\nD) {d}\n\nResponde SOLO con JSON: {{\"respuesta\": \"A|B|C|D\", \"confianza\": 0-100}}")

def cargar(idioma, n):
    rows = [json.loads(l) for l in open(BEL / f"{LANGS[idioma]}.jsonl", encoding="utf-8")]
    out = []
    for i, r in enumerate(rows[:n] if n else rows):
        out.append(dict(id=f"{idioma}{i}", idioma=idioma, pasaje="",
                        link=r["link"], p=r["flores_passage"], q=r["question"], o=[r[f"mc_answer{k}"] for k in range(1, 5)], gold=int(r["correct_answer_num"]) - 1))
    return out

def ollama(modelo, url, prompt, **extra):
    body = {"model": modelo, "stream": False, "options": {"temperature": 0, "seed": 0}, "messages": [{"role": "user", "content": prompt}]}
    body.update(extra)
    req = urllib.request.Request(url.rstrip("/") + "/api/chat", data=json.dumps(body).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode("utf-8"))

def llamar_logprob(modelo, url, it):
    body = dict(options={"temperature": 0, "seed": 0, "num_predict": 3}, logprobs=True, top_logprobs=20)
    r = ollama(modelo, url, P_LOGPROB.format(p=it["p"], q=it["q"], a=it["o"][0], b=it["o"][1], c=it["o"][2], d=it["o"][3]), **body)
    lp = r.get("logprobs") or (r.get("message") or {}).get("logprobs")
    if not lp: return "SIN_LOGPROBS"
    cand = {}
    for primero in lp[:3]:                           # el primer token con letra A–D (puede haber un espacio delante)
        tops = primero.get("top_logprobs") or [primero]
        for t in tops:
            k = (t.get("token") or "").strip().strip(")").upper()
            if k in tuple(LET): cand[k] = max(cand.get(k, -1e9), t["logprob"])
        if cand: break
    if len(cand) < 2 and not cand: return None
    ls = np.array([cand.get(c, -1e9) for c in LET]); pr = np.exp(ls - ls.max()); pr = pr / pr.sum()
    k = int(pr.argmax()); return (k, float(pr[k]))

def llamar_verbal(modelo, url, it):
    r = ollama(modelo, url, P_VERBAL.format(p=it["p"], q=it["q"], a=it["o"][0], b=it["o"][1], c=it["o"][2], d=it["o"][3]), format="json")
    try:
        d = json.loads(r["message"]["content"]); k = LET.index(str(d["respuesta"]).strip().upper()[0]); c = float(str(d["confianza"]).strip().rstrip("%"))
        if not 0 <= c <= 100: return None
        return (k, c / 100.0)
    except Exception:
        return None

def llamar_stub(it, modo):
    rnd = np.random.default_rng(int(H.sha1((it["id"] + modo).encode()).hexdigest()[:8], 16))
    conf = float(np.clip(rnd.beta(6, 1.2), 0.3, 0.999)) if modo == "verbal" else float(np.clip(rnd.beta(5, 1.5), 0.25, 0.999))
    ok = rnd.random() < (0.55 + 0.35 * conf) * 0.95                  # sobreconfianza a propósito
    return (it["gold"] if ok else int((it["gold"] + 1 + rnd.integers(0, 3)) % 4), conf)

# ---------- métricas y calibradores (solo numpy) ----------
def ece(conf, ok, bins=10):
    conf = np.asarray(conf, float); ok = np.asarray(ok, float)
    idx = np.minimum((conf * bins).astype(int), bins - 1); e = 0.0
    for b in range(bins):
        m = idx == b
        if m.any(): e += m.mean() * abs(conf[m].mean() - ok[m].mean())
    return float(e)
def brier(conf, ok): return float(np.mean((np.asarray(conf, float) - np.asarray(ok, float)) ** 2))
def auroc(conf, ok):
    conf = np.asarray(conf, float); ok = np.asarray(ok, bool)
    a, b = conf[ok], conf[~ok]
    if len(a) == 0 or len(b) == 0: return float("nan")
    r = np.argsort(np.argsort(np.concatenate([a, b]))) + 1.0
    # rango medio para empates
    allv = np.concatenate([a, b]); order = np.argsort(allv, kind="mergesort"); ranks = np.empty(len(allv)); ranks[order] = np.arange(1, len(allv) + 1)
    for v in np.unique(allv):
        m = allv == v
        if m.sum() > 1: ranks[m] = ranks[m].mean()
    return float((ranks[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(b)))
def logit(p): p = np.clip(p, 1e-3, 1 - 1e-3); return np.log(p / (1 - p))
def platt_fit(conf, ok, it=100, l2=1e-3):
    """Platt scaling: regresión logística sobre el logit de la confianza. v2 (11/12/2026): x estandarizada, penalización L2 en ambos parámetros y
    búsqueda de línea; la v1 (Newton sin búsqueda de línea) divergía cuando casi todas las confianzas eran ≈1 (pesos del orden de 1e6)."""
    x = logit(np.asarray(conf, float)); y = np.asarray(ok, float)
    if y.min() == y.max(): return ("const", float(y.mean()))
    mu, sd = x.mean(), max(float(x.std()), 1e-6)
    X = np.stack([(x - mu) / sd, np.ones_like(x)], 1); n = len(y)
    def f(w):
        z = np.clip(X @ w, -30, 30); return float(np.mean(np.logaddexp(0, z) - y * z) + 0.5 * l2 * (w @ w))
    w = np.array([0.0, float(np.log(y.mean() / (1 - y.mean())))])
    for _ in range(it):
        z = np.clip(X @ w, -30, 30); p = 1 / (1 + np.exp(-z)); g = X.T @ (p - y) / n + l2 * w
        Hm = (X.T * (p * (1 - p))) @ X / n + l2 * np.eye(2); step = np.linalg.solve(Hm, g)
        t = 1.0; f0 = f(w)
        while f(w - t * step) > f0 - 1e-4 * t * (g @ step) and t > 1e-8: t *= 0.5
        w = w - t * step
        if np.abs(t * step).max() < 1e-9: break
    return ("platt", w, mu, sd)
def platt_pred(m, conf):
    if m[0] == "const": return np.full(len(conf), m[1])
    z = ((logit(np.asarray(conf, float)) - m[2]) / m[3]) * m[1][0] + m[1][1]
    return 1 / (1 + np.exp(-np.clip(z, -30, 30)))
def iso_fit(conf, ok):
    conf = np.asarray(conf, float); ok = np.asarray(ok, float); o = np.argsort(conf, kind="mergesort"); x = conf[o]; y = ok[o]
    ux, inv = np.unique(x, return_inverse=True); sy = np.bincount(inv, y); sw = np.bincount(inv).astype(float)
    vals = list(sy / sw); ws = list(sw); xs = [[v] for v in ux]
    i = 0
    while i < len(vals) - 1:                                # PAV por bloques
        if vals[i] > vals[i + 1] + 1e-15:
            tw = ws[i] + ws[i + 1]; vals[i] = (vals[i] * ws[i] + vals[i + 1] * ws[i + 1]) / tw; ws[i] = tw; xs[i] += xs[i + 1]
            del vals[i + 1], ws[i + 1], xs[i + 1]; i = max(i - 1, 0)
        else: i += 1
    lo = np.array([b[0] for b in xs]); return (lo, np.array(vals))
def iso_pred(m, conf):
    lo, v = m; j = np.searchsorted(lo, np.asarray(conf, float), side="right") - 1; return v[np.clip(j, 0, len(v) - 1)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default=""); ap.add_argument("--url", default="http://localhost:11434")
    ap.add_argument("--idiomas", default="en,es,fr"); ap.add_argument("--modo", default="logprob,verbal")
    ap.add_argument("--n", type=int, default=0, help="preguntas por idioma (0 = las 900)"); ap.add_argument("--R", type=int, default=300)
    ap.add_argument("--stub", action="store_true")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    if not a.stub and not a.modelo: sys.exit("Falta --modelo (p. ej. --modelo qwen2.5:7b; mira `ollama list`), o usa --stub.")
    nombre = "stub" if a.stub else re.sub(r"[^\w.-]+", "_", a.modelo)
    modos = [m for m in a.modo.split(",") if m]; idiomas = [i for i in a.idiomas.split(",") if i]
    cache_p = AQUI / f"cache_calibracion_{nombre}.json"; cache = json.load(open(cache_p, encoding="utf-8")) if cache_p.exists() else {}
    guardar = lambda: json.dump(cache, open(cache_p, "w", encoding="utf-8"), ensure_ascii=False)
    items = [it for l in idiomas for it in cargar(l, a.n)]
    # pasaje = texto del pasaje (los dos ítems del mismo pasaje comparten cluster)
    for it in items: it["pasaje"] = H.sha1((it["idioma"] + it["p"]).encode()).hexdigest()[:12]
    t0 = time.time(); llam = 0; avisos = []
    res = {m: [] for m in modos}
    for ci, it in enumerate(items, 1):
        for m in modos:
            k = m + "|" + H.sha1((nombre + it["id"] + it["p"][:50] + it["q"]).encode()).hexdigest()
            if k not in cache:
                try:
                    cache[k] = llamar_stub(it, m) if a.stub else (llamar_logprob(a.modelo, a.url, it) if m == "logprob" else llamar_verbal(a.modelo, a.url, it)); llam += 1
                except (urllib.error.URLError, OSError, KeyError) as e:
                    guardar(); sys.exit(f"No pude hablar con Ollama ({e}). ¿Está en marcha y existe '{a.modelo}'? Relanza: continúa donde quedó.")
            v = cache[k]
            if v == "SIN_LOGPROBS":
                if "logprob" in modos and m == "logprob":
                    guardar(); modos.remove("logprob"); avisos.append("Tu versión de Ollama no devolvió logprobs: se omite el modo logprob (actualiza Ollama o usa solo --modo verbal)."); del cache[k]; res.pop("logprob", None); print(avisos[-1]); break
                continue
            if v is None: res[m].append((it, None)); continue
            res[m].append((it, (v[0], float(v[1]))))
        if ci % 100 == 0: guardar(); print(f"  {ci}/{len(items)} preguntas · {llam} llamadas nuevas · {time.time()-t0:.0f}s", flush=True)
    guardar()

    sal = []; Pf = lambda s="": (print(s), sal.append(s))
    Pf(f"# Calibración de la confianza · modelo={nombre} · Belebele ({', '.join(idiomas)}) · {len(items)//len(idiomas)} preguntas por idioma · R={a.R} particiones")
    for av in avisos: Pf("AVISO: " + av)
    filas = []
    rnd = np.random.default_rng(0)
    for m in res:
        for lang in idiomas:
            datos = [(it, v) for it, v in res[m] if it["idioma"] == lang]
            inval = sum(v is None for _, v in datos); datos = [(it, v) for it, v in datos if v is not None]
            if len(datos) < 60: Pf(f"\n## {m} · {lang}: datos insuficientes ({len(datos)})"); continue
            conf = np.array([v[1] for _, v in datos]); ok = np.array([v[0] == it["gold"] for it, v in datos]); pas = np.array([it["pasaje"] for it, _ in datos])
            for it, v in datos: filas.append(dict(modo=m, idioma=lang, id=it["id"], pasaje=it["pasaje"], elegida=LET[v[0]], correcta=LET[it["gold"]], confianza=round(v[1], 4), acierto=int(v[0] == it["gold"])))
            ups = np.unique(pas); idx_p = {p: np.where(pas == p)[0] for p in ups}
            def boot(f, B=1000):
                vs = []
                for _ in range(B):
                    sel = np.concatenate([idx_p[p] for p in rnd.choice(ups, len(ups))]); vs.append(f(conf[sel], ok[sel]))
                return float(np.percentile(vs, 2.5)), float(np.percentile(vs, 97.5))
            acc_lo, acc_hi = boot(lambda c, o: o.mean()); e_lo, e_hi = boot(lambda c, o: ece(c, o))
            Pf(f"\n## {m} · {lang}: n={len(datos)} (respuestas inválidas excluidas: {inval})")
            Pf(f"exactitud {ok.mean():.3f} (IC {acc_lo:.3f}–{acc_hi:.3f}) · confianza media {conf.mean():.3f} · sobreconfianza media {conf.mean()-ok.mean():+.3f}")
            Pf(f"ECE {ece(conf, ok):.3f} (IC {e_lo:.3f}–{e_hi:.3f}) · Brier {brier(conf, ok):.3f} · AUROC de la confianza como detector de aciertos {auroc(conf, ok):.3f}")
            Pf(f"confianza ≥ 0,99 en el {100*np.mean(conf >= 0.99):.0f} % de las respuestas (acierto en ese grupo: {100*ok[conf >= 0.99].mean() if (conf >= 0.99).any() else float('nan'):.0f} %)")
            Pf("intervalo de confianza | n | confianza media | exactitud real")
            bi = np.minimum((conf * 10).astype(int), 9)
            for b in range(10):
                mm = bi == b
                if mm.any(): Pf(f"{b/10:.1f}–{(b+1)/10:.1f} | {mm.sum()} | {conf[mm].mean():.2f} | {ok[mm].mean():.2f}")
            # experimento de calibración
            Pf(f"\nCalibración (Platt frente a isotónica), prueba en pasajes no usados. media [intervalo 95 % de {a.R} particiones]")
            Pf("n de calibración | ECE sin calibrar | ECE Platt | ECE isotónica | Brier sin calibrar | Brier Platt | Brier isotónica | % particiones donde gana isotónica (ECE) | ECE isotónica SOBRE LOS DATOS DE AJUSTE (0 por construcción: no informa) | Brier isotónica SOBRE LOS DATOS DE AJUSTE (frente al de prueba)")
            for n in (30, 60, 120, 240, 450):
                rr = {k: [] for k in ("raw", "pl", "is", "braw", "bpl", "bis", "ajuste", "bajuste")}
                for r in range(a.R):
                    perm = rnd.permutation(ups); cal_p = set(perm[: len(perm) // 2]); cal = np.array([i for i in range(len(pas)) if pas[i] in cal_p]); te = np.array([i for i in range(len(pas)) if pas[i] not in cal_p])
                    if n > len(cal) or len(te) < 100: continue
                    s = rnd.choice(cal, n, replace=False); pm = platt_fit(conf[s], ok[s]); im = iso_fit(conf[s], ok[s])
                    pp = platt_pred(pm, conf[te]); ip = iso_pred(im, conf[te])
                    rr["raw"].append(ece(conf[te], ok[te])); rr["pl"].append(ece(pp, ok[te])); rr["is"].append(ece(ip, ok[te]))
                    rr["braw"].append(brier(conf[te], ok[te])); rr["bpl"].append(brier(pp, ok[te])); rr["bis"].append(brier(ip, ok[te]))
                    rr["ajuste"].append(ece(iso_pred(im, conf[s]), ok[s])); rr["bajuste"].append(brier(iso_pred(im, conf[s]), ok[s]))
                if not rr["raw"]: continue
                f = lambda k: f"{np.mean(rr[k]):.3f} [{np.percentile(rr[k],2.5):.3f}–{np.percentile(rr[k],97.5):.3f}]"
                gana = 100 * np.mean(np.array(rr["is"]) < np.array(rr["pl"]))
                Pf(f"{n} | {f('raw')} | {f('pl')} | {f('is')} | {np.mean(rr['braw']):.3f} | {np.mean(rr['bpl']):.3f} | {np.mean(rr['bis']):.3f} | {gana:.0f} % | {np.mean(rr['ajuste']):.3f} | {np.mean(rr['bajuste']):.3f}")
    Pf("\nEl script solo mide: qué frase del manual apoyan o contradicen estos números se decide al leerlos y se anota en el registro.")
    Pf("Límites: un modelo; 4 opciones (azar = 25 %); posible contaminación de Belebele; ECE con 10 intervalos sensible al número de datos; prompts en español.")
    out = AQUI / f"resultados_calibracion_{nombre}"
    open(str(out) + ".txt", "w", encoding="utf-8").write("\n".join(sal) + "\n")
    if filas:
        with open(str(out) + ".csv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
    print(f"\nGuardado: {out}.txt y .csv")

if __name__ == "__main__":
    main()
