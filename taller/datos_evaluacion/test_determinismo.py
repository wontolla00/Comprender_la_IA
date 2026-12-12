# -*- coding: utf-8 -*-
"""Determinismo de la inferencia con Ollama a temperatura 0 (inspirado en
He y Thinking Machines Lab, 10/09/2025). Solo biblioteca estándar.

Mide cuántas completions distintas salen al repetir el MISMO prompt con
temperature=0 y seed fija, en varias condiciones:
  A  secuencial: una petición cada vez (línea base)
  B  con carga: K peticiones de fondo en paralelo (cambia el tamaño de lote
     SOLO si el servidor tiene OLLAMA_NUM_PARALLEL > 1; si no, se encolan)
  C  num_batch distinto (tamaño del lote de prefill): 512 / 128 / 32
  D  caché fría vs caliente: descarga el modelo (keep_alive=0) antes de cada
     petición "fría" y la compara con la "caliente" (prefijo en caché)

Uso (Windows, cmd):
  python test_determinismo.py --modelo qwen2.5:7b --n 50 --parallel 1
  (reiniciar Ollama con OLLAMA_NUM_PARALLEL=4 y repetir con --parallel 4)
Salida: resultados_determinismo_<modelo>_p<parallel>[etiqueta].txt / .csv / _textos.json (y _logprobs.json con --logprobs)
"""
import argparse, json, threading, time, urllib.request, collections, csv, sys

HOST = "http://localhost:11434"
PROMPT_EN = "Tell me about Richard Feynman"
PROMPT_ES = "Cuéntame con detalle quién fue Richard Feynman."
FONDO = ["Explica cómo funciona un motor diésel.",
         "Resume la historia de la Revolución Francesa.",
         "Escribe un poema sobre el mar.",
         "Explica qué es una red neuronal.",
         "Describe el ciclo del agua.",
         "¿Qué es la entropía en termodinámica?"]


