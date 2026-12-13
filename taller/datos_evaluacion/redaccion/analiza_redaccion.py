# -*- coding: utf-8 -*-
"""Análisis PRERREGISTRADO de la prueba «redacción fija frente a variable» (ver el plan en taller/).

Uso:  python analiza_redaccion.py resultados_redaccion_*.jsonl --escenarios escenarios_v1.json [--umbral 50] [--boot 2000]
Solo biblioteca estándar. Imprime un informe de texto (redirígelo a un fichero). Nada se decide a mano:
las reglas de lectura están fijadas en el plan y el informe las aplica y las enuncia al final.

Métrica primaria: ACUERDO entre dos consultas independientes de un mismo caso = probabilidad de que dos
llamadas (en sesiones distintas) den la misma decisión (valor >= umbral). Política FIJA: la misma redacción
en ambas llamadas. Política VARIABLE: cada llamada usa una redacción sorteada de la lista (puede repetirse).
Se calcula de forma exacta con los datos factoriales (sin sorteos). IC 95 % por bootstrap sobre CASOS.

Desviación del 13/12/2026, antes de D1 (ver §11 del plan): exactitud y fija validada frente a p (no frente a y);
nuevas secciones [2b] sensibilidad a «>» frente a «≥», [2c] dependencia de la plantilla (H7), [3b] promedio de
redacciones frente a fija (H8), y columna de acierto frente a p en [4]. H1 y su regla no cambian.
"""
import argparse, collections, itertools, json, math, random, statistics, sys

# ----------------------------------------------------------------------------- utilidades
def acuerdo_fija(ds):
    xs = [d for d in ds if d is not None]
    n = len(xs)
    if n < 2:
        return None
    n1 = sum(xs); n0 = n - n1
    return (n1 * (n1 - 1) + n0 * (n0 - 1)) / (n * (n - 1))


def conteos(dmat, ws, sess):
    n1 = {s: sum(1 for w in ws if dmat[w].get(s) == 1) for s in sess}
    n0 = {s: sum(1 for w in ws if dmat[w].get(s) == 0) for s in sess}
    return n1, n0


def acuerdo_pares(n1, n0, sess):
    num = den = 0
    for s in sess:
        for t in sess:
            if s != t:
                num += n1[s] * n1[t] + n0[s] * n0[t]
                den += (n1[s] + n0[s]) * (n1[t] + n0[t])
    return num / den if den else None


def media(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def ic_media(xs, B, rng):
    xs = [x for x in xs if x is not None]
    n = len(xs)
    if n < 2:
        return (None, None)
    ms = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(B))
    return (ms[int(.025 * B)], ms[int(.975 * B) - 1])


def f(x, d=3):
    return "n/d" if x is None else f"{x:.{d}f}"


def auroc(scores, labels):
    pos = [s for s, l in zip(scores, labels) if l == 1]; neg = [s for s, l in zip(scores, labels) if l == 0]
    if not pos or not neg:
        return None
    w = sum((1.0 if p > q else 0.5 if p == q else 0.0) for p in pos for q in neg)
    return w / (len(pos) * len(neg))


def sd(x):
    return statistics.stdev(x) if len(x) > 1 else 0.0

# ----------------------------------------------------------------------------- carga
def cargar(ficheros):
    rec = []
    for fn in ficheros:
        for l in open(fn, encoding="utf-8"):
            if l.strip():
                rec.append(json.loads(l))
    return rec


def preparar(recs, tipos):
    ses = collections.defaultdict(list)
    for r in recs:
        ses[r["sesion"]].append(r)
    esperado = len({(r["caso"], r["red"]) for r in recs})
    validas, excl = [], []
    for s, rs in sorted(ses.items()):
        fallos = sum(1 for r in rs if r.get("valor") is None)
        (validas if len(rs) >= esperado and fallos <= 0.05 * len(rs) else excl).append(s)
    V = collections.defaultdict(dict)
    for r in recs:
        if r["sesion"] in validas and r.get("valor") is not None:
            V[(r["caso"], r["red"])][r["sesion"]] = r["valor"]
    dia = {r["sesion"]: r.get("dia", "?") for r in recs}
    return dict(V=V, sess=validas, excl=excl, esperado=esperado, dia=dia, nrec=len(recs),
                nfallo=sum(1 for r in recs if r.get("valor") is None),
                ws=sorted({r["red"] for r in recs}), casos=sorted({r["caso"] for r in recs}),
                escen={r["caso"]: r["escenario"] for r in recs})

