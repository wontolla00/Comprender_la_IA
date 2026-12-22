# -*- coding: utf-8 -*-
"""Prueba con Ollama: el modelo solo extrae los datos (condición E) y el código aplica la regla.
Plan preregistrado: taller/Plan_prueba_ollama_extraccion.md. Solo biblioteca estándar.

90 casos x 8 redacciones. W1: 3 sesiones a T=0,7 y 1 a T=0 (comparable con las condiciones C y D ya medidas).
W2-W8: 1 sesión a T=0,7 (exploratorio).

Uso:  python test_extraccion.py --modelo qwen2.5:7b --redacciones W1 --sesiones 3 --temperatura 0.7 --dia R1
      python test_extraccion.py --modelo qwen2.5:7b --piloto         (S1, 10 casos, W1 y W2)
      python test_extraccion.py --modelo sim --simular --redacciones W1 --salida prueba.jsonl   (sin Ollama)
"""
import argparse, datetime, hashlib, json, random, re, sys, time
import fase2_reglas as F

CAMPOS = {
    "S1": {"dist": "distancia en km", "ret": "retraso medio histórico del transportista, en días",
           "meteo": "nivel de alerta meteorológica, de 0 a 3", "fest": "número de festivos en la ruta",
           "plazo": "plazo prometido, en días"},
    "S2": {"nfiles": "número de ficheros modificados", "cov": "cobertura de tests, en %",
           "vier": "despliegue en viernes por la tarde: 1 si sí, 0 si no", "edad": "antigüedad del módulo, en años",
           "rev": "número de personas que han revisado el cambio"},
    "S3": {"horas": "horas de uso desde el último mantenimiento", "temp": "temperatura media de funcionamiento, en °C",
           "vib": "nivel de vibración, de 0 a 3", "edad": "edad de la máquina, en años",
           "aver": "número de averías en los últimos 12 meses"},
}
REDS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"]


def texto_caso(prompt):
    """El prompt original sin la instrucción de formato de la respuesta."""
    partes = re.split(r"Responde solo con un JSON|Answer only with JSON", prompt)
    if len(partes) != 2:
        raise SystemExit("No encuentro la instrucción de formato en el prompt original.")
    return partes[0].rstrip()


def prompt_e(sid, texto):
    claves = "\n".join(f'- "{k}": {d}' for k, d in CAMPOS[sid].items())
    return ("Extrae del texto los datos siguientes. No calcules ni estimes nada y no respondas a la pregunta del texto.\n"
            f"{claves}\n"
            "Responde solo con un JSON que tenga exactamente esas claves y valores numéricos.\n\n"
            f"Texto:\n{texto}")


def numero(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, (int, float)):
        return v
    m = re.match(r"\s*(-?\d+(?:[.,]\d+)?)", str(v))
    return float(m.group(1).replace(",", ".")) if m else None


def extrae(sid, texto):
    """dict con los 5 datos, o None si falta alguno o la respuesta no es un JSON."""
    try:
        j = json.loads(texto)
        d = {k: numero(j[k]) for k in CAMPOS[sid]}
    except Exception:
        return None
    return None if any(v is None for v in d.values()) else d


def aplica(sid, red, datos):
    p = F.prob_regla(sid, datos)
    return 100 - p if red == "W3" else p      # el código sabe qué pregunta se hizo (W3 es la complementaria)


def simula(rng, params):
    d = dict(params)
    if rng.random() < 0.05:
        d[rng.choice(list(d))] += 1
    return {"response": json.dumps(d), "eval_count": 40}


