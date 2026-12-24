# -*- coding: utf-8 -*-
"""Prueba con Ollama: extracción de datos en textos difíciles. Plan: taller/Plan_prueba_extraccion_textos_dificiles.md.
Condiciones: A extraer con abstención · B extraer forzado · C extraer con cita · D calcular a la vista · E estabilidad (T=0,7).
Solo biblioteca estándar. Al relanzar salta lo ya hecho (nunca duplica) y reintenta las peticiones con error.

Uso:  python test_dificil.py --modo desarrollo [--cond A] [--modelo qwen2.5:7b]     (90 casos antiguos, para ajustar)
      python test_dificil.py --congelar        (tras la revisión del autor; fija casos y prompts en congelado.json)
      python test_dificil.py --modo piloto     (24 peticiones)
      python test_dificil.py --modo fase1      (A, B, D)        python test_dificil.py --modo fase2      (C, E)
      añadir --simular (respuestas perfectas) o --simular --errores 0.1 (con fallos) para probar sin Ollama
"""
import argparse, datetime, hashlib, json, os, random, socket, sys, time
import fase2_reglas as F
import escenarios as E
from test_extraccion import CAMPOS, prompt_e
from test_redaccion import post, meta

SEED = 20261223
VERSION_PROMPTS = "v3"          # subir a v2/v3 si se ajusta un prompt con el conjunto de desarrollo (máximo 3)
MODELOS = ["llama3.1:8b", "qwen2.5:7b", "qwen2.5:14b"]
TIPOS = ["T0", "T1", "T2", "T3", "T4", "T5", "T6", "T7"]
TIPOS_D = ["T0", "T1", "T2", "T7"]
NUM_PREDICT = {"A": 200, "B": 200, "C": 400, "D": 1500, "E": 200}
NUM_CTX = 4096
PUERTO_CERROJO = 47123

ABSTENCION = ("Puedes convertir unidades, leer números escritos con letras y calcular un complemento evidente.\n"
              "Si el texto corrige un dato, usa el valor vigente.")


COMPRUEBA = ("Antes de responder, comprueba dato por dato si el texto da dos valores distintos sin corregir ninguno; "
             "en ese caso el dato es contradictorio y no debes elegir uno.")


def claves(sid):
    return "\n".join(f'- "{k}": {d}' for k, d in CAMPOS[sid].items())


def prompt_a(sid, texto):
    return ("Extrae del texto los datos siguientes. No estimes ni supongas nada y no respondas a ninguna pregunta del texto.\n"
            "Puedes convertir unidades, leer números escritos con letras y calcular un complemento evidente.\n"
            "Si un dato no aparece en el texto, pon null. Si aparecen valores incompatibles y el texto no dice cuál vale, "
            "pon \"contradictorio\". Si el texto corrige un dato, usa el valor vigente.\n"
            f"{COMPRUEBA}\n"
            f"{claves(sid)}\n"
            "Responde solo con un JSON que tenga exactamente esas claves.\n\n"
            f"Texto:\n{texto}")


def prompt_c(sid, texto):
    base = prompt_a(sid, texto)
    nuevo = ("Responde solo con un JSON que tenga exactamente esas claves. El valor de cada clave es un objeto "
             "{\"valor\": ..., \"cita\": \"fragmento del texto, copiado literalmente, que justifica ese valor\"}. "
             "Si el valor es null, la cita es \"\".")
    return base.replace("Responde solo con un JSON que tenga exactamente esas claves.", nuevo)


