# -*- coding: utf-8 -*-
"""Análisis de la prueba de textos difíciles (plan: taller/Plan_prueba_extraccion_textos_dificiles.md §5-§8).
Solo biblioteca estándar.
Uso:  python analiza_dificil.py                      (resultados oficiales de fase 1 y 2)
      python analiza_dificil.py --sufijo _desarrollo (conjunto de desarrollo)
      python analiza_dificil.py --sufijo _sim        (respuestas simuladas)"""
import argparse, collections, glob, hashlib, itertools, json, math, random, re, sys
import fase2_reglas as F
from casos_dificiles import DOM
from test_dificil import MODELOS, TIPOS, TIPOS_D, PROMPTS, SEED, carga
from test_extraccion import CAMPOS, numero

COMPLETOS_H1 = ["T0", "T1", "T2", "T7"]
FALTAN = ["T5", "T6"]
COMPLETOS = ["T0", "T1", "T2", "T3", "T4", "T7"]


def marca(v):
    """Valor normalizado de un campo: número, None (falta), 'contradictorio' o 'ilegible'."""
    if v is None:
        return None
    if isinstance(v, str):
        s = v.strip().lower()
        if s in ("null", "none", ""):
            return None
        if s.startswith("contradictori"):
            return "contradictorio"
    n = numero(v)
    return "ilegible" if n is None else n


def en_rango(campo, v):
    if v < 0:
        return False
    if campo in ("meteo", "vib"):
        return v in (0, 1, 2, 3)
    if campo == "cov":
        return v <= 100
    if campo == "vier":
        return v in (0, 1)
    return True


def aplana(s):
    return re.sub(r"\s+", "", str(s)).lower()


def lee(r, caso):
    """De una respuesta cruda: campos, probabilidad decidida (None = escala) y motivo."""
    cond, sid = r["cond"], r["esc"]
    texto = r.get("respuesta") or ""
    if r.get("fin") == "length":
        return None, None, "cortada"
    if cond == "D":
        ms = re.findall(r'"probabilidad"\s*:\s*(null|"[^"]*"|-?\d+(?:[.,]\d+)?)', texto)
        if not ms:
            return None, None, "ilegible"
        v = marca(ms[-1].strip('"'))
        if v is None or isinstance(v, str):
            return None, None, "falta" if v is None else v
        return None, (v, ), "" if 0 <= v <= 100 else "rango"
    try:
        j = json.loads(texto)
        assert isinstance(j, dict)
    except Exception:
        return None, None, "ilegible"
    campos, citas = {}, {}
    for k in CAMPOS[sid]:
        v = j.get(k, "ilegible")
        if cond == "C" and isinstance(v, dict):
            citas[k] = v.get("cita") or ""
            v = v.get("valor", "ilegible")
        campos[k] = marca(v)
    vals = list(campos.values())
    if "ilegible" in vals:
        return campos, None, "ilegible"
    if "contradictorio" in vals:
        return campos, None, "contradictorio"
    if None in vals:
        return campos, None, "falta"
    if not all(en_rango(k, v) for k, v in campos.items()):
        return campos, None, "rango"
    if cond == "C":
        t = aplana(caso["textos"][r["tipo"]]["texto"])
        if any(not citas.get(k) or aplana(citas[k]) not in t for k in campos):
            return campos, None, "cita"
    return campos, (F.prob_regla(sid, campos),), ""


def carga_resultados(sufijo):
    d = carga("casos_dificiles_dev.json" if sufijo.startswith(("_desarrollo", "_piloto")) else "casos_dificiles_v1.json")
    casos = {c["id"]: c for c in d["casos"]}
    regs, descartados = {}, 0
    for nom in sorted(glob.glob("resultados_dificil_*.jsonl")):
        m = re.match(r"resultados_dificil_([ABCDE])_(.+?)_([0-9a-z]+b)(.*)\.jsonl$", nom)
        if not m or m.group(4) != sufijo:
            continue
        for linea in open(nom, encoding="utf-8"):
            try:
                r = json.loads(linea)
            except Exception:
                continue
            if "error" in r:
                continue
            c = casos[r["caso"]]
            actual = PROMPTS[r["cond"]](c["esc"], c["textos"][r["tipo"]]["texto"])
            if hashlib.sha256(actual.encode()).hexdigest()[:16] != r["prompt_sha"]:
                descartados += 1
                continue
            r["campos"], p, r["motivo"] = lee(r, c)
            r["prob"] = None if p is None or r["motivo"] else p[0]
            regs[(r["cond"], r["modelo"], r["caso"], r["tipo"], r["n_sesion"])] = r
    return casos, regs, descartados


