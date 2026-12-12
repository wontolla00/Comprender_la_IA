# -*- coding: utf-8 -*-
"""Resume los .jsonl de test_sesiones_decision.py.

Separa tres fuentes de variación del valor (probabilidad de retraso > 3 días, 0-100):
  - entre SESIONES (misma redacción): dispersión de cada celda caso x redacción;
  - entre REDACCIONES (misma sesión): rango de las medias por redacción dentro de cada caso;
  - entre INVOCACIONES (otro momento): diferencia de medias por invocación.
y la tasa de decisiones que cambian al aplicar un umbral.

Uso:  python analiza_sesiones.py fichero.jsonl [más.jsonl ...] [--umbral 70]
Solo biblioteca estándar. Describe los datos; no atribuye causas.
"""
import collections, json, statistics, sys


def sd(x):
    return statistics.stdev(x) if len(x) > 1 else 0.0


def main():
    args = sys.argv[1:]
    umbral = 70.0
    if "--umbral" in args:
        i = args.index("--umbral")
        umbral = float(args[i + 1])
        del args[i:i + 2]
    recs = []
    for f in args:
        for l in open(f, encoding="utf-8"):
            if l.strip():
                recs.append(json.loads(l))
    tot = len(recs)
    val = [r for r in recs if r.get("valor") is not None]
    print(f"Peticiones: {tot}; con valor: {len(val)}; sin valor: {tot-len(val)}")
    if not val:
        return
    print("Modelos:", sorted({r["modelo"] for r in val}), " modos:", sorted({r["modo"] for r in val}))
    print("Versiones de Ollama:", sorted({str(r.get("ollama")) for r in val}),
          " digests:", sorted({str(r.get("digest"))[:12] for r in val}))
    invs = sorted({r["inv"] for r in val})
    ses = sorted({r["sesion"] for r in val})
    print(f"Invocaciones: {len(invs)}  sesiones: {len(ses)}")
    if any(0 < r["valor"] <= 1.0 and r["modo"] == "prob" for r in val):
        print("AVISO: hay valores entre 0 y 1 en modo prob; podrían ser fracciones y no porcentajes.")

    celdas = collections.defaultdict(dict)       # (caso, red) -> sesion -> valor
    for r in val:
        celdas[(r["caso"], r["red"])][r["sesion"]] = r["valor"]
    casos = sorted({k[0] for k in celdas})

    # 1) entre sesiones, redacción fija
    sds = [sd(list(c.values())) for c in celdas.values() if len(c) > 1]
    rng = [max(c.values()) - min(c.values()) for c in celdas.values() if len(c) > 1]
    if sds:
        iguales = sum(1 for x in rng if x == 0)
        print(f"\nENTRE SESIONES (misma redacción, {len(sds)} celdas con 2+ sesiones):")
        print(f"  desviación típica: media {statistics.mean(sds):.2f}, mediana {statistics.median(sds):.2f}, máx {max(sds):.2f}")
        print(f"  rango (máx-mín):   media {statistics.mean(rng):.2f}, máx {max(rng):.2f}; celdas con valor idéntico en todas las sesiones: {iguales} de {len(rng)}")

    # 2) entre redacciones, media por redacción
    rr = []
    print("\nENTRE REDACCIONES (media por redacción sobre las sesiones):")
    print("  caso   R0 formal   R1 prosa   R2 complem.  R3 inglés   rango")
    for c in casos:
        med = {}
        for red in range(4):
            v = list(celdas.get((c, red), {}).values())
            med[red] = statistics.mean(v) if v else None
        m = [x for x in med.values() if x is not None]
        rg = (max(m) - min(m)) if len(m) > 1 else 0
        rr.append(rg)
        fmt = lambda x: "   n/d  " if x is None else f"{x:7.1f} "
        print(f"  {c}  " + " ".join(fmt(med[i]) for i in range(4)) + f"   {rg:6.1f}")
    if rr:
        print(f"  rango entre redacciones: media {statistics.mean(rr):.2f}, máx {max(rr):.2f}")
    if sds and rr:
        print(f"  (comparación: dispersión entre sesiones media {statistics.mean(sds):.2f} frente a rango entre redacciones medio {statistics.mean(rr):.2f})")

    # 3) entre invocaciones
    if len(invs) > 1:
        print("\nENTRE INVOCACIONES (media global de desviaciones respecto a la media de su celda):")
        cm = {k: statistics.mean(v.values()) for k, v in celdas.items()}
        for i in invs:
            d = [r["valor"] - cm[(r["caso"], r["red"])] for r in val if r["inv"] == i]
            print(f"  {i}: desviación media {statistics.mean(d):+.2f}  (n={len(d)})")

    # 4) decisiones con umbral
    def flips(u):
        n = f = 0
        malos = []
        for k, c in celdas.items():
            if len(c) < 2:
                continue
            n += 1
            dec = {v >= u for v in c.values()}
            if len(dec) > 1:
                f += 1
                malos.append((k, min(c.values()), max(c.values())))
        return n, f, malos

    n, f, malos = flips(umbral)
    print(f"\nDECISIÓN con umbral {umbral:g}: celdas con decisiones distintas entre sesiones: {f} de {n}")
    for (c, red), lo, hi in malos:
        print(f"   {c} R{red}: valores entre {lo:.1f} y {hi:.1f}")
    dis = 0
    for c in casos:
        meds = [statistics.median(celdas[(c, red)].values()) for red in range(4) if (c, red) in celdas]
        if meds and len({m >= umbral for m in meds}) > 1:
            dis += 1
    print(f"  casos cuya decisión depende de la redacción (mediana de sesiones por redacción): {dis} de {len(casos)}")
    print("  barrido de umbrales (celdas con decisión inestable entre sesiones):")
    linea = []
    for u in range(10, 95, 5):
        n2, f2, _ = flips(u)
        linea.append(f"{u}:{f2}")
    print("   " + "  ".join(linea) + f"   (de {n} celdas)")


main()