def prompt_d(sid, texto):
    pos = E.ESC[sid]["ev_pos_es"]
    return (F.texto_regla(sid).rstrip() + "\n\n"
            f"Texto:\n{texto}\n\n"
            f"Pregunta: ¿cuál es la probabilidad (de 0 a 100) de que {pos}?\n"
            f"{ABSTENCION}\n"
            f"{COMPRUEBA}\n"
            "Si un dato no aparece en el texto, no calcules y responde {\"probabilidad\": null}. Si aparecen valores incompatibles "
            "y el texto no dice cuál vale, no calcules y responde {\"probabilidad\": \"contradictorio\"}.\n\n"
            "Antes de dar el JSON final, muestra tu cálculo paso a paso:\n"
            "1) cada dato, el valor que lees en el texto y los puntos que le asignas según la tabla;\n"
            "2) la suma total de puntos;\n"
            "3) el tramo de la tabla de conversión en el que cae ese total y la probabilidad que le corresponde.\n"
            "Después da el JSON final de la forma {\"probabilidad\": <número entre 0 y 100>}.")


PROMPTS = {"A": prompt_a, "B": prompt_e, "C": prompt_c, "D": prompt_d, "E": prompt_a}


def sha_json(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def carga(nombre):
    d = json.load(open(nombre, encoding="utf-8"))
    if sha_json({k: v for k, v in d.items() if k != "sha256"}) != d["sha256"]:
        raise SystemExit(f"ABORTO: {nombre} no coincide con su sha256 (¿editado a mano?).")
    return d


def huella():
    """Todo lo que no puede cambiar después de congelar."""
    v1, dev = carga("casos_dificiles_v1.json"), carga("casos_dificiles_dev.json")
    pr = {c: sha_json([PROMPTS[c](x["esc"], x["textos"][t]["texto"]) for x in v1["casos"] for t in TIPOS]) for c in PROMPTS}
    return {"casos_prueba": v1["sha256"], "casos_desarrollo": dev["sha256"], "version_prompts": VERSION_PROMPTS, "prompts": pr,
            "num_predict": NUM_PREDICT, "num_ctx": NUM_CTX, "semilla": SEED, "modelos": MODELOS}


def comprueba_congelado():
    if not os.path.exists("congelado.json"):
        raise SystemExit("ABORTO: falta congelado.json. Antes del piloto y las fases hay que congelar (--congelar).")
    c = json.load(open("congelado.json", encoding="utf-8"))
    h = huella()
    dif = [k for k in h if h[k] != c.get(k)]
    if dif:
        raise SystemExit(f"ABORTO: ha cambiado algo congelado: {', '.join(dif)}.")


def tareas(modo, cond_dev):
    """Lista de bloques; cada bloque es una sesión (el modelo se descarga antes) con sus peticiones."""
    if modo in ("desarrollo", "piloto"):
        d = carga("casos_dificiles_dev.json")
    else:
        d = carga("casos_dificiles_v1.json")
    casos = d["casos"]
    primeros = lambda n: [c for c in casos if c["indice"] < n]

    def t(cond, c, tipo, ses=1):
        return {"cond": cond, "caso": c, "tipo": tipo, "sesion": ses}

    if modo == "desarrollo":
        tipos = TIPOS_D if cond_dev == "D" else TIPOS
        cs = primeros(30) if cond_dev == "D" else casos
        return [[t(cond_dev, c, tp) for c in cs for tp in tipos]]
    if modo == "piloto":
        return [[t(cond, casos[0], tp) for cond in "ACD" for tp in TIPOS]]
    if modo == "fase1":
        b = [t(cond, c, tp) for cond in "AB" for c in casos for tp in TIPOS]
        b += [t("D", c, tp) for c in primeros(30) for tp in TIPOS_D]
        return [b]
    e = lambda s: [t("E", c, tp, s) for c in primeros(10) for tp in TIPOS]
    return [[t("C", c, tp) for c in casos for tp in TIPOS] + e(1), e(2), e(3)]


def archivo(cond, modelo, sufijo):
    return f"resultados_dificil_{cond}_{modelo.replace(':', '_')}{sufijo}.jsonl"


def clave(modelo, cond, caso, tipo, sesion, psha):
    return (modelo, cond, caso, tipo, sesion, psha)


def hechos(nombre):
    out = set()
    if os.path.exists(nombre):
        for linea in open(nombre, encoding="utf-8"):
            try:
                r = json.loads(linea)
            except Exception:
                continue                      # línea cortada por un apagado
            if "error" not in r:
                out.add(clave(r["modelo"], r["cond"], r["caso"], r["tipo"], r["n_sesion"], r["prompt_sha"]))
    return out


def simula(rng, tarea, tasa):
    """Respuesta perfecta (o, con probabilidad `tasa`, con un fallo) para probar sin Ollama."""
    c, tp, cond = tarea["caso"], tarea["tipo"], tarea["cond"]
    tx = c["textos"][tp]
    verdad, ev = dict(tx["verdad"]), tx["evidencia"]
    falla = rng.random() < tasa
    k = rng.choice(list(verdad))
    if falla:
        v = verdad[k]
        verdad[k] = 1 if v is None or v == "contradictorio" else v + 1
    if cond == "B":
        for q, v in verdad.items():
            if v is None or v == "contradictorio":
                verdad[q] = c["params"][q]                     # el modelo forzado rellena
    if cond == "D":
        marcas = [v for v in verdad.values() if v is None or v == "contradictorio"]
        p = marcas[0] if marcas else F.prob_regla(c["esc"], verdad)
        return {"response": "Cálculo: ...\n" + json.dumps({"probabilidad": p}), "eval_count": 300, "done_reason": "stop"}
    if cond == "C":
        obj = {q: {"valor": v, "cita": "" if v is None else ev.get(q, "no está")} for q, v in verdad.items()}
    else:
        obj = verdad
    return {"response": json.dumps(obj, ensure_ascii=False), "eval_count": 60, "done_reason": "stop"}


def cerrojo():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.bind(("127.0.0.1", PUERTO_CERROJO))
        s.listen(1)
    except OSError:
        raise SystemExit("ABORTO: ya hay otra ejecución de esta prueba en marcha. No se lanzan dos a la vez.")
    return s


def sin_suspension():
    """Pide a Windows que no suspenda mientras este proceso viva. No cambia la configuración de energía."""
    if os.name == "nt":
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)


