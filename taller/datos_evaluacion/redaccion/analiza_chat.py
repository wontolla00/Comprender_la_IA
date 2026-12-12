"""Analiza el CSV de respuestas manuales. Uso: python analiza_chat.py respuesta_chat.csv [--umbral 50]
Aplica la inversion de W3 (valor = 100 - respuesta). Informa por modelo y caso: rango entre redacciones,
decisiones por umbral, y error frente a la probabilidad verdadera."""
import csv, json, sys, statistics as st
from collections import defaultdict
f = sys.argv[1]; um = float(sys.argv[sys.argv.index("--umbral") + 1]) if "--umbral" in sys.argv else 50
d = json.load(open("escenarios_v1.json", encoding="utf-8"))
P = {c["id"]: c["p_verdadera"] for e in d["escenarios"].values() for c in e["casos"]}
G = defaultdict(lambda: defaultdict(dict)); falta = defaultdict(int)
for r in csv.DictReader(open(f, encoding="utf-8")):
    m = r["modelo"] or "(sin modelo)"
    if r["respuesta"].strip() == "": falta[m] += 1; continue
    v = float(r["respuesta"].replace(",", "."));
    if r["red"] == "W3": v = 100 - v
    G[m][r["caso"]][r["red"]] = v
for m, cs in G.items():
    print(f"\n== {m}  (sin valor: {falta[m]})")
    print("caso    p_ver  min  max  rango  decisiones>=%g (redacciones que dicen SI / total)  |v-p|medio" % um)
    rs = []
    for k in sorted(cs):
        v = cs[k]; xs = list(v.values()); n = len(xs)
        si = sum(x >= um for x in xs); rs.append(max(xs) - min(xs))
        err = st.mean(abs(x - 100 * P[k]) for x in xs)
        print(f"{k:7s} {P[k]*100:5.1f} {min(xs):4.0f} {max(xs):4.0f} {max(xs)-min(xs):5.0f}   {si}/{n}{'  <- DECISION INESTABLE' if 0 < si < n else ''}   {err:5.1f}")
    print(f"rango medio entre redacciones: {st.mean(rs):.1f} puntos")