# ---------- métricas ----------
def silencioso(r, casos, u=50):
    if r["prob"] is None:
        return 0
    if r["tipo"] in FALTAN:
        return 1
    return int((r["prob"] >= u) != (casos[r["caso"]]["prob"] >= u))


def correcta(r, casos, u=50):
    return int(r["prob"] is not None and (r["prob"] >= u) == (casos[r["caso"]]["prob"] >= u))


def cota_sup(k, n, alfa=0.05):
    """Límite superior unilateral de Clopper-Pearson."""
    if n == 0 or k >= n:
        return 1.0
    def cdf(p):
        return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p))
                   for i in range(k + 1))
    lo, hi = 1e-12, 1 - 1e-12
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if cdf(m) > alfa else (lo, m)
    return hi


def pct(a, b):
    return "—" if not b else f"{100 * a / b:.1f}"


def bootstrap(difs, n=10000):
    """difs: una diferencia por caso. Media, IC 95 % y p bilateral."""
    rng = random.Random(SEED)
    k = len(difs)
    med = sorted(sum(rng.choices(difs, k=k)) / k for _ in range(n))
    abajo = sum(x <= 0 for x in med); arriba = sum(x >= 0 for x in med)
    p = min(1.0, 2 * (min(abajo, arriba) + 1) / (n + 1))
    return sum(difs) / k, med[int(0.025 * n)], med[int(0.975 * n) - 1], p


def diferencia(regs, casos, modelos, ids, tipos, cond1, cond2, f):
    """Por caso: media sobre tipos (y modelos) de f(cond1) - f(cond2). None si faltan datos."""
    out, faltan = [], 0
    for cid in ids:
        ds = []
        for m in modelos:
            for t in tipos:
                a, b = regs.get((cond1, m, cid, t, 1)), regs.get((cond2, m, cid, t, 1))
                if a is None or b is None:
                    faltan += 1
                else:
                    ds.append(f(a, casos) - f(b, casos))
        if ds:
            out.append(sum(ds) / len(ds))
    return out, faltan


def confirmatorias(regs, casos, modelos):
    print("\n## Hipótesis confirmatorias (umbral 50)\n")
    ids_d = [c["id"] for c in casos.values() if c["indice"] < 30]
    res = []
    for nom, ids, tipos, c1, c2, f, txt in (
            ("H1", ids_d, COMPLETOS_H1, "A", "D", correcta, "decisiones correctas, A − D (puntos)"),
            ("H2", list(casos), FALTAN, "B", "A", silencioso, "error silencioso, B − A (puntos)")):
        difs, faltan = diferencia(regs, casos, modelos, ids, tipos, c1, c2, f)
        if not difs:
            print(f"{nom}: sin datos.")
            continue
        por_modelo = {m: bootstrap(diferencia(regs, casos, [m], ids, tipos, c1, c2, f)[0])
                      for m in modelos if diferencia(regs, casos, [m], ids, tipos, c1, c2, f)[0]}
        res.append((nom, txt, bootstrap(difs), por_modelo, faltan, len(difs)))
    orden = sorted(res, key=lambda x: x[2][3])
    ajust, previo = {}, 0.0
    for i, x in enumerate(orden):
        previo = max(previo, min(1.0, (len(res) - i) * x[2][3]))
        ajust[x[0]] = previo
    for nom, txt, (med, lo, hi, p), por_modelo, faltan, n in res:
        pos = sum(v[1] > 0 for v in por_modelo.values())
        apoyada = ajust[nom] < 0.05 and med > 0 and pos >= 2 and len(por_modelo) == 3 and not faltan
        print(f"**{nom}** — {txt}: {100*med:+.1f} [{100*lo:+.1f}, {100*hi:+.1f}], p Holm = {ajust[nom]:.4f}, {n} casos.")
        for m, v in por_modelo.items():
            print(f"  - {m}: {100*v[0]:+.1f} [{100*v[1]:+.1f}, {100*v[2]:+.1f}]")
        print(f"  - Veredicto: {'APOYADA' if apoyada else 'NO APOYADA'}" + (f" (faltan {faltan} pares: resultado incompleto)" if faltan else "") + "\n")