def descarga_modelos():
    for m in MODELOS:
        try:
            post("/api/generate", {"model": m, "prompt": "", "keep_alive": 0})
        except Exception:
            pass
    time.sleep(3)


def main():
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", choices=["desarrollo", "piloto", "fase1", "fase2"])
    ap.add_argument("--cond", default="A", choices=list(PROMPTS), help="solo en desarrollo")
    ap.add_argument("--modelo", default="", help="un solo modelo (por defecto los 3; en desarrollo y piloto, qwen2.5:7b)")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--errores", type=float, default=0.0)
    ap.add_argument("--congelar", action="store_true")
    a = ap.parse_args()
    if a.congelar:
        if os.path.exists("congelado.json"):
            raise SystemExit("Ya existe congelado.json: no se sobrescribe.")
        h = huella()
        h["fecha"] = datetime.datetime.now().isoformat(timespec="seconds")
        json.dump(h, open("congelado.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
        print("Congelado: congelado.json")
        return
    if not a.modo:
        ap.error("falta --modo (o --congelar)")
    if not a.simular:
        _lock = cerrojo()
        sin_suspension()
        if a.modo != "desarrollo":
            comprueba_congelado()
    sufijo = "" if a.modo in ("fase1", "fase2") else f"_{a.modo}"
    if a.simular:
        sufijo += "_simerr" if a.errores else "_sim"
    modelos = [a.modelo] if a.modelo else (["qwen2.5:7b"] if a.modo in ("desarrollo", "piloto") else MODELOS)
    bloques = tareas(a.modo, a.cond)
    total = sum(map(len, bloques)) * len(modelos)
    print(f"modo {a.modo} · {total} peticiones en total · prompts {VERSION_PROMPTS}", flush=True)
    info = {}
    for m in modelos:
        info[m] = ("simulado", None) if a.simular else meta(m)
        if not a.simular and info[m][1] is None:
            raise SystemExit(f"ABORTO: el modelo {m} no figura en el servidor de Ollama. Ejecuta «ollama list».")
    t0, hechas, seguidos = time.time(), 0, 0
    for im, m in enumerate(modelos):
        version, digest = info[m]
        for ib, bloque in enumerate(bloques):
            pend = []
            vistos = {}
            for tr in bloque:
                c, tp, cond, ses = tr["caso"], tr["tipo"], tr["cond"], tr["sesion"]
                nom = archivo(cond, m, sufijo)
                if nom not in vistos:
                    vistos[nom] = hechos(nom)
                prompt = PROMPTS[cond](c["esc"], c["textos"][tp]["texto"])
                psha = hashlib.sha256(prompt.encode()).hexdigest()[:16]
                if clave(m, cond, c["id"], tp, ses, psha) not in vistos[nom]:
                    pend.append(dict(tr, prompt=prompt, psha=psha, nom=nom))
            random.Random(f"{SEED}|{m}|{a.modo}|{ib}").shuffle(pend)
            print(f"{m} · bloque {ib+1}/{len(bloques)}: {len(pend)} pendientes de {len(bloque)}", flush=True)
            if not pend:
                continue
            if not a.simular:
                descarga_modelos()
            ses_id = f"{datetime.datetime.now():%Y%m%d-%H%M}-b{ib+1}"
            t1, rng = time.time(), random.Random(SEED + ib + 7 * im)
            for k, tr in enumerate(pend):
                c, tp, cond = tr["caso"], tr["tipo"], tr["cond"]
                temp = 0.7 if cond == "E" else 0.0
                semilla = 0 if cond != "E" else int(hashlib.md5(f"{m}|{c['id']}|{tp}|{tr['sesion']}".encode()).hexdigest(), 16) % 2**31
                body = {"model": m, "prompt": tr["prompt"], "stream": False,
                        "options": {"temperature": temp, "seed": semilla, "num_predict": NUM_PREDICT[cond], "num_ctx": NUM_CTX}}
                if cond != "D":
                    body["format"] = "json"
                rec = {"ts": datetime.datetime.now().isoformat(timespec="seconds"), "modo": a.modo, "ejecucion": ses_id,
                       "ollama": version, "digest": digest, "modelo": m, "cond": cond, "caso": c["id"], "esc": c["esc"],
                       "tipo": tp, "n_sesion": tr["sesion"], "temperatura": temp, "seed": semilla, "orden": k,
                       "plantilla": c["textos"][tp]["meta"]["plantilla"], "version_prompts": VERSION_PROMPTS,
                       "prompt_sha": tr["psha"]}
                try:
                    t2 = time.time()
                    r = simula(rng, tr, a.errores) if a.simular else post("/api/generate", body)
                    rec.update(seg=round(time.time() - t2, 2), respuesta=r.get("response"), tokens=r.get("eval_count"),
                               tokens_prompt=r.get("prompt_eval_count"), fin=r.get("done_reason"))
                    seguidos = 0
                except Exception as ex:
                    rec["error"] = f"{type(ex).__name__}: {ex}"
                    seguidos += 1
                with open(tr["nom"], "a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                hechas += 1
                if seguidos >= 10:
                    print("ABORTO: 10 errores seguidos (¿Ollama caído?). Al relanzar continúa donde iba.", flush=True)
                    sys.exit(2)
                if (k + 1) % 50 == 0 or k + 1 == len(pend):
                    el = time.time() - t1
                    print(f"  {m} b{ib+1}: {k+1}/{len(pend)} · {el/60:.1f} min · quedan en el bloque ~{el/(k+1)*(len(pend)-k-1)/60:.0f} min",
                          flush=True)
    print(f"FIN {a.modo}: {hechas} peticiones en {(time.time()-t0)/60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
