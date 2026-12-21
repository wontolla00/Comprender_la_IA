# -*- coding: utf-8 -*-
"""Análisis de la prueba Ollama con regla fija (plan: taller/Plan_prueba_ollama_regla_fija.md). Solo biblioteca estándar.
Uso: python analiza_regla.py resultados_regla_*.jsonl [--sinpiloto]
Un valor sin respuesta (None) cuenta como fallo en la exactitud y se informa aparte.
H1 (única confirmatoria): exactitud(C) - exactitud(D) a T=0,7, por caso, diferencia media entre modelos, bootstrap por caso.
APOYADA si el IC 95 % del agregado es > 0 y el IC de al menos 2 de los 3 modelos principales también."""
import json, sys, random, statistics as st
from collections import defaultdict

PRINCIPALES = ["llama3.1:8b", "qwen2.5:7b", "qwen2.5:14b"]
fich = [x for x in sys.argv[1:] if not x.startswith("--")]
R = []
for fn in fich:
    if "--sinpiloto" in sys.argv and "piloto" in fn:
        continue
    for l in open(fn, encoding="utf-8"):
        if l.strip():
            R.append(json.loads(l))
if not R:
    sys.exit("Sin datos.")
for r in R:
    r["ok"] = r["valor"] is not None and float(r["valor"]) == float(r["correcta"])


def pct(xs):
    return f"{100*sum(xs)/len(xs):5.1f} % ({sum(xs)}/{len(xs)})" if xs else "   -   "


print(f"{len(R)} peticiones · modelos: {sorted({r['modelo'] for r in R})} · temperaturas: {sorted({r['temperatura'] for r in R})}\n")
for m in sorted({r['modelo'] for r in R}):
    for T in sorted({r['temperatura'] for r in R if r['modelo'] == m}):
        S = [r for r in R if r['modelo'] == m and r['temperatura'] == T]
        print(f"== {m} · T={T} · {len({r['sesion'] for r in S})} sesiones")
        for c in ("D", "C"):
            X = [r for r in S if r['cond'] == c]
            if not X:
                continue
            inval = sum(r['valor'] is None for r in X)
            seg = st.mean(r['seg'] for r in X if 'seg' in r) if any('seg' in r for r in X) else float('nan')
            err = [abs(r['valor'] - r['correcta']) for r in X if r['valor'] is not None]
            print(f"  {c}: exactitud {pct([r['ok'] for r in X])} · sin valor {inval} · error medio {st.mean(err) if err else float('nan'):.1f} · {seg:.1f} s/petición")
            print(f"     suma en límite de tramo {pct([r['ok'] for r in X if r['limite']])} · fuera de límite {pct([r['ok'] for r in X if not r['limite']])}")
        # consistencia: casos con la misma respuesta en todas las sesiones
        for c in ("D", "C"):
            por = defaultdict(set)
            for r in S:
                if r['cond'] == c:
                    por[(r['escenario'], r['caso'])].add(r['valor'])
            if por and len({r['sesion'] for r in S}) > 1:
                print(f"  {c}: casos con la misma respuesta en todas las sesiones {sum(len(v) == 1 for v in por.values())}/{len(por)}")
        print()

# --- H1: T=0,7, C - D por caso ---
def difs(m):
    por = defaultdict(lambda: {"C": [], "D": []})
    for r in R:
        if r['modelo'] == m and abs(r['temperatura'] - 0.7) < 1e-9:
            por[(r['escenario'], r['caso'])][r['cond']].append(r['ok'])
    return {k: st.mean(v['C']) - st.mean(v['D']) for k, v in por.items() if v['C'] and v['D']}

def ic(d, B=2000):
    ks = list(d)
    rng = random.Random(20261221)
    ms = sorted(st.mean(d[rng.choice(ks)] for _ in ks) for _ in range(B))
    return st.mean(d.values()), ms[int(0.025 * B)], ms[int(0.975 * B)]

D = {m: difs(m) for m in PRINCIPALES}
D = {m: d for m, d in D.items() if d}
print("== H1: exactitud(C) - exactitud(D), T=0,7, por caso (bootstrap por caso, 2000 remuestreos)")
for m, d in D.items():
    mu, lo, hi = ic(d)
    print(f"  {m}: {100*mu:+.1f} puntos  IC95 [{100*lo:+.1f}, {100*hi:+.1f}]  ({len(d)} casos)")
if len(D) == len(PRINCIPALES):
    casos = set.intersection(*[set(d) for d in D.values()])
    agg = {k: st.mean(D[m][k] for m in D) for k in casos}
    mu, lo, hi = ic(agg)
    pos = sum(ic(d)[1] > 0 for d in D.values())
    print(f"  AGREGADO: {100*mu:+.1f} puntos  IC95 [{100*lo:+.1f}, {100*hi:+.1f}]  · modelos con IC > 0: {pos}/3")
    print("  H1:", "APOYADA" if lo > 0 and pos >= 2 else "NO APOYADA")
else:
    print("  (faltan modelos principales o datos a T=0,7: no se puede decidir H1)")
