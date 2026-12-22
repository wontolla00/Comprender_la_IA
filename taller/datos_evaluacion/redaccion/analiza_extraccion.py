# -*- coding: utf-8 -*-
"""Análisis de la prueba de extracción (plan: taller/Plan_prueba_ollama_extraccion.md). Solo biblioteca estándar.
Uso: python analiza_extraccion.py        (lee en su carpeta resultados_extraccion*.jsonl y, para comparar,
                                          resultados_regla*.jsonl; excluye los ficheros de piloto)
H1 (única confirmatoria): exactitud(E) - exactitud(C), W1, T=0,7, por caso, diferencia media entre modelos,
bootstrap por caso. APOYADA si el IC 95 % del agregado es > 0 y lo es en al menos 2 de los 3 modelos."""
import glob, json, os, random, statistics as st
from collections import Counter, defaultdict

os.chdir(os.path.dirname(os.path.abspath(__file__)))
PRINCIPALES = ["llama3.1:8b", "qwen2.5:7b", "qwen2.5:14b"]


def carga(patron):
    return [json.loads(l) for f in sorted(glob.glob(patron)) if "piloto" not in f
            for l in open(f, encoding="utf-8") if l.strip()]


E = carga("resultados_extraccion*.jsonl")
C = [r for r in carga("resultados_regla*.jsonl") if r["cond"] == "C"]
if not E:
    raise SystemExit("Sin datos de extracción.")


def ok(r):
    return r["valor"] is not None and float(r["valor"]) == float(r["correcta"])


def dec(r, v):          # decisión al umbral 50 sobre el evento directo (W3 pregunta el complemento)
    v = 100 - v if r.get("red") == "W3" else v
    return v >= 50


def pct(xs):
    return f"{100*sum(xs)/len(xs):5.1f} % ({sum(xs)}/{len(xs)})" if xs else "   -   "


print(f"{len(E)} peticiones E · digests E {sorted({str(r['digest'])[:12] for r in E})} · digests C {sorted({str(r['digest'])[:12] for r in C})}\n")
for m in sorted({r["modelo"] for r in E}):
    print(f"== {m}")
    for T in (0.7, 0.0):
        X = [r for r in E if r["modelo"] == m and r["red"] == "W1" and abs(r["temperatura"] - T) < 1e-9]
        if not X:
            continue
        Y = [r for r in C if r["modelo"] == m and abs(r["temperatura"] - T) < 1e-9]
        seg = st.mean(r["seg"] for r in X if "seg" in r)
        print(f"  W1 T={T}: E {pct([ok(r) for r in X])} · C {pct([ok(r) for r in Y])} · E sin datos {sum(r['valor'] is None for r in X)} · {seg:.1f} s")
        print(f"     decisión al umbral 50 errónea: E {pct([r['valor'] is None or dec(r, r['valor']) != dec(r, r['correcta']) for r in X])}"
              f" · C {pct([r['valor'] is None or (r['valor'] >= 50) != (r['correcta'] >= 50) for r in Y])}")
        por = defaultdict(set)
        for r in X:
            por[r["caso"]].add(r["valor"])
        if T:
            print(f"     casos con la misma respuesta en todas las sesiones {sum(len(v) == 1 for v in por.values())}/{len(por)}")
    X = [r for r in E if r["modelo"] == m and abs(r["temperatura"] - 0.7) < 1e-9]
    ses1 = sorted({r["sesion"] for r in X if r["red"] == "W1"})[:1]      # una sola sesión de W1, como en W2-W8
    X = [r for r in X if r["red"] != "W1" or r["sesion"] in ses1]
    print("  Por redacción (T=0,7, una sesión): " + " · ".join(
        f"{w} {100*st.mean(ok(r) for r in X if r['red'] == w):.1f}" for w in sorted({r['red'] for r in X})))
    casos = defaultdict(dict)
    for r in X:
        casos[r["caso"]][r["red"]] = None if r["valor"] is None else dec(r, r["valor"])
    completos = [v for v in casos.values() if len(v) == 8]
    if completos:
        print(f"     casos cuya decisión (umbral 50) cambia según la redacción: {sum(len(set(v.values())) > 1 for v in completos)}/{len(completos)}")
    mal = Counter()
    for r in X:
        if r["extraido"] is not None:
            for k, v in r["params"].items():
                if float(r["extraido"][k]) != float(v):
                    mal[f"{r['escenario']}.{k}"] += 1
    print(f"  Datos mal extraídos (T=0,7): {dict(mal.most_common())} · respuestas sin datos: {sum(r['extraido'] is None for r in X)}\n")


def difs(m):
    por = defaultdict(lambda: {"E": [], "C": []})
    for cond, datos in (("E", [r for r in E if r["red"] == "W1"]), ("C", C)):
        for r in datos:
            if r["modelo"] == m and abs(r["temperatura"] - 0.7) < 1e-9:
                por[r["caso"]][cond].append(ok(r))
    return {k: st.mean(v["E"]) - st.mean(v["C"]) for k, v in por.items() if v["E"] and v["C"]}


def ic(d, B=2000):
    ks = sorted(d)
    rng = random.Random(20261222)
    ms = sorted(st.mean(d[rng.choice(ks)] for _ in ks) for _ in range(B))
    return st.mean(d.values()), ms[int(0.025 * B)], ms[int(0.975 * B)]


D = {m: difs(m) for m in PRINCIPALES}
D = {m: d for m, d in D.items() if d}
print("== H1: exactitud(E) - exactitud(C), W1, T=0,7, por caso")
for m, d in D.items():
    mu, lo, hi = ic(d)
    print(f"  {m}: {100*mu:+.1f} puntos  IC95 [{100*lo:+.1f}, {100*hi:+.1f}]  ({len(d)} casos)")
if len(D) == 3:
    agg = {k: st.mean(D[m][k] for m in D) for k in set.intersection(*[set(d) for d in D.values()])}
    mu, lo, hi = ic(agg)
    pos = sum(ic(d)[1] > 0 for d in D.values())
    print(f"  AGREGADO: {100*mu:+.1f} puntos  IC95 [{100*lo:+.1f}, {100*hi:+.1f}] · modelos con IC > 0: {pos}/3")
    print("  H1:", "APOYADA" if lo > 0 and pos >= 2 else "NO APOYADA")
else:
    print("  (faltan modelos: no se puede decidir H1)")