# ----------------------------------------------------------------------------- informe de un grupo
def informe(modelo, modo, recs, E, tipos, A, rng):
    P = preparar(recs, tipos)
    V, sess, ws, casos = P["V"], P["sess"], P["ws"], P["casos"]
    print("\n" + "=" * 100); print(f"MODELO {modelo} · modo {modo}"); print("=" * 100)
    print(f"Peticiones: {P['nrec']} · sin valor: {P['nfallo']} ({100*P['nfallo']/max(1,P['nrec']):.1f} %) · celdas esperadas por sesión: {P['esperado']}")
    print(f"Sesiones válidas: {len(sess)} (días: {dict(collections.Counter(P['dia'][s] for s in sess))}) · excluidas por incompletas o con más de 5 % sin valor: {P['excl'] or 'ninguna'}")
    if len(sess) < 2:
        print("Se necesitan al menos 2 sesiones válidas; no se calcula nada más."); return None
    wb = "W1"
    triv = [w for w in ws if tipos[w] in ("base", "trivial")]
    sinext = [w for w in ws if tipos[w] not in ("idioma", "polaridad", "instruccion")]
    pools = {"todas": ws, "solo base y triviales": triv, "sin idioma ni polaridad": sinext}

    # ---- 1) componentes de varianza
    print("\n[1] ¿CUÁNTO SE MUEVE EL VALOR? Desviación típica entre sesiones (misma redacción) y entre redacciones (mismo caso, sin ruido de sesión)")
    sv_c, wv_c = {}, {}
    for c in casos:
        svs, ms = [], []
        for w in ws:
            v = list(V.get((c, w), {}).values())
            if len(v) >= 2:
                svs.append(statistics.variance(v))
            if v:
                ms.append(statistics.mean(v))
        if svs and len(ms) >= 2:
            S = statistics.mean(len(V[(c, w)]) for w in ws if (c, w) in V)
            sv_c[c] = statistics.mean(svs); wv_c[c] = max(0.0, statistics.variance(ms) - sv_c[c] / S)

    def razon(cs):
        a = statistics.mean(sv_c[c] for c in cs); b = statistics.mean(wv_c[c] for c in cs)
        return math.sqrt(a), math.sqrt(b), (math.sqrt(b / a) if a > 0 else None)
    for nombre, cs in [("TOTAL", list(sv_c))] + [(f"escenario {s}", [c for c in sv_c if P["escen"][c] == s]) for s in sorted(set(P["escen"].values()))]:
        if not cs:
            continue
        a, b, r = razon(cs)
        rs = []
        for _ in range(A.boot):
            m = [cs[rng.randrange(len(cs))] for _ in cs]
            x = statistics.mean(sv_c[c] for c in m); y = statistics.mean(wv_c[c] for c in m)
            rs.append(math.sqrt(y / x) if x > 0 else float("inf"))
        rs.sort()
        print(f"  {nombre:24s} SD sesiones {f(a,2)} · SD redacciones {f(b,2)} · cociente {f(r,1)}  [IC95 {f(rs[int(.025*len(rs))],1)}–{f(rs[int(.975*len(rs))-1],1)}]  (n={len(cs)} casos)")
    print("  Efecto por tipo de cambio: diferencia absoluta media entre la media de la redacción y la de W1 (puntos de 0 a 100)")
    for t in ("trivial", "estilo", "instruccion", "polaridad", "idioma"):
        wt = [w for w in ws if tipos[w] == t]
        d = [abs(statistics.mean(V[(c, w)].values()) - statistics.mean(V[(c, wb)].values()))
             for c in casos for w in wt if (c, w) in V and (c, wb) in V]
        if d:
            print(f"    {t:10s} {'+'.join(wt):10s} {f(statistics.mean(d),1)} puntos (n={len(d)})")

    # ---- 2) acuerdo entre políticas por umbral
    primario = None
    for tau in E["umbrales"]:
        por_caso = {}
        for c in casos:
            dm = {w: {s: (None if (c, w) not in V or s not in V[(c, w)] else int(V[(c, w)][s] >= tau)) for s in sess} for w in ws}
            fija = {w: acuerdo_fija([dm[w][s] for s in sess]) for w in ws}
            d = {"fija": fija}
            for nom, pool in pools.items():
                n1, n0 = conteos(dm, pool, sess); d[nom] = acuerdo_pares(n1, n0, sess)
            por_caso[c] = d
        cs = [c for c in casos if por_caso[c]["todas"] is not None]
        fm = [media(list(por_caso[c]["fija"].values())) for c in cs]
        var = [por_caso[c]["todas"] for c in cs]
        dif = [a - b for a, b in zip(fm, var)]
        mk = lambda w: media([por_caso[c]["fija"][w] for c in cs])
        wmin, wmax = min(ws, key=mk), max(ws, key=mk)
        lo, hi = ic_media(dif, A.boot, rng)
        marca = "  ← PRIMARIO" if tau == A.umbral else "  (exploratorio)"
        print(f"\n[2] ACUERDO entre dos consultas independientes · umbral {tau}{marca}")
        print(f"  política FIJA (media de las {len(ws)} redacciones usadas como fija): {f(media(fm))} · peor fija {wmin} {f(mk(wmin))} · mejor fija {wmax} {f(mk(wmax))}")
        for nom in pools:
            xs = [por_caso[c][nom] for c in cs]
            ic_lo, ic_hi = ic_media(xs, A.boot, rng)   # un solo bootstrap para los dos extremos (desviación 13/12/2026)
            print(f"  política VARIABLE ({nom:26s}): {f(media(xs))}  [IC95 {f(ic_lo)}–{f(ic_hi)}]")
        print(f"  DIFERENCIA fija − variable(todas): {f(media(dif))}  [IC95 {f(lo)}–{f(hi)}]  (n={len(cs)} casos)")
        for s in sorted(set(P["escen"].values())):
            ss = [i for i, c in enumerate(cs) if P["escen"][c] == s]
            print(f"     escenario {s}: fija {f(media([fm[i] for i in ss]))} · variable {f(media([var[i] for i in ss]))}")
        if tau == A.umbral:
            primario = dict(dif=dif, lo=lo, hi=hi, media=media(dif), fija=media(fm), variable=media(var))

    # ---- 2b) sensibilidad a la regla de decisión (desviación 13/12/2026, exploratoria)
    tau = A.umbral
    iguales = sum(1 for v in V.values() for x in v.values() if x == tau)
    total = sum(len(v) for v in V.values())
    print(f"\n[2b] SENSIBILIDAD a la regla de decisión al umbral {tau}: valores exactamente iguales al umbral {iguales} de {total} ({100*iguales/max(1,total):.1f} %)")
    for nombre_op, op in (("valor ≥ umbral (plan)", lambda x: x >= tau), ("valor > umbral", lambda x: x > tau)):
        fm_, var_ = [], []
        for c in casos:
            dm = {w: {s: (None if (c, w) not in V or s not in V[(c, w)] else int(op(V[(c, w)][s]))) for s in sess} for w in ws}
            n1, n0 = conteos(dm, ws, sess)
            a_var = acuerdo_pares(n1, n0, sess)
            if a_var is None:
                continue
            fm_.append(media([acuerdo_fija([dm[w][s] for s in sess]) for w in ws])); var_.append(a_var)
        d_ = [a - b for a, b in zip(fm_, var_)]
        l_, h_ = ic_media(d_, A.boot, rng)
        print(f"  {nombre_op:24s} fija {f(media(fm_))} · variable {f(media(var_))} · diferencia {f(media(d_))} [IC95 {f(l_)}–{f(h_)}]")

    # ---- 2c) dependencia de la plantilla (H7, secundaria; desviación 13/12/2026)
    # Para cada caso: decisión de cada redacción con su valor medio entre sesiones (sin ruido de sesión).
    # Un caso «depende de la plantilla» si no todas las redacciones del grupo dan la misma decisión.
    # También: probabilidad de que dos plantillas distintas, elegidas al azar, decidan distinto.
    print("\n[2c] DEPENDENCIA DE LA PLANTILLA (H7): ¿cambia la decisión según qué redacción se haya fijado?")
    print("     casos dependientes = alguna redacción del grupo decide distinto; desacuerdo entre plantillas = P(dos redacciones distintas al azar deciden distinto)")
    for tau_ in E["umbrales"]:
        for nom, pool in (("todas", ws), ("solo base y triviales", triv)):
            dep, des = [], []
            for c in casos:
                ds = [int(statistics.mean(V[(c, w)].values()) >= tau_) for w in pool if (c, w) in V and V[(c, w)]]
                if len(ds) < 2:
                    continue
                dep.append(int(len(set(ds)) > 1))
                k1 = sum(ds); k = len(ds)
                des.append(2 * k1 * (k - k1) / (k * (k - 1)))
            lo_d, hi_d = ic_media(dep, A.boot, rng); lo_s, hi_s = ic_media(des, A.boot, rng)
            marca = "  ← H7" if (tau_ == A.umbral and nom == "todas") else ""
            print(f"  umbral {tau_} · {nom:22s} casos dependientes {f(media(dep))} [IC95 {f(lo_d)}–{f(hi_d)}] · desacuerdo entre plantillas {f(media(des))} [IC95 {f(lo_s)}–{f(hi_s)}]  (n={len(dep)}){marca}")

    # ---- 3) exactitud frente al valor de referencia
    print("\n[3] EXACTITUD frente al valor de referencia (desenlace y y probabilidad verdadera p que el LLM no ve)")
    y = {c: E["y"][c] for c in casos}; p = {c: E["p"][c] for c in casos}
    base = statistics.mean(y.values()); bs0 = statistics.mean((base - y[c]) ** 2 for c in casos)
    print(f"  Brier de la tasa base (predictor constante {base:.2f}): {f(bs0)}  · menos es mejor; una redacción útil debe quedar por debajo")
    tau = A.umbral
    print(f"  Frente a p (desviación 13/12/2026, preferente): ECM = error cuadrático medio de v/100 frente a p; r = correlación de Pearson entre caso y p;")
    print(f"  acierto = proporción de llamadas cuya decisión (v ≥ {tau}) coincide con la de la referencia (100·p ≥ {tau}). Frente a y (plan original, ruidoso): Brier y AUROC.")
    print("  redacción tipo          ECM(p)  sesgo(v-p)  MAE|v-p|  r(v,p)  acierto(p)  |  Brier(y)  AUROC(y)")

    def pearson(a, b):
        if len(a) < 3 or statistics.pstdev(a) == 0 or statistics.pstdev(b) == 0:
            return None
        ma, mb = statistics.mean(a), statistics.mean(b)
        return sum((x - ma) * (z - mb) for x, z in zip(a, b)) / (len(a) * statistics.pstdev(a) * statistics.pstdev(b))

    def ecm_p(w, cs):
        xs = [(V[(c, w)][s] / 100 - p[c]) ** 2 for c in cs if (c, w) in V for s in V[(c, w)]]
        return statistics.mean(xs) if xs else None

    def acierto_p(w, cs):
        xs = [int((V[(c, w)][s] >= tau) == (100 * p[c] >= tau)) for c in cs if (c, w) in V for s in V[(c, w)]]
        return statistics.mean(xs) if xs else None

    brier_w = {}
    for w in ws:
        bs = [(V[(c, w)][s] / 100 - y[c]) ** 2 for c in casos if (c, w) in V for s in V[(c, w)]]
        mv = {c: statistics.mean(V[(c, w)].values()) / 100 for c in casos if (c, w) in V}
        sesgo = statistics.mean(mv[c] - p[c] for c in mv); mae = statistics.mean(abs(mv[c] - p[c]) for c in mv)
        aus = []
        for s in sorted(set(P["escen"].values())):
            cc = [c for c in mv if P["escen"][c] == s]
            a = auroc([mv[c] for c in cc], [y[c] for c in cc])
            if a is not None:
                aus.append(a)
        brier_w[w] = statistics.mean(bs)
        r = pearson([mv[c] for c in mv], [p[c] for c in mv])
        print(f"  {w:8s} {tipos[w]:11s} {f(ecm_p(w, casos))}   {sesgo:+.3f}      {f(mae)}    {f(r,2)}    {f(acierto_p(w, casos))}      |  {f(brier_w[w])}    {f(media(aus))}")
    # política fija validada: elegir en la mitad A de los casos, evaluar en la B
    selA = [c for i, c in enumerate(casos) if i % 2 == 0]; evB = [c for i, c in enumerate(casos) if i % 2 == 1]
    eA = {w: ecm_p(w, selA) for w in ws if ecm_p(w, selA) is not None}
    wstar = min(eA, key=eA.get)          # desviación 13/12/2026: se elige por ECM frente a p, no por Brier frente a y
    print(f"  FIJA VALIDADA (preferente): se elige por ECM frente a p en la mitad A → {wstar}; en la mitad B (no usada para elegir): "
          f"ECM {f(ecm_p(wstar, evB))} frente a {f(media([ecm_p(w, evB) for w in ws]))} de la media de las redacciones · "
          f"acierto(p) {f(acierto_p(wstar, evB))} frente a {f(media([acierto_p(w, evB) for w in ws]))}")
    bA = {w: statistics.mean((V[(c, w)][s] / 100 - y[c]) ** 2 for c in selA if (c, w) in V for s in V[(c, w)]) for w in ws}
    wstar_y = min(bA, key=bA.get)
    def brier_B(w):
        return statistics.mean((V[(c, w)][s] / 100 - y[c]) ** 2 for c in evB if (c, w) in V for s in V[(c, w)])
    print(f"  FIJA VALIDADA según el plan original (Brier frente a y, se conserva por transparencia): {wstar_y}; mitad B: Brier {f(brier_B(wstar_y))} frente a {f(statistics.mean(brier_B(w) for w in ws))} de la media")

    # ---- 3b) promedio de redacciones frente a fija (H8, secundaria; desviación 13/12/2026)
    # En cada sesión, el valor del caso es la media de las redacciones del grupo; se compara con la fija validada.
    print(f"\n[3b] PROMEDIO DE REDACCIONES frente a FIJA (H8): ¿promediar varias redacciones se acerca más a p que fijar una? (mitad B, umbral {tau})")
    def prom(c, s, pool):
        xs = [V[(c, w)][s] for w in pool if (c, w) in V and s in V[(c, w)]]
        return statistics.mean(xs) if xs else None
    filas = [("fija validada " + wstar, lambda c, s: V[(c, wstar)].get(s) if (c, wstar) in V else None),
             ("promedio de todas", lambda c, s: prom(c, s, ws)),
             ("promedio de base y triviales", lambda c, s: prom(c, s, triv))]
    print("  política                         ECM(p)   acierto(p)   acuerdo entre sesiones")
    for nombre_f, fn in filas:
        e2, ac, acu = [], [], []
        for c in evB:
            vals = {s: fn(c, s) for s in sess}
            vals = {s: v for s, v in vals.items() if v is not None}
            for v in vals.values():
                e2.append((v / 100 - p[c]) ** 2); ac.append(int((v >= tau) == (100 * p[c] >= tau)))
            ds = [int(v >= tau) for v in vals.values()]
            a = acuerdo_fija(ds)
            if a is not None:
                acu.append(a)
        print(f"  {nombre_f:32s} {f(media(e2))}    {f(media(ac))}        {f(media(acu))}")
    difs = []
    for c in evB:
        for s in sess:
            vf, vp = (V[(c, wstar)].get(s) if (c, wstar) in V else None), prom(c, s, ws)
            if vf is not None and vp is not None:
                difs.append((vf / 100 - p[c]) ** 2 - (vp / 100 - p[c]) ** 2)
    por_c = collections.defaultdict(list)
    i = 0
    for c in evB:
        for s in sess:
            if (c, wstar) in V and s in V[(c, wstar)] and prom(c, s, ws) is not None:
                por_c[c].append(difs[i]); i += 1
    dc = [statistics.mean(v) for v in por_c.values()]
    l8, h8 = ic_media(dc, A.boot, rng)
    print(f"  ECM(fija) − ECM(promedio de todas), por caso: {f(media(dc),4)} [IC95 {f(l8,4)}–{f(h8,4)}]  (> 0: el promedio se acerca más a p; n={len(dc)} casos)")
    def acuerdos_caso(c, tau_):
        dm_ = {w: {s: (None if (c, w) not in V or s not in V[(c, w)] else int(V[(c, w)][s] >= tau_)) for s in sess} for w in ws}
        n1_, n0_ = conteos(dm_, ws, sess)
        return {w: acuerdo_fija([dm_[w][s] for s in sess]) for w in ws}, acuerdo_pares(n1_, n0_, sess)
    ev = [acuerdos_caso(c, A.umbral) for c in evB]
    print(f"  En la mitad B, umbral {A.umbral}: acuerdo con la fija validada {wstar} {f(media([e[0][wstar] for e in ev]))} · media de las fijas {f(media([media(list(e[0].values())) for e in ev]))} · variable {f(media([e[1] for e in ev]))}")

    # ---- 4) mitigaciones al umbral primario
    tau = A.umbral
    print(f"\n[4] MITIGACIONES al umbral {tau} · escalado = no se decide y pasa a una persona; acuerdo y exactitud solo sobre lo decidido")
    print("  política                                   escalado   acuerdo   exactitud frente a y   acierto frente a p ≥ umbral")
    def evalua(nombre, calls_por_caso_sesion):
        """calls[c][s] = lista de decisiones 1/0/None(escalada) de las llamadas de esa sesión."""
        esc, acu, acc, accp = [], [], [], []
        for c in casos:
            n1 = {s: sum(1 for d in calls_por_caso_sesion[c][s] if d == 1) for s in sess}
            n0 = {s: sum(1 for d in calls_por_caso_sesion[c][s] if d == 0) for s in sess}
            tot = sum(len(calls_por_caso_sesion[c][s]) for s in sess); dec = sum(n1.values()) + sum(n0.values())
            if tot:
                esc.append(1 - dec / tot)
            a = acuerdo_pares(n1, n0, sess)
            if a is not None:
                acu.append(a)
            if dec:
                acc.append((sum(n1.values()) * (y[c] == 1) + sum(n0.values()) * (y[c] == 0)) / dec)
                ref = int(100 * p[c] >= tau)
                accp.append((sum(n1.values()) * (ref == 1) + sum(n0.values()) * (ref == 0)) / dec)
        print(f"  {nombre:42s} {f(media(esc),2)}       {f(media(acu))}     {f(media(acc))}                {f(media(accp))}")
    for b in (0, 5, 10, 20):
        calls = {c: {s: [None if abs(V[(c, w)][s] - tau) < b else int(V[(c, w)][s] >= tau) for w in ws if (c, w) in V and s in V[(c, w)]] for s in sess} for c in casos}
        evalua(f"variable + banda de ±{b} puntos", calls)
    for b in (0, 10):
        mejor = wstar
        calls = {c: {s: [None if abs(V[(c, mejor)][s] - tau) < b else int(V[(c, mejor)][s] >= tau)] if (c, mejor) in V and s in V[(c, mejor)] else [] for s in sess} for c in casos}
        evalua(f"fija ({wstar}) + banda de ±{b} puntos", calls)
    calls = {}
    for c in casos:
        calls[c] = {}
        for s in sess:
            ds = {w: int(V[(c, w)][s] >= tau) for w in ws if (c, w) in V and s in V[(c, w)]}
            calls[c][s] = [(1 if all(ds[w] for w in t) else 0 if not any(ds[w] for w in t) else None) for t in itertools.combinations(sorted(ds), 3)]
    evalua("variable + acuerdo de 3 redacciones", calls)
    for b in (0, 10):
        calls = {}
        for c in casos:
            calls[c] = {}
            for s in sess:
                xs = [V[(c, w)][s] for w in ws if (c, w) in V and s in V[(c, w)]]
                m = statistics.mean(xs) if xs else None
                calls[c][s] = [] if m is None else [None if abs(m - tau) < b else int(m >= tau)]
        evalua(f"promedio de las redacciones + banda de ±{b}", calls)

    # ---- 5) entre días
    dias = sorted({P["dia"][s] for s in sess})
    if len(dias) >= 2:
        print("\n[5] ENTRE DÍAS (media por celda y día; el servidor se reinicia entre días)")
        for d1, d2 in itertools.combinations(dias, 2):
            difs, flips, n = [], 0, 0
            for k, v in V.items():
                a = [x for s, x in v.items() if P["dia"][s] == d1]; b = [x for s, x in v.items() if P["dia"][s] == d2]
                if a and b:
                    ma, mb = statistics.mean(a), statistics.mean(b); difs.append(mb - ma); n += 1
                    flips += (ma >= tau) != (mb >= tau)
            print(f"  {d1} → {d2}: diferencia media {statistics.mean(difs):+.2f} · SD {sd(difs):.2f} · decisiones distintas al umbral {tau}: {flips} de {n} celdas ({100*flips/n:.1f} %)")
    return primario