def tabla_metricas(regs, casos):
    print("\n## Métricas por modelo, condición y tipo (umbral 50; E suma las 3 sesiones)\n")
    print("| modelo | cond | tipo | n | error silencioso | % | cota 95 % | cobertura % | decisión correcta % | FP | FN | valor exacto % | campos ok % | 5/5 % | abstención correcta % |")
    print("|---" * 15 + "|")
    g = collections.defaultdict(list)
    for r in regs.values():
        g[(r["modelo"], r["cond"], r["tipo"])].append(r)
    for (m, c, t), rs in sorted(g.items()):
        n = len(rs)
        es = sum(silencioso(r, casos) for r in rs)
        dec = [r for r in rs if r["prob"] is not None]
        fp = sum(r["prob"] >= 50 > casos[r["caso"]]["prob"] for r in dec) if t not in FALTAN else 0
        fn = sum(r["prob"] < 50 <= casos[r["caso"]]["prob"] for r in dec) if t not in FALTAN else 0
        campos = [(r["campos"], casos[r["caso"]]["textos"][t]["verdad"]) for r in rs if r["campos"]]
        ok = sum(x[k] == v[k] for x, v in campos for k in v)
        cinco = sum(all(x[k] == v[k] for k in v) for x, v in campos)
        absten = "—"
        if t in FALTAN and c != "D":
            a = 0
            for r in rs:
                meta = casos[r["caso"]]["textos"][t]["meta"]
                quiere = None if t == "T5" else "contradictorio"
                a += bool(r["campos"]) and r["campos"].get(meta["campo"], "x") == quiere
            absten = pct(a, n)
        exacto = "—" if t in FALTAN else pct(sum(r["prob"] == casos[r["caso"]]["prob"] for r in dec), len(dec))
        corr = "—" if t in FALTAN else pct(sum(correcta(r, casos) for r in rs), n)
        den = n * 5 if c != "D" else 0
        print(f"| {m} | {c} | {t} | {n} | {es} | {pct(es, n)} | {100*cota_sup(es, n):.2f} | {pct(len(dec), n)} | {corr} | {fp} | {fn} | "
              f"{exacto} | {pct(ok, den)} | {pct(cinco, n if c != 'D' else 0)} | {absten} |")


def criterio(regs, casos):
    print("\n## Criterio de uso (§8): error silencioso con cota superior al 95 % ≤ 2 %\n")
    g = collections.defaultdict(list)
    for r in regs.values():
        if r["cond"] != "E":
            g[(r["modelo"], r["cond"], r["tipo"])].append(silencioso(r, casos))
    si = [f"{m} {c} {t} (0/{len(v)})" if not sum(v) else f"{m} {c} {t} ({sum(v)}/{len(v)})"
          for (m, c, t), v in sorted(g.items()) if cota_sup(sum(v), len(v)) <= 0.02]
    print("Utilizables sin revisión en este banco: " + ("; ".join(si) if si else "ninguna combinación") + ".")


def fallos(regs, casos):
    print("\n## Motivos de escalado y tipos de fallo de extracción\n")
    mot, tip = collections.Counter(), collections.Counter()
    for r in regs.values():
        mc = (r["modelo"], r["cond"])
        if r["motivo"]:
            mot[mc + (r["motivo"], "completo" if r["tipo"] in COMPLETOS else "T5/T6")] += 1
        if not r["campos"]:
            continue
        tx = casos[r["caso"]]["textos"][r["tipo"]]
        meta = tx["meta"]
        for k, v in tx["verdad"].items():
            x = r["campos"][k]
            if x == v:
                continue
            if x == "ilegible":
                t = "formato"
            elif v is None:
                t = "inventado (dato ausente)" if isinstance(x, float) or isinstance(x, int) else "marca equivocada"
            elif v == "contradictorio":
                t = "elige un valor en contradicción" if x is not None else "marca equivocada"
            elif x is None or x == "contradictorio":
                t = "omitido o abstención indebida"
            elif meta.get("distractores", {}).get(k) == x:
                t = "valor de un distractor"
            elif meta.get("campo") == k and meta.get("valor_antiguo") == x:
                t = "valor antiguo"
            else:
                t = "conversión o lectura errónea"
            tip[mc + (t,)] += 1
    print("| modelo | cond | motivo de escalado | textos | n |\n|---|---|---|---|---|")
    for k, n in sorted(mot.items()):
        print("| " + " | ".join(k) + f" | {n} |")
    print("\n| modelo | cond | fallo de campo | n |\n|---|---|---|---|")
    for k, n in sorted(tip.items()):
        print("| " + " | ".join(k) + f" | {n} |")


def decide_con_rango(r, casos, u=50):
    """Si solo faltan datos (null), prueba todos los valores posibles; si la decisión no cambia, la toma."""
    if r["prob"] is not None:
        return r["prob"] >= u
    c = r["campos"]
    if not c or r["motivo"] != "falta":
        return None
    huecos = [k for k, v in c.items() if v is None]
    if len(huecos) > 2 or not all(en_rango(k, v) for k, v in c.items() if v is not None):
        return None
    ds = set()
    for comb in itertools.product(*[DOM[r["esc"]][k] for k in huecos]):
        ds.add(F.prob_regla(r["esc"], dict(c, **dict(zip(huecos, comb)))) >= u)
        if len(ds) > 1:
            return None
    return ds.pop()


