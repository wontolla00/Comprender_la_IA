# -*- coding: utf-8 -*-
"""Analiza el fichero *_logprobs.json que escribe test_determinismo.py --logprobs.

Para cada condición agrupa las ejecuciones por secuencia de tokens, toma la más
frecuente como referencia y, para cada secuencia distinta, informa de:
  - el índice del primer token que difiere;
  - los tokens elegidos y su logprob en cada ejecución;
  - el margen (top1 - top2, en nats) en ese punto, en ambas ejecuciones;
  - la mayor diferencia de logprob del token elegido en el prefijo común
    (si es > 0, hubo ruido numérico antes de la divergencia, aunque el texto
    coincidiera).
Además da el margen mínimo de la secuencia de referencia y cuántos puestos
tienen margen < 0,05 nats (candidatos a divergir con ruido numérico pequeño).

Uso:  python analiza_logprobs.py resultados_..._logprobs.json  [> analisis.txt]
Solo biblioteca estándar. No interpreta causas: describe los datos.
"""
import json, sys, collections


def toks(run):
    return [t[0] for t in run]


def margen(t):
    tops = sorted((u[1] for u in t[2] if u[1] is not None), reverse=True)
    return (tops[0] - tops[1]) if len(tops) >= 2 else None


def describir_div(ref, run, nombre):
    a, b = toks(ref), toks(run)
    n = min(len(a), len(b))
    i = next((k for k in range(n) if a[k] != b[k]), None)
    if i is None:
        return f"  {nombre}: una secuencia es prefijo de la otra (len {len(a)} vs {len(b)})"
    comun = [abs(ref[k][1] - run[k][1]) for k in range(i)
             if ref[k][1] is not None and run[k][1] is not None]
    dmax = max(comun) if comun else 0.0
    kmax = comun.index(dmax) if comun else None
    mr, mb = margen(ref[i]), margen(run[i])
    f = lambda x: "n/d" if x is None else f"{x:.4f}"
    return (f"  {nombre}: primer token distinto = nº {i}; referencia {a[i]!r} (lp {f(ref[i][1])}, "
            f"margen {f(mr)}) frente a {b[i]!r} (lp {f(run[i][1])}, margen {f(mb)}); "
            f"mayor |Δlogprob| en el prefijo común: {dmax:.2e}"
            + (f" (token nº {kmax})" if kmax is not None else ""))


def main():
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    lps = d["lps"]
    print(f"Fichero: {sys.argv[1]}  ollama={d.get('ollama')}  top={d.get('top')}  ntok={d.get('ntok')}  seed={d.get('seed')}")
    modales = {}
    for cond, runs in lps.items():
        if not runs:
            print(f"\n[{cond}] sin logprobs (¿el servidor no los devuelve?)")
            continue
        grupos = collections.OrderedDict()
        for r in runs:
            grupos.setdefault(tuple(toks(r)), []).append(r)
        orden = sorted(grupos.values(), key=len, reverse=True)
        ref = orden[0][0]
        modales[cond] = ref
        ms = [m for m in (margen(t) for t in ref) if m is not None]
        print(f"\n[{cond}] n={len(runs)} secuencias distintas={len(grupos)} (tamaños {[len(g) for g in orden]})")
        if ms:
            print(f"  referencia: {len(ref)} tokens; margen mínimo {min(ms):.4f} (token nº {ms.index(min(ms))}); "
                  f"tokens con margen < 0,05: {sum(m < 0.05 for m in ms)}; < 0,2: {sum(m < 0.2 for m in ms)}")
        for k, g in enumerate(orden[1:], 1):
            print(describir_div(ref, g[0], f"variante {k} (n={len(g)}) frente a la referencia de la condición"))
    if len(modales) > 1:
        c0 = next(iter(modales))
        print(f"\nReferencia modal de cada condición frente a la de «{c0}»:")
        for c, m in modales.items():
            if c == c0:
                continue
            if toks(m) == toks(modales[c0]):
                dif = [abs(x[1] - y[1]) for x, y in zip(m, modales[c0]) if x[1] is not None and y[1] is not None]
                print(f"  {c}: misma secuencia de tokens; mayor |Δlogprob| = {max(dif):.2e}")
            else:
                print(describir_div(modales[c0], m, c))


main()