def main():
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", required=True)
    ap.add_argument("--redacciones", default="W1", help="lista separada por comas")
    ap.add_argument("--sesiones", type=int, default=1)
    ap.add_argument("--temperatura", type=float, default=0.0)
    ap.add_argument("--dia", default="R1")
    ap.add_argument("--piloto", action="store_true")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--escenarios", default="escenarios_v1.json")
    ap.add_argument("--salida", default="")
    a = ap.parse_args()
    esc = json.load(open(a.escenarios, encoding="utf-8"))
    sha = esc["sha256"]
    reds = ["W1", "W2"] if a.piloto else a.redacciones.split(",")
    tareas = []
    for sid, s in esc["escenarios"].items():
        if a.piloto and sid != "S1":
            continue
        for c in s["casos"][:10 if a.piloto else None]:
            for w in reds:
                tareas.append(dict(esc=sid, caso=c["id"], red=w, params=c["params"],
                                   prompt=prompt_e(sid, texto_caso(c["prompts"][w]["prob"])),
                                   puntos=F.puntos(sid, c["params"]), correcta=F.respuesta_correcta(sid, c, w)))
    if a.simular:
        version, digest = "simulado", None
    else:
        from test_redaccion import post, meta
        version, digest = meta(a.modelo)
        if digest is None:
            raise SystemExit(f"ABORTO: el modelo {a.modelo} no figura en el servidor de Ollama. Ejecuta «ollama list».")
    et = "" if a.temperatura == 0 else f"_T{str(a.temperatura).replace('.', '')}"
    out = a.salida or f"resultados_extraccion{et}_{a.modelo.replace(':', '_')}{'_piloto' if a.piloto else ''}.jsonl"
    inv = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    print(f"Ollama {version} · {a.modelo} · digest {digest} · temperatura {a.temperatura} · redacciones {','.join(reds)} · "
          f"{len(tareas)} peticiones por sesión · sha escenarios {sha[:12]} -> {out}", flush=True)
    for s in range(1, a.sesiones + 1):
        ses = f"{a.dia}-{inv}-{''.join(reds)}-s{s}"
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
                semilla = 0 if a.temperatura == 0 else int(hashlib.md5(f"{ses}|{k}".encode()).hexdigest(), 16) % 2**31
                body = {"model": a.modelo, "prompt": t["prompt"], "stream": False, "format": "json",
                        "options": {"temperature": a.temperatura, "seed": semilla, "num_predict": 150}}
                if a.modelo.lower().startswith("qwen3"):
                    body["think"] = False
                rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "dia": a.dia, "sesion": ses,
                       "ollama": version, "digest": digest, "modelo": a.modelo, "temperatura": a.temperatura, "seed": semilla,
                       "escenario": t["esc"], "caso": t["caso"], "red": t["red"], "cond": "E", "puntos": t["puntos"],
                       "params": t["params"], "correcta": t["correcta"], "orden": k, "sha": sha[:16],
                       "prompt_md5": hashlib.md5(t["prompt"].encode()).hexdigest()[:8]}
                datos = None
                try:
                    t1 = time.time()
                    r = simula(rng, t["params"]) if a.simular else post("/api/generate", body)
                    rec["seg"] = round(time.time() - t1, 2)
                    rec["respuesta"] = r.get("response")
                    rec["tokens"] = r.get("eval_count")
                    datos = extrae(t["esc"], r.get("response"))
                except Exception as e:
                    rec["error"] = f"{type(e).__name__}: {e}"
                    errores += 1
                rec["extraido"] = datos
                rec["valor"] = None if datos is None else aplica(t["esc"], t["red"], datos)
                if datos is None:
                    fallos += 1
                else:
                    ok += 1
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                if (k + 1) % 30 == 0 or k + 1 == len(orden):
                    el = time.time() - t0
                    print(f"  {ses}: {k+1}/{len(orden)} · con datos {ok} · sin datos {fallos} · {el/60:.1f} min · "
                          f"quedan ~{el/(k+1)*(len(orden)-k-1)/60:.1f} min", flush=True)
                if k == 49 and errores > 10:
                    print("ABORTO: más de 10 errores de conexión en las primeras 50 peticiones (¿Ollama caído?).", flush=True)
                    sys.exit(2)
        print(f"sesión {ses}: {ok} con datos, {fallos} sin datos, {(time.time()-t0)/60:.1f} min", flush=True)
    print("Guardado:", out)


if __name__ == "__main__":
    main()