def main():
    # En Windows, al redirigir a un fichero la consola usa cp1252 y no sabe escribir «−», «≥»…
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("ficheros", nargs="+")
    ap.add_argument("--escenarios", default="escenarios_v1.json")
    ap.add_argument("--umbral", type=int, default=50, help="umbral PRIMARIO")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--semilla", type=int, default=12345)
    A = ap.parse_args()
    E0 = json.load(open(A.escenarios, encoding="utf-8"))
    E = {"umbrales": E0["umbrales"], "y": {}, "p": {}}
    for s in E0["escenarios"].values():
        for c in s["casos"]:
            E["y"][c["id"]] = c["y"]; E["p"][c["id"]] = c["p_verdadera"]
    tipos = {w: v["tipo"] for w, v in E0["redacciones"].items()}
    recs = cargar(A.ficheros)
    bad = {r.get("sha") for r in recs} - {E0["sha256"][:16]}
    print(f"Escenarios {A.escenarios} sha {E0['sha256'][:16]} · registros {len(recs)} · umbral primario {A.umbral} · bootstrap {A.boot} · semilla {A.semilla}")
    if bad:
        print(f"ATENCIÓN: hay registros con otro sha de escenarios ({bad}); no son comparables y se excluyen.")
        recs = [r for r in recs if r.get("sha") == E0["sha256"][:16]]
    # Corrección del 13/12/2026 (piloto): en modo sino, una respuesta que no empieza por SI/NO/YES es un rechazo
    # («Lo siento…»); no tiene valor aunque el ejecutor antiguo calculara uno con el top-10 de logprobs.
    rechazos = collections.Counter()
    for r in recs:
        if r.get("modo") == "sino" and r.get("valor") is not None:
            pal = (r.get("respuesta") or "").strip().split()
            pal = pal[0].strip(".,;:!¡¿?").lower() if pal else ""
            if pal not in ("si", "sí", "yes", "no"):
                r["valor"] = None
                rechazos[(r["modelo"], r["red"])] += 1
    if rechazos:
        print("Respuestas sino que no empiezan por SI/NO/YES (rechazos), tratadas como sin valor: "
              + "; ".join(f"{m} {w}: {n}" for (m, w), n in sorted(rechazos.items())))
    rng = random.Random(A.semilla)
    grupos = collections.defaultdict(list)
    for r in recs:
        grupos[(r["modelo"], r["modo"])].append(r)
    prim = {}
    for (m, modo), rs in sorted(grupos.items()):
        prim[(m, modo)] = informe(m, modo, rs, E, tipos, A, rng)
    # ---- regla de decisión de H1 (primaria: modo prob)
    print("\n" + "=" * 100); print(f"RESUMEN H1 (primaria, umbral {A.umbral}, modo prob): acuerdo fija − variable"); print("=" * 100)
    pm = {k[0]: v for k, v in prim.items() if k[1] == "prob" and v}
    for m, v in pm.items():
        print(f"  {m:24s} fija {f(v['fija'])} · variable {f(v['variable'])} · diferencia {f(v['media'])} [IC95 {f(v['lo'])}–{f(v['hi'])}]  {'IC > 0' if v['lo'] is not None and v['lo'] > 0 else 'IC incluye 0 o negativo'}")
    if pm:
        n = min(len(v["dif"]) for v in pm.values()); agg = []
        for _ in range(A.boot):
            idx = [[rng.randrange(len(v["dif"])) for _ in v["dif"]] for v in pm.values()]
            agg.append(statistics.mean(statistics.mean(v["dif"][i] for i in ix) for v, ix in zip(pm.values(), idx)))
        agg.sort(); lo, hi = agg[int(.025 * A.boot)], agg[int(.975 * A.boot) - 1]
        ok = sum(1 for v in pm.values() if v["lo"] is not None and v["lo"] > 0)
        print(f"  AGREGADO (media de modelos): diferencia {f(statistics.mean(v['media'] for v in pm.values()))} [IC95 {f(lo)}–{f(hi)}]")
        print(f"  Regla del plan: «fijar la redacción aumenta el acuerdo» queda APOYADA si el IC95 del agregado es > 0 y también lo es en al menos 2 de 3 modelos.")
        print(f"  Resultado: IC agregado {'> 0' if lo > 0 else 'no > 0'}; modelos con IC > 0: {ok} de {len(pm)} → " +
              ("APOYADA" if lo > 0 and ok >= min(2, len(pm)) else "NO APOYADA con estos datos"))


if __name__ == "__main__":
    main()
