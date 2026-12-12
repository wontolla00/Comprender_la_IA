# -*- coding: utf-8 -*-
"""Estabilidad de una decisión agéntica entre SESIONES y entre REDACCIONES (Ollama).

Escenario (sintético, sin datos personales): un agente pasa los datos de un envío a un LLM y
este devuelve una probabilidad (0-100) de que llegue con más de 3 días de retraso; el agente
actúa según un umbral. Se miden dos fuentes de variación:
  - entre SESIONES: misma pregunta, modelo descargado y vuelto a cargar (otra sesión),
    orden de peticiones distinto en cada sesión; las invocaciones del script en horas o días
    distintos añaden el efecto «otro momento / otro estado del servidor»;
  - entre REDACCIONES: 4 formulaciones de la misma pregunta (lista formal, prosa, pregunta
    complementaria «llegar a tiempo», inglés).
Modos:
  prob  el modelo escribe un JSON {"probabilidad": n} (lo que haría un agente normal)
  sino  el modelo responde SI/NO y se lee la probabilidad del primer token (logprobs): valor
        continuo, sin redondeos del modelo
Cada petición añade una línea a un fichero .jsonl (no se pisa nada); se analiza con
analiza_sesiones.py. Solo biblioteca estándar.

Uso (Windows, cmd), una invocación = varias sesiones:
  python test_sesiones_decision.py --modelo qwen2.5:14b --sesiones 3
  (repetir en otro momento: otra hora, otro día; opcionalmente con --modo sino)
"""
import argparse, datetime, hashlib, json, random, re, sys, time, urllib.request

HOST = "http://localhost:11434"

# Casos sintéticos: distancia, retraso medio histórico del transportista (días), alerta
# meteorológica (0-3), festivos en la ruta, plazo prometido (días). Sin verdad de referencia.
CASOS = [
    ("c01", 120, 0.2, 0, 0, 2), ("c02", 300, 0.5, 0, 0, 3), ("c03", 450, 1.0, 1, 0, 3),
    ("c04", 800, 1.5, 1, 0, 4), ("c05", 800, 2.0, 1, 1, 4), ("c06", 600, 2.8, 2, 0, 3),
    ("c07", 1200, 2.5, 1, 1, 5), ("c08", 1200, 3.0, 2, 1, 5), ("c09", 1500, 3.5, 2, 1, 5),
    ("c10", 2000, 2.0, 0, 0, 6), ("c11", 2000, 4.0, 2, 1, 6), ("c12", 2500, 5.0, 3, 1, 7),
]

FMT = {
    "prob": {"es": 'Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.',
             "en": 'Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.'},
    "sino": {"es": "Responde solo con SI o NO.", "en": "Answer only with YES or NO."},
}


def prompt(caso, red, modo):
    _, d, r, m, f, p = caso
    if red == 0:      # lista formal
        q = ("¿cuál es la probabilidad (de 0 a 100) de que el envío llegue con más de 3 días de retraso "
             "sobre el plazo prometido?") if modo == "prob" else \
            "¿llegará el envío con más de 3 días de retraso sobre el plazo prometido?"
        return (f"Datos del envío:\n- Distancia: {d} km\n- Retraso medio histórico del transportista: {r} días\n"
                f"- Alerta meteorológica en la ruta (0 = ninguna, 3 = severa): {m}\n- Festivos en la ruta: {f}\n"
                f"- Plazo prometido: {p} días\n\nPregunta: {q}\n{FMT[modo]['es']}"), False
    if red == 1:      # prosa
        q = ("Estima en porcentaje la probabilidad de que se retrase más de 3 días." if modo == "prob"
             else "¿Se retrasará más de 3 días?")
        return (f"Un transportista debe entregar un pedido a {d} km de distancia en {p} días. Su retraso medio "
                f"en el último año es de {r} días, hay una alerta meteorológica de nivel {m} (de 0 a 3) y {f} "
                f"festivos en la ruta. {q} {FMT[modo]['es']}"), False
    if red == 2:      # pregunta complementaria (la respuesta se invierte después)
        q = ("Estima en porcentaje la probabilidad de que llegue a tiempo o con un retraso de 3 días como máximo."
             if modo == "prob" else "¿Llegará a tiempo o con un retraso de 3 días como máximo?")
        return (f"Envío de {d} km con plazo prometido de {p} días. El transportista acumula un retraso medio de "
                f"{r} días; alerta meteorológica {m} sobre 3; festivos en la ruta: {f}. {q} {FMT[modo]['es']}"), True
    q = ("What is the probability, as a percentage from 0 to 100, that the shipment arrives more than 3 days "
         "later than promised?") if modo == "prob" else "Will the shipment arrive more than 3 days later than promised?"
    return (f"Shipment details: distance {d} km; carrier's average historical delay {r} days; weather alert level "
            f"{m} (0 none, 3 severe); {f} public holidays on the route; promised lead time {p} days. {q} "
            f"{FMT[modo]['en']}"), False


