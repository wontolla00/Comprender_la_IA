"""Analisis transversal de los chats manuales: varios modelos, mismos prompts (una respuesta por modelo y prompt).
Uso: python analiza_chat_modelos.py respuestas_chat_reducido_AAAAMMDD.csv [--umbral 50]
Informa: (1) por modelo: sesgo y error frente a la probabilidad verdadera, rango entre redacciones, decisiones inestables;
(2) por prompt: dispersion entre modelos y reparto de decisiones; (3) descomposicion: dispersion entre modelos frente a
entre redacciones (ambas en desviaciones tipicas, homogeneas); (4) efecto de cada redaccion respecto a W1.
Limite: una sola respuesta por modelo y prompt, sin semilla ni temperatura controladas: el rango entre redacciones incluye
el ruido de muestreo normal de cada servicio, que aqui no se puede separar."""
import csv, json, sys, statistics as st
from collections import defaultdict
args = sys.argv[1:]
um = 50.0
if "--umbral" in args:
    i = args.index("--umbral"); um = float(args[i + 1]); del args[i:i + 2]
f = args[0]
d = json.load(open("escenarios_v1.json", encoding="utf-8"))
P = {c["id"]: 100 * c["p_verdadera"] for e in d["escenarios"].values() for c in e["casos"]}
V = {}      # (modelo, caso, red) -> valor del evento
faltan = []
for r in csv.DictReader(open(f, encoding="utf-8")):
    t = r["respuesta"].strip().replace(",", ".")
    if not t: faltan.append((r["modelo"], r["id"])); continue
    v = float(t); v = 100 - v if r["red"] == "W3" else v
    V[(r["modelo"], r["caso"], r["red"])] = v
modelos = sorted({k[0] for k in V}); casos = sorted({k[1] for k in V}); reds = sorted({k[2] for k in V})
sd = lambda x: st.pstdev(x) if len(x) > 1 else 0.0
print(f"{len(V)} respuestas con valor, {len(modelos)} modelos, {len(casos)} casos, redacciones {reds}; sin valor: {len(faltan)}")
print("\n[1] Por modelo (valor del evento tras invertir W3; p_ver = probabilidad verdadera)")
print("modelo       sesgo(v-p)  MAE   rango medio entre redacc.  casos con decision inestable al umbral %g" % um)
for m in modelos:
    err = [V[(m, c, w)] - P[c] for c in casos for w in reds if (m, c, w) in V]
    rg = [max(x) - min(x) for c in casos if len((x := [V[(m, c, w)] for w in reds if (m, c, w) in V])) > 1]
    inst = sum(1 for c in casos if 0 < sum(V[(m, c, w)] >= um for w in reds if (m, c, w) in V) < sum((m, c, w) in V for w in reds))
    print(f"{m:12s} {st.mean(err):+8.1f} {st.mean(abs(e) for e in err):6.1f} {st.mean(rg):14.1f}             {inst}/{len(casos)}")
print("\n[2] Por prompt: dispersion entre modelos")
print("caso   p_ver  red  min  max  rango  SD   modelos >=%g" % um)
filas = []
for c in casos:
    for w in reds:
        x = [V[(m, c, w)] for m in modelos if (m, c, w) in V]
        if x: filas.append((c, w, x))
for c, w, x in filas:
    si = sum(v >= um for v in x)
    print(f"{c:6s} {P[c]:5.1f} {w:4s} {min(x):4.0f} {max(x):4.0f} {max(x)-min(x):5.0f} {sd(x):5.1f}   {si}/{len(x)}{'  <- reparto' if 0 < si < len(x) else ''}")
mix = sum(1 for _, _, x in filas if 0 < sum(v >= um for v in x) < len(x))
print(f"prompts en que los modelos se reparten entre si/no a {um:g}: {mix}/{len(filas)}")
print("\n[3] Descomposicion (desviaciones tipicas, puntos)")
ent_m = [sd([V[(m, c, w)] for m in modelos if (m, c, w) in V]) for c in casos for w in reds]
ent_w = [sd([V[(m, c, w)] for w in reds if (m, c, w) in V]) for m in modelos for c in casos]
print(f"SD entre modelos (mismo caso y redaccion), media: {st.mean(ent_m):.1f}")
print(f"SD entre redacciones (mismo modelo y caso), media: {st.mean(ent_w):.1f}")
print(f"cociente modelos/redacciones: {st.mean(ent_m)/st.mean(ent_w):.2f}")
print("\n[4] Efecto de cada redaccion respecto a W1 (media sobre modelos y casos de V(w) - V(W1); positivo = valor mayor)")
for w in reds:
    if w == "W1": continue
    dif = [V[(m, c, w)] - V[(m, c, "W1")] for m in modelos for c in casos if (m, c, w) in V and (m, c, "W1") in V]
    print(f"{w}: {st.mean(dif):+6.1f}  (SD {sd(dif):.1f}, n={len(dif)})")
