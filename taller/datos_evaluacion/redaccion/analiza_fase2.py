"""Analiza las respuestas de la fase 2 (regla fija). Uso:
  python analiza_fase2.py respuesta_fase2_<modelo>.csv [soluciones_fase2.csv] [--fase1 respuesta_chat_<modelo>.csv]
Informa por modelo: aciertos exactos, error medio, error por redaccion, y rango entre redacciones por caso.
Con --fase1 compara con la misma persona/modelo sin regla (rango entre redacciones y error frente a la regla)."""
import csv, sys, statistics as st
from collections import defaultdict
a = [x for x in sys.argv[1:] if not x.startswith("--")]
f1 = sys.argv[sys.argv.index("--fase1") + 1] if "--fase1" in sys.argv else None
if f1 and f1 in a: a.remove(f1)
resp, solf = a[0], (a[1] if len(a) > 1 else "soluciones_fase2.csv")
S = {r["id"]: r for r in csv.DictReader(open(solf, encoding="utf-8"))}

def leer(fn):
    out = defaultdict(list)
    for r in csv.DictReader(open(fn, encoding="utf-8")):
        out[r["modelo"] or "(sin modelo)"].append(r)
    return out

def valor(r):   # valor del evento (W3 invertido)
    v = float(r["respuesta"].replace(",", ".")); return 100 - v if r["red"] == "W3" else v

for m, rs in leer(resp).items():
    ok = [r for r in rs if r["respuesta"].strip() != ""]
    print(f"\n== {m}: {len(ok)}/{len(rs)} respuestas con valor")
    ex = [(r, float(r["respuesta"].replace(",", ".")), float(S[r["id"]]["respuesta_correcta"])) for r in ok]
    print(f"aciertos exactos: {sum(a == b for _, a, b in ex)}/{len(ex)}   error absoluto medio: {st.mean(abs(a-b) for _, a, b in ex):.1f} puntos")
    por = defaultdict(list)
    for r, a_, b in ex: por[r["red"]].append(abs(a_ - b))
    print("error medio por redaccion:", "  ".join(f"{w}={st.mean(v):.1f}" for w, v in sorted(por.items())))
    caso = defaultdict(list)
    for r in ok: caso[r["caso"]].append(valor(r))
    rg = [max(v) - min(v) for v in caso.values() if len(v) > 1]
    if rg: print(f"rango medio entre redacciones (mismo caso): {st.mean(rg):.1f} puntos   max {max(rg):.0f}")
    fallos = [(r["id"], r["respuesta"], S[r["id"]]["respuesta_correcta"]) for r, a_, b in ex if a_ != b]
    if fallos: print("fallos (id, dado, correcto):", fallos[:12], "..." if len(fallos) > 12 else "")
    if f1:
        g = leer(f1).get(m)
        if g:
            c1 = defaultdict(list)
            for r in g:
                if r["respuesta"].strip(): c1[r["caso"]].append(valor(r))
            r1 = [max(v) - min(v) for v in c1.values() if len(v) > 1]
            e1 = [abs(valor(r) - float(S[r["id"]]["prob_evento"])) for r in g if r["respuesta"].strip() and r["id"] in S]
            print(f"  sin regla (fase 1): rango medio {st.mean(r1):.1f}; |valor - regla| medio {st.mean(e1):.1f}  -> parte del rango atribuible a la ausencia de regla: {st.mean(r1) - st.mean(rg):+.1f}")
