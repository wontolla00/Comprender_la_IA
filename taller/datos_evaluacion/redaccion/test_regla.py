# -*- coding: utf-8 -*-
"""Prueba con Ollama: regla de cálculo fija, respuesta directa (D) frente a cálculo a la vista (C).
Plan preregistrado: taller/Plan_prueba_ollama_regla_fija.md. Solo biblioteca estándar.

Para cada caso (90: 3 escenarios x 30) y redacción W1 se lanzan dos condiciones en el mismo orden aleatorio:
  D  prompt de la fase 2 tal cual: «responde solo con un JSON» (format json, 60 tokens)
  C  mismo prompt, sin la línea «responde solo con un JSON» y con la petición de mostrar el cálculo paso a paso
     antes del JSON final (texto libre, hasta 900 tokens; se guarda la respuesta completa)
La respuesta correcta es única (regla fija, fase2_reglas.py). Cada petición añade una línea a un .jsonl.

Uso:  python test_regla.py --modelo qwen2.5:7b --sesiones 3 --temperatura 0.7 --dia R1
      python test_regla.py --modelo qwen2.5:7b --sesiones 1 --temperatura 0 --dia R1
      python test_regla.py --modelo qwen2.5:7b --piloto            (S1, 10 casos, 1 sesión: mide velocidad y fallos)
      python test_regla.py --modelo sim --simular --sesiones 2 --salida prueba.jsonl   (sin Ollama, para probar el análisis)
"""
import argparse, datetime, hashlib, json, random, re, sys, time
import fase2_reglas as F

LIM = {2, 4, 6, 8, 10, 12, 14}      # sumas en un límite de tramo de la tabla de conversión (definición fijada en el plan)
BLOQUE_C = ("Antes de dar el JSON final, muestra tu cálculo paso a paso:\n"
            "1) cada dato, el valor que lees en los datos y los puntos que le asignas según la tabla;\n"
            "2) la suma total de puntos;\n"
            "3) el tramo de la tabla de conversión en el que cae ese total y la probabilidad que le corresponde.\n"
            "Después da el JSON final de la forma {\"probabilidad\": <número entre 0 y 100>}.")


def prompt_c(p):
    lineas = p.rstrip().split("\n")
    if not lineas[-1].startswith("Responde solo con un JSON"):
        raise SystemExit("El prompt W1 no acaba en «Responde solo con un JSON»; no se puede construir la condición C.")
    return "\n".join(lineas[:-1]) + "\n\n" + BLOQUE_C


def valor(texto):
    """Último número tras «probabilidad» (en C hay cálculo antes del JSON final). None = sin valor."""
    ms = re.findall(r'"?probabilidad"?\s*[:=]\s*"?(-?\d+(?:[.,]\d+)?)', texto or "")
    if not ms:
        return None
    v = float(ms[-1].replace(",", "."))
    return v if 0 <= v <= 100 else None


def simula(body, rng, correcta):
    """Respuesta falsa para probar el análisis sin Ollama (D acierta ~0,6; C ~0,85; los fallos son aleatorios)."""
    c = body["options"]["num_predict"] > 100
    v = correcta if rng.random() < (0.85 if c else 0.6) else rng.choice([5, 12, 25, 40, 55, 70, 82, 92])
    txt = ("Cálculo: ...\n" if c else "") + json.dumps({"probabilidad": v})
    return {"response": txt, "eval_count": 300 if c else 12}


