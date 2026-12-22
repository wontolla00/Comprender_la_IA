# -*- coding: utf-8 -*-
"""H4 (exploratoria): en qué paso fallan las respuestas con cálculo a la vista (condición C). Solo biblioteca estándar.
Uso: python clasifica_fallos.py            (lee resultados_regla*.jsonl sin el piloto, en su misma carpeta)
Primer paso erróneo de cada fallo: sin JSON final; sin suma localizable; puntos de un dato; suma; conversión a probabilidad.
La suma es la última expresión «a + b + ... = N» escrita (sin paréntesis ni rótulos); sus 5 sumandos se comparan, en orden,
con los puntos correctos de cada dato. Clasificación automática: comprobar una muestra a mano."""
import glob, json, os, re, sys, collections
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
os.chdir(AQUI)
import fase2_reglas as F

NOMBRES = {"S1": ["distancia", "retraso", "alerta", "festivos", "plazo"],
           "S2": ["ficheros", "cobertura", "viernes", "antigüedad", "revisores"],
           "S3": ["horas", "temperatura", "vibración", "edad", "averías"]}
ESC = json.load(open("escenarios_v1.json", encoding="utf-8"))["escenarios"]
CASOS = {c["id"]: c for e in ESC.values() for c in e["casos"]}


def limpia(t):
    t = t.replace("−", "-").replace("**", "").replace("\\[", " ").replace("\\]", " ")
    t = re.sub(r"\\text\s*\{[^}]*\}", " ", t)
    t = re.sub(r"\((-\s*\d+)\)", r"\1", t)                       # (-1) -> -1
    t = re.sub(r"\([^()\n]*\)", " ", t)                          # rótulos entre paréntesis
    return t


SUMA = re.compile(r"(-?\d+(?:\s*puntos?)?(?:[ \t]*[+\-][ \t]*-?\d+(?:[ \t]*puntos?)?){2,})[ \t]*=[ \t]*(-?\d+)")


def busca_suma(texto):
    ms = SUMA.findall(limpia(texto))
    if not ms:
        return None, None
    expr, total = ms[-1]
    expr = re.sub(r"puntos?", "", expr)
    terms = []
    for op, num in re.findall(r"([+\-]?)\s*(-?\d+)", expr):
        v = int(num)
        terms.append(-v if op == "-" else v)
    return terms, int(total)


def clasifica(r):
    caso = CASOS[r["caso"]]
    ok = [F._pts(rg, caso["params"][k]) for k, rg in F.TABLAS[r["escenario"]].items()]
    terms, total = busca_suma(r.get("respuesta") or "")
    d = dict(terms=terms, total=total, correctos=ok, datos_mal=[], conv_mal=None)
    if total is not None and r["valor"] is not None:
        d["conv_mal"] = r["valor"] != next(p for lim, p in F.CONV if lim is None or total < lim)
    if r["valor"] is None:
        d["paso"] = "sin JSON final"
    elif total is None or len(terms) != 5:
        d["paso"] = "no clasificable"
    elif terms != ok:
        d["paso"] = "puntos de un dato"
        d["datos_mal"] = [NOMBRES[r["escenario"]][i] for i in range(5) if terms[i] != ok[i]]
    elif total != sum(terms):
        d["paso"] = "suma"
    elif d["conv_mal"]:
        d["paso"] = "conversión a probabilidad"
    else:
        d["paso"] = "no clasificable"
    return d


def carga():
    return [json.loads(l) for f in sorted(glob.glob("resultados_regla*.jsonl")) if "piloto" not in f
            for l in open(f, encoding="utf-8") if l.strip()]


def main():
    C = [r for r in carga() if r["cond"] == "C"]
    orden = ["puntos de un dato", "suma", "conversión a probabilidad", "sin JSON final", "no clasificable"]
    for m in sorted({r["modelo"] for r in C}):
        X = [r for r in C if r["modelo"] == m]
        fallos = [(r, clasifica(r)) for r in X if r["valor"] != r["correcta"]]
        print(f"\n== {m}: {len(fallos)} fallos de {len(X)} respuestas con cálculo")
        c = collections.Counter(d["paso"] for _, d in fallos)
        for p in orden:
            print(f"   {p:28s} {c[p]:4d}  ({100*c[p]/len(fallos):4.1f} %)")
        dm = collections.Counter(n for _, d in fallos for n in d["datos_mal"])
        print("   datos mal puntuados:", dict(dm.most_common()))
        cv = [(r, d) for r, d in fallos if d["paso"] == "conversión a probabilidad"]
        print(f"   conversión: total en límite de tramo {sum(d['total'] in (2,4,6,8,10,12,14) for _, d in cv)}/{len(cv)}")
        todas = [clasifica(r) for r in X]
        con = [d for d in todas if d["conv_mal"] is not None]
        lim = [d for d in con if d["total"] in (2, 4, 6, 8, 10, 12, 14)]
        nol = [d for d in con if d["total"] not in (2, 4, 6, 8, 10, 12, 14)]
        print(f"   (todas las respuestas con suma y valor) conversión errónea del total escrito: en límite {sum(d['conv_mal'] for d in lim)}/{len(lim)}, "
              f"fuera de límite {sum(d['conv_mal'] for d in nol)}/{len(nol)}")


if __name__ == "__main__":
    main()