def post(path, body, timeout=600):
    req = urllib.request.Request(HOST + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def version_ollama():
    """Versión del servidor (GET /api/version); 'desconocida' si no responde."""
    try:
        with urllib.request.urlopen(HOST + "/api/version", timeout=10) as r:
            return json.loads(r.read()).get("version", "desconocida")
    except Exception as e:
        return f"desconocida ({type(e).__name__})"


LP_ON = False      # se activa con --logprobs; las peticiones de fondo y el calentamiento lo ignoran
LP_TOP = 5
LP_BUF = []        # un registro compacto por petición con logprobs, en orden de ejecución


def generar(modelo, prompt, ntok, seed, extra=None, keep_alive=None, logprobs=None):
    """Devuelve (texto, logprobs). logprobs=None sigue a LP_ON; False lo desactiva."""
    usar = LP_ON if logprobs is None else logprobs
    opts = {"temperature": 0, "seed": seed, "num_predict": ntok}
    if extra:
        opts.update(extra)
    body = {"model": modelo, "prompt": prompt, "stream": False, "options": opts}
    if keep_alive is not None:
        body["keep_alive"] = keep_alive
    if usar:
        body["logprobs"] = True
        body["top_logprobs"] = LP_TOP
    r = post("/api/generate", body)
    lp = r.get("logprobs")
    if usar:
        # compacto: [token, logprob, [[token, logprob], ...]] por token generado (sin bytes)
        LP_BUF.append([[t.get("token"), t.get("logprob"),
                        [[u.get("token"), u.get("logprob")] for u in (t.get("top_logprobs") or [])]]
                       for t in (lp or [])])
    return r["response"], lp


def divergencia(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]:
            return i
    return n if len(a) != len(b) else -1


def resumen(textos):
    c = collections.Counter(textos)
    moda, nmoda = c.most_common(1)[0]
    divs = [divergencia(moda, t) for t in textos if t != moda]
    return {"n": len(textos), "unicas": len(c), "moda": nmoda,
            "div_min": min(divs) if divs else None,
            "div_med": sorted(divs)[len(divs) // 2] if divs else None}


def fondo(modelo, k, parar):
    def run(i):
        j = 0
        while not parar.is_set():
            try:
                generar(modelo, FONDO[(i + j) % len(FONDO)], 150, 100 + i + j, logprobs=False)
            except Exception:
                time.sleep(1)
            j += 1
    hs = [threading.Thread(target=run, args=(i,), daemon=True) for i in range(k)]
    for h in hs:
        h.start()
    return hs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="qwen2.5:7b")
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--ntok", type=int, default=300)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--parallel", type=int, default=1,
                    help="valor de OLLAMA_NUM_PARALLEL con el que arrancaste el servidor (solo etiqueta)")
    ap.add_argument("--carga", type=int, default=3, help="peticiones de fondo en la condición B")
    ap.add_argument("--conds", default="ABCD")
    ap.add_argument("--prompt", choices=["en", "es"], default="en")
    ap.add_argument("--logprobs", action="store_true",
                    help="pide logprobs (y top_logprobs) y los guarda en <base>_logprobs.json; ojo: puede cambiar el camino de cómputo, trátese como otra condición")
    ap.add_argument("--top", type=int, default=5, help="top_logprobs por token con --logprobs")
    ap.add_argument("--etiqueta", default="", help="sufijo para los ficheros de salida (p. ej. b -> ..._p1b.*), para no pisar una tanda anterior")
    a = ap.parse_args()
    global LP_ON, LP_TOP
    LP_ON, LP_TOP = a.logprobs, a.top
    lps_por = {}
    prompt = PROMPT_EN if a.prompt == "en" else PROMPT_ES
    filas, textos_por = [], {}
    t0 = time.time()
    version = version_ollama()
    print(f"Ollama {version}", flush=True)
    generar(a.modelo, "hola", 5, 0, logprobs=False)  # calentar

    def registrar(nombre, textos, lps=None):
        textos_por[nombre] = textos
        if a.logprobs:
            lps_por[nombre] = list(LP_BUF) if lps is None else lps
            if lps is None:
                LP_BUF.clear()
        r = resumen(textos)
        r["cond"] = nombre
        filas.append(r)
        print(f"{nombre:28s} n={r['n']:3d} distintas={r['unicas']:3d} moda={r['moda']:3d} "
              f"div_min(car)={r['div_min']} div_med={r['div_med']}  [{time.time()-t0:.0f}s]", flush=True)

    if "A" in a.conds:
        registrar("A secuencial", [generar(a.modelo, prompt, a.ntok, a.seed)[0] for _ in range(a.n)])
    if "B" in a.conds:
        parar = threading.Event()
        fondo(a.modelo, a.carga, parar)
        time.sleep(3)
        ts = [generar(a.modelo, prompt, a.ntok, a.seed)[0] for _ in range(a.n)]
        parar.set()
        registrar(f"B carga K={a.carga}", ts)
        time.sleep(5)
    if "C" in a.conds:
        for nb in (512, 128, 32):
            registrar(f"C num_batch={nb}", [generar(a.modelo, prompt, a.ntok, a.seed,
                      extra={"num_batch": nb})[0] for _ in range(max(10, a.n // 3))])
    if "D" in a.conds:
        fria, caliente = [], []
        for _ in range(max(10, a.n // 5)):
            post("/api/generate", {"model": a.modelo, "prompt": "", "keep_alive": 0})
            time.sleep(1)
            fria.append(generar(a.modelo, prompt, a.ntok, a.seed)[0])
            caliente.append(generar(a.modelo, prompt, a.ntok, a.seed)[0])
        lps_d = list(LP_BUF); LP_BUF.clear()   # alternan fría, caliente, fría, ...
        registrar("D fría (recién cargado)", fria, lps_d[0::2])
        registrar("D caliente (prefijo en caché)", caliente, lps_d[1::2])
        todas = collections.Counter(fria + caliente)
        print(f"   fría+caliente juntas: {len(todas)} distintas", flush=True)

    # ¿coinciden entre condiciones? (¿misma completion modal?)
    modas = {k: collections.Counter(v).most_common(1)[0][0] for k, v in textos_por.items()}
    ref = next(iter(modas.values()))
    print("\nModa igual a la de la primera condición:")
    for k, m in modas.items():
        print(f"  {k:30s} {'sí' if m == ref else 'NO (diverge en car. %d)' % divergencia(ref, m)}")
    base = f"resultados_determinismo_{a.modelo.replace(':','_')}_p{a.parallel}{a.etiqueta}"
    with open(base + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["cond", "n", "unicas", "moda", "div_min", "div_med"])
        w.writeheader(); w.writerows(filas)
    with open(base + ".txt", "w", encoding="utf-8") as f:
        f.write(f"modelo={a.modelo} prompt={a.prompt} ntok={a.ntok} seed={a.seed} "
                f"NUM_PARALLEL={a.parallel} carga={a.carga} n={a.n} ollama={version} "
                f"fecha={time.strftime('%Y-%m-%d %H:%M')}\n")
        for r in filas:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
        for k, m in modas.items():
            f.write(f"moda[{k}] igual a la primera: {m == ref}\n")
    # guardar textos distintos para inspección
    with open(base + "_textos.json", "w", encoding="utf-8") as f:
        out = {k: dict(collections.Counter(v)) for k, v in textos_por.items()}
        # orden de aparición: índice de variante por ejecución (v2, 11/12/2026), para ver si la
        # divergente es la primera de la condición o aparece al azar
        vistos = {}
        out["_orden"] = {k: [vistos.setdefault(t, len(vistos)) for t in v] for k, v in textos_por.items()}
        json.dump(out, f, ensure_ascii=False, indent=1)
    if a.logprobs:
        with open(base + "_logprobs.json", "w", encoding="utf-8") as f:
            json.dump({"top": a.top, "ntok": a.ntok, "seed": a.seed, "prompt": prompt,
                       "ollama": version, "lps": lps_por}, f, ensure_ascii=False)
    print("Guardado:", base + ".txt/.csv/_textos.json" + ("/_logprobs.json" if a.logprobs else ""))


if __name__ == "__main__":
    main()
