# -*- coding: utf-8 -*-
"""Ejecutor de la prueba «redacción fija frente a variable» (ver taller/Plan_prueba_redaccion_fija_vs_variable.md).

Lee escenarios_v1.json (3 escenarios x 30 casos x 8 redacciones, con valor de referencia que el LLM no ve) y,
por cada SESIÓN (el modelo se descarga de memoria antes), lanza todas las peticiones en un orden aleatorio
distinto. Cada petición añade una línea a un .jsonl; nunca se pisa nada. Solo biblioteca estándar.

Modos:  prob  el modelo escribe {"probabilidad": n}   |   sino  el modelo responde SI/NO y se lee la
        probabilidad del primer token con logprobs (valor continuo).
Perfiles:  piloto = escenario S1, 15 casos, 8 redacciones, 1 sesión (mide velocidad y tasa de fallos)
           completo = 3 escenarios x 30 casos x 8 redacciones = 720 peticiones por sesión

Uso:  python test_redaccion.py --modelo qwen2.5:14b --modo prob --perfil completo --sesiones 2 --dia D1
"""
import argparse, datetime, hashlib, json, math, random, re, sys, time, urllib.request

HOST = "http://localhost:11434"


def post(path, body, timeout=900):
    req = urllib.request.Request(HOST + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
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
        v = float(json.loads(texto)["probabilidad"])
    except Exception:
        m = re.search(r"-?\d+(?:[.,]\d+)?", texto or "")
        v = float(m.group(0).replace(",", ".")) if m else None
    return v if v is not None and 0 <= v <= 100 else None


def valor_sino(lps):
    if not lps:
        return None
    # Corrección del 13/12/2026 (piloto): si el token emitido no es SI/NO/YES (p. ej. «Lo siento»),
    # la respuesta es un rechazo y no tiene valor; antes se calculaba igual con los SI/NO del top-10.
    primero = (lps[0].get("token") or "").strip().lower().rstrip(".,")
    if primero not in ("si", "sí", "yes", "no"):
        return None
    si = no = 0.0
    for u in (lps[0].get("top_logprobs") or []):
        t = (u.get("token") or "").strip().lower()
        if t in ("si", "sí", "yes"):
            si += math.exp(u["logprob"])
        elif t == "no":
            no += math.exp(u["logprob"])
    return 100.0 * si / (si + no) if (si + no) > 0 else None


def main():
    # En Windows la salida redirigida al log usa cp1252; un mensaje de error con otros caracteres pararía la sesión.
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", required=True)
    ap.add_argument("--modo", choices=["prob", "sino"], default="prob")
    ap.add_argument("--perfil", choices=["piloto", "completo"], default="completo")
    ap.add_argument("--sesiones", type=int, default=1)
    ap.add_argument("--dia", default="D1", help="etiqueta del día (D1, D2, D3): el análisis compara días")
    ap.add_argument("--escenarios", default="escenarios_v1.json")
    ap.add_argument("--seed", type=int, default=0, help="semilla del modelo (temperatura 0)")
    ap.add_argument("--temperatura", type=float, default=0.0,
                    help="temperatura de muestreo. 0 = prueba preregistrada (semilla fija). Mayor que 0: la semilla "
                         "cambia en cada peticion (derivada de sesion y posicion, y queda en el registro); con semilla "
                         "fija una misma peticion repetiria siempre el mismo resultado y no habria variacion entre sesiones")
    ap.add_argument("--salida", default="")
    a = ap.parse_args()
    esc = json.load(open(a.escenarios, encoding="utf-8"))
    sha = esc["sha256"]
    tareas = []
    for sid, s in esc["escenarios"].items():
        if a.perfil == "piloto" and sid != "S1":
            continue
        for c in s["casos"][:15 if a.perfil == "piloto" else None]:
            for w in esc["redacciones"]:
                tareas.append((sid, c["id"], w, c["prompts"][w][a.modo], esc["redacciones"][w]["inversa"], esc["redacciones"][w]["tipo"]))
    etiqueta_t = "" if a.temperatura == 0 else f"_T{str(a.temperatura).replace('.', '')}"
    out = a.salida or f"resultados_redaccion{etiqueta_t}_{a.modelo.replace(':', '_')}_{a.modo}.jsonl"
    inv = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    version, digest = meta(a.modelo)
    print(f"Ollama {version} · {a.modelo} · digest {digest} · modo {a.modo} · temperatura {a.temperatura} · perfil {a.perfil} · día {a.dia} · "
          f"{len(tareas)} peticiones por sesión · sha escenarios {sha[:12]} -> {out}", flush=True)
    for s in range(1, a.sesiones + 1):
        sid_ses = f"{a.dia}-{inv}-s{s}"
        try:
            post("/api/generate", {"model": a.modelo, "prompt": "", "keep_alive": 0})
        except Exception:
            pass
        time.sleep(3)
        orden = list(tareas)
        random.Random(int(hashlib.md5(sid_ses.encode()).hexdigest(), 16) % 2**32).shuffle(orden)
        ok = fallos = errores = 0
        t0 = time.time()
        with open(out, "a", encoding="utf-8") as f:
            for k, (esc_id, caso, w, prompt, inversa, tipo) in enumerate(orden):
                semilla = a.seed if a.temperatura == 0 else int(hashlib.md5(f"{sid_ses}|{k}".encode()).hexdigest(), 16) % 2**31
                body = {"model": a.modelo, "prompt": prompt, "stream": False,
                        "options": {"temperature": a.temperatura, "seed": semilla, "num_predict": 60 if a.modo == "prob" else 3}}
                if a.modo == "prob":
                    body["format"] = "json"
                else:
                    body["logprobs"] = True
                    body["top_logprobs"] = 10
                rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "dia": a.dia, "inv": inv, "sesion": sid_ses,
                       "ollama": version, "digest": digest, "modelo": a.modelo, "modo": a.modo, "perfil": a.perfil,
                       "temperatura": a.temperatura, "seed": semilla,
                       "escenario": esc_id, "caso": caso, "red": w, "tipo": tipo, "orden": k, "sha": sha[:16],
                       "prompt_md5": hashlib.md5(prompt.encode()).hexdigest()[:8]}
                try:
                    t1 = time.time()
                    r = post("/api/generate", body)
                    rec["seg"] = round(time.time() - t1, 2)
                    rec["respuesta"] = r.get("response")
                    v = valor_prob(r.get("response")) if a.modo == "prob" else valor_sino(r.get("logprobs"))
                    if v is not None and inversa:
                        rec["valor_crudo"] = v
                        v = 100.0 - v
                    rec["valor"] = v     # siempre = probabilidad del evento (positivo) en 0-100
                except Exception as e:
                    rec["error"] = f"{type(e).__name__}: {e}"
                    rec["valor"] = None
                    errores += 1
                if rec["valor"] is None:
                    fallos += 1
                else:
                    ok += 1
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                if (k + 1) % 50 == 0 or k + 1 == len(orden):
                    el = time.time() - t0
                    print(f"  {sid_ses}: {k+1}/{len(orden)} · válidas {ok} · sin valor {fallos} · {el/60:.1f} min · "
                          f"quedan ~{el/(k+1)*(len(orden)-k-1)/60:.1f} min", flush=True)
                if k == 49 and errores > 10:
                    print("ABORTO: más de 10 errores de conexión en las primeras 50 peticiones (¿Ollama caído?).", flush=True)
                    sys.exit(2)
        print(f"sesión {sid_ses}: {ok} válidas, {fallos} sin valor ({100*fallos/len(orden):.1f} %), {(time.time()-t0)/60:.1f} min", flush=True)
    print("Guardado:", out)


if __name__ == "__main__":
    main()