def main():
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", required=True)
    ap.add_argument("--sesiones", type=int, default=1)
    ap.add_argument("--temperatura", type=float, default=0.0)
    ap.add_argument("--dia", default="R1")
    ap.add_argument("--piloto", action="store_true")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--escenarios", default="escenarios_v1.json")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--salida", default="")
    a = ap.parse_args()
    esc = json.load(open(a.escenarios, encoding="utf-8"))
    sha = esc["sha256"]
    tareas = []
    for sid, s in esc["escenarios"].items():
        if a.piloto and sid != "S1":
            continue
        for c in s["casos"][:10 if a.piloto else None]:
            pts = F.puntos(sid, c["params"])
            base = F.prompt_fase2(sid, c, "W1", "prob")
            for cond, pr in (("D", base), ("C", prompt_c(base))):
                tareas.append(dict(esc=sid, caso=c["id"], cond=cond, prompt=pr, puntos=pts, limite=pts in LIM,
                                   correcta=F.respuesta_correcta(sid, c, "W1")))
    if a.simular:
        version, digest = "simulado", None
    else:
        from test_redaccion import post, meta
        version, digest = meta(a.modelo)
        if digest is None:     # añadido el 21/12/2026 tras el piloto fallido (404): el modelo no figura en /api/tags
            raise SystemExit(f"ABORTO: el modelo {a.modelo} no figura en el servidor de Ollama (/api/tags). "
                             f"Ejecuta «ollama list» y comprueba el nombre exacto o que el servidor es el mismo de siempre.")
    et = "" if a.temperatura == 0 else f"_T{str(a.temperatura).replace('.', '')}"
    out = a.salida or f"resultados_regla{et}_{a.modelo.replace(':', '_')}{'_piloto' if a.piloto else ''}.jsonl"
    inv = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    print(f"Ollama {version} · {a.modelo} · digest {digest} · temperatura {a.temperatura} · {len(tareas)} peticiones por sesión "
          f"· sha escenarios {sha[:12]} -> {out}", flush=True)
    for s in range(1, a.sesiones + 1):
        ses = f"{a.dia}-{inv}-s{s}"
        if not a.simular:
            try:
                post("/api/generate", {"model": a.modelo, "prompt": "", "keep_alive": 0})
            except Exception:
                pass
            time.sleep(3)
        orden = list(tareas)
        sem = int(hashlib.md5(ses.encode()).hexdigest(), 16) % 2**32
        random.Random(sem).shuffle(orden)
        rng = random.Random(sem + 1)
        ok = fallos = errores = 0
        t0 = time.time()
        with open(out, "a", encoding="utf-8") as f:
            for k, t in enumerate(orden):
                semilla = a.seed if a.temperatura == 0 else int(hashlib.md5(f"{ses}|{k}".encode()).hexdigest(), 16) % 2**31
                body = {"model": a.modelo, "prompt": t["prompt"], "stream": False,
                        "options": {"temperature": a.temperatura, "seed": semilla, "num_predict": 900 if t["cond"] == "C" else 60}}
                if t["cond"] == "D":
                    body["format"] = "json"
                if a.modelo.lower().startswith("qwen3"):
                    body["think"] = False     # qwen3 razona por defecto; se desactiva para que D (respuesta directa) y C (cálculo a la vista) sigan siendo condiciones distintas
                rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "dia": a.dia, "sesion": ses,
                       "ollama": version, "digest": digest, "modelo": a.modelo, "temperatura": a.temperatura, "seed": semilla,
                       "escenario": t["esc"], "caso": t["caso"], "cond": t["cond"], "puntos": t["puntos"], "limite": t["limite"],
                       "correcta": t["correcta"], "orden": k, "sha": sha[:16],
                       "prompt_md5": hashlib.md5(t["prompt"].encode()).hexdigest()[:8]}
                try:
                    t1 = time.time()
                    r = simula(body, rng, t["correcta"]) if a.simular else post("/api/generate", body)
                    rec["seg"] = round(time.time() - t1, 2)
                    rec["respuesta"] = r.get("response")
                    if r.get("thinking"):
                        rec["thinking_len"] = len(r["thinking"])     # si llegara razonamiento a pesar de think=False, queda constancia
                    rec["tokens"] = r.get("eval_count")
                    rec["valor"] = valor(r.get("response"))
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
                if (k + 1) % 20 == 0 or k + 1 == len(orden):
                    el = time.time() - t0
                    print(f"  {ses}: {k+1}/{len(orden)} · con valor {ok} · sin valor {fallos} · {el/60:.1f} min · "
                          f"quedan ~{el/(k+1)*(len(orden)-k-1)/60:.1f} min", flush=True)
                if k == 49 and errores > 10:
                    print("ABORTO: más de 10 errores de conexión en las primeras 50 peticiones (¿Ollama caído?).", flush=True)
                    sys.exit(2)
        print(f"sesión {ses}: {ok} con valor, {fallos} sin valor, {(time.time()-t0)/60:.1f} min", flush=True)
    print("Guardado:", out)


if __name__ == "__main__":
    main()