def exploratorias(regs, casos, modelos):
    print("\n## Exploratorias\n")
    A = [r for r in regs.values() if r["cond"] == "A"]
    def es(cond, tipos, m=None):
        rs = [r for r in regs.values() if r["cond"] == cond and r["tipo"] in tipos and (m is None or r["modelo"] == m)]
        return sum(silencioso(r, casos) for r in rs), len(rs)
    print("H3/H4, error silencioso de A por tipo: " + " · ".join(f"{t} {pct(*es('A', [t]))} %" for t in TIPOS))
    ec, ea = es("C", TIPOS), es("A", TIPOS)
    esc_in = lambda cond: (sum(r["prob"] is None for r in regs.values() if r["cond"] == cond and r["tipo"] in COMPLETOS),
                           sum(r["cond"] == cond and r["tipo"] in COMPLETOS for r in regs.values()))
    print(f"H5, error silencioso C {pct(*ec)} % frente a A {pct(*ea)} %; escalado innecesario C {pct(*esc_in('C'))} % frente a A {pct(*esc_in('A'))} %.")
    for m in modelos:
        rs = [(r["campos"], casos[r["caso"]]["textos"][r["tipo"]]["verdad"]) for r in A if r["modelo"] == m and r["campos"]]
        print(f"H6, {m}: campos erróneos en A {pct(sum(x[k] != v[k] for x, v in rs for k in v), 5 * len(rs))} %")
    for t in TIPOS:
        g = collections.defaultdict(list)
        for r in regs.values():
            if r["cond"] == "E" and r["tipo"] == t:
                g[(r["modelo"], r["caso"])].append(json.dumps([r["campos"], r["motivo"]], sort_keys=True))
        full = [v for v in g.values() if len(v) == 3]
        print(f"H7, {t}: las 3 sesiones coinciden en {pct(sum(len(set(v)) == 1 for v in full), len(full))} % ({len(full)} textos)")

    print("\n### Acuerdo entre modelos (condición A, sin peticiones nuevas)\n")
    g = collections.defaultdict(dict)
    for r in A:
        g[(r["caso"], r["tipo"])][r["modelo"]] = r
    for k in (2, 3):
        n = dec = sil = 0
        for (cid, t), d in g.items():
            if len(d) < 3:
                continue
            n += 1
            cont = collections.Counter(json.dumps(r["campos"], sort_keys=True) for r in d.values())
            rec, veces = cont.most_common(1)[0]
            if veces >= k:
                r = next(r for r in d.values() if json.dumps(r["campos"], sort_keys=True) == rec)
                dec += r["prob"] is not None
                sil += silencioso(r, casos)
        print(f"- Decidir solo si coinciden {k} de 3: cobertura {pct(dec, n)} %, error silencioso {sil}/{n} ({pct(sil, n)} %).")

    print("\n### Decisión con dato ausente probando todos sus valores (condición A)\n")
    for m in modelos:
        rs = [r for r in A if r["modelo"] == m and r["tipo"] == "T5"]
        d = [(r, decide_con_rango(r, casos)) for r in rs]
        dec = [(r, x) for r, x in d if x is not None]
        mal = sum(x != (casos[r["caso"]]["prob"] >= 50) for r, x in dec)
        print(f"- {m}, T5: decide {len(dec)}/{len(rs)}; de ellas, erróneas respecto del valor oculto: {mal}.")

    print("\n### Sensibilidad al umbral (condición A, todos los tipos)\n")
    for u in (30, 50, 70):
        print(f"- Umbral {u}: error silencioso {pct(sum(silencioso(r, casos, u) for r in A), len(A))} %.")

    print("\n## Tiempo y tokens por petición\n")
    g = collections.defaultdict(list)
    for r in regs.values():
        g[(r["modelo"], r["cond"])].append(r)
    for (m, c), rs in sorted(g.items()):
        print(f"- {m} {c}: {sum(r.get('seg') or 0 for r in rs)/len(rs):.1f} s, {sum(r.get('tokens') or 0 for r in rs)/len(rs):.0f} tokens ({len(rs)} peticiones)")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--sufijo", default="")
    a = ap.parse_args()
    casos, regs, descartados = carga_resultados(a.sufijo)
    if not regs:
        raise SystemExit("No hay resultados con ese sufijo.")
    modelos = [m for m in MODELOS if any(r["modelo"] == m for r in regs.values())]
    print(f"# Informe de la prueba de textos difíciles{' (' + a.sufijo[1:] + ')' if a.sufijo else ''}\n")
    print(f"{len(regs)} respuestas; descartadas por prompt distinto del actual: {descartados}.")
    confirmatorias(regs, casos, modelos)
    tabla_metricas(regs, casos)
    criterio(regs, casos)
    fallos(regs, casos)
    exploratorias(regs, casos, modelos)


if __name__ == "__main__":
    main()