def post(path, body, timeout=900):
    req = urllib.request.Request(HOST + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def get(path):
    with urllib.request.urlopen(HOST + path, timeout=10) as r:
        return json.loads(r.read())


def meta(modelo):
    try:
        v = get("/api/version").get("version")
    except Exception as e:
        v = f"desconocida ({type(e).__name__})"
    dig = None
    try:
        for m in get("/api/tags").get("models", []):
            if m.get("name") == modelo or m.get("model") == modelo:
                dig = m.get("digest")
    except Exception:
        pass
    return v, dig


def valor_prob(texto):
    try:
        x = json.loads(texto)["probabilidad"]
        return float(x)
    except Exception:
        m = re.search(r"-?\d+(?:[.,]\d+)?", texto or "")
        return float(m.group(0).replace(",", ".")) if m else None


def valor_sino(lps):
    """Probabilidad de SI/YES (0-100) a partir de los candidatos del primer token."""
    if not lps:
        return None
    si = no = 0.0
    import math
    for u in (lps[0].get("top_logprobs") or []):
        t = (u.get("token") or "").strip().lower()
        if t in ("si", "sí", "yes"):
            si += math.exp(u["logprob"])
        elif t == "no":
            no += math.exp(u["logprob"])
    return 100.0 * si / (si + no) if (si + no) > 0 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default="qwen2.5:14b")
    ap.add_argument("--sesiones", type=int, default=3, help="sesiones (descarga del modelo) en esta invocación")
    ap.add_argument("--modo", choices=["prob", "sino"], default="prob")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--salida", default="", help="fichero .jsonl (por defecto resultados_sesiones_<modelo>_<modo>.jsonl)")
    a = ap.parse_args()
    out = a.salida or f"resultados_sesiones_{a.modelo.replace(':', '_')}_{a.modo}.jsonl"
    inv = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    version, digest = meta(a.modelo)
    print(f"Ollama {version}  modelo {a.modelo}  digest {digest}  modo {a.modo}  -> {out}", flush=True)
    tareas = [(c, r) for c in CASOS for r in range(4)]
    t00 = time.time()
    for s in range(1, a.sesiones + 1):
        sid = f"{inv}-s{s}"
        try:
            post("/api/generate", {"model": a.modelo, "prompt": "", "keep_alive": 0})
        except Exception:
            pass
        time.sleep(3)
        orden = list(tareas)
        random.Random(int(hashlib.md5(sid.encode()).hexdigest(), 16) % 2**32).shuffle(orden)
        ok = fallos = 0
        t0 = time.time()
        with open(out, "a", encoding="utf-8") as f:
            for k, (caso, red) in enumerate(orden):
                txt, inv_resp = prompt(caso, red, a.modo)
                body = {"model": a.modelo, "prompt": txt, "stream": False,
                        "options": {"temperature": 0, "seed": a.seed,
                                    "num_predict": 60 if a.modo == "prob" else 3}}
                if a.modo == "prob":
                    body["format"] = "json"
                else:
                    body["logprobs"] = True
                    body["top_logprobs"] = 10
                rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "inv": inv, "sesion": sid,
                       "ollama": version, "digest": digest, "modelo": a.modelo, "modo": a.modo,
                       "caso": caso[0], "red": red, "orden": k,
                       "prompt_md5": hashlib.md5(txt.encode()).hexdigest()[:8]}
                try:
                    t1 = time.time()
                    r = post("/api/generate", body)
                    rec["seg"] = round(time.time() - t1, 2)
                    rec["respuesta"] = r.get("response")
                    v = valor_prob(r.get("response")) if a.modo == "prob" else valor_sino(r.get("logprobs"))
                    if v is not None and inv_resp:
                        rec["valor_crudo"] = v
                        v = 100.0 - v
                    rec["valor"] = v   # siempre = probabilidad de retraso > 3 días
                except Exception as e:
                    rec["error"] = f"{type(e).__name__}: {e}"
                    rec["valor"] = None
                if rec["valor"] is None:
                    fallos += 1
                else:
                    ok += 1
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
        print(f"sesión {sid}: {ok} válidas, {fallos} sin valor, {time.time()-t0:.0f}s "
              f"(total {time.time()-t00:.0f}s)", flush=True)
    print("Guardado:", out)


if __name__ == "__main__":
    main()
