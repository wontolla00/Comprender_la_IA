"""Fase 2: regla de calculo fija por escenario (misma para todos los modelos y redacciones).
La regla es una tabla de puntos + una tabla de conversion de puntos a probabilidad. Sin exponenciales: el
resultado es exacto y calculable a mano. La respuesta correcta es unica (para W3, 100 - P).
Uso: python fase2_reglas.py            -> distribucion de resultados de la regla en los 90 casos
     python fase2_reglas.py --chat     -> prompts_chat_fase2.md, respuestas_fase2_plantilla.csv, soluciones_fase2.csv (72 prompts)
Importable: from fase2_reglas import puntos, prob_regla, prompt_fase2"""
import json, sys, csv, random
import escenarios as E

# --- tablas de puntos: lista de (limite_superior_exclusivo, puntos); el ultimo tramo no tiene limite ---
TABLAS = {
 "S1": {"dist":  [(500, 0), (1200, 1), (None, 2)],
        "ret":   [(1.5, 0), (3.0, 2), (4.5, 4), (None, 6)],
        "meteo": "x2", "fest": "x1",
        "plazo": [(4, 0), (6, -1), (None, -2)]},          # <=3: 0 ; 4-5: -1 ; >=6: -2
 "S2": {"nfiles": [(6, 0), (21, 1), (51, 3), (None, 5)],
        "cov":    [(40, 4), (60, 3), (80, 1), (None, 0)],
        "vier":   "x3",
        "edad":   [(4, 0), (7, 1), (None, 2)],
        "rev":    "3-x"},
 "S3": {"horas": [(500, 0), (1100, 1), (1700, 3), (None, 5)],
        "temp":  [(55, 0), (75, 1), (None, 3)],
        "vib":   "x2",
        "edad":  [(6, 0), (11, 1), (None, 2)],
        "aver":  "x1"},
}
CONV = [(2, 5), (4, 12), (6, 25), (8, 40), (10, 55), (12, 70), (14, 82), (None, 92)]   # puntos totales -> % del evento

def _pts(regla, v):
    if regla == "x1": return v
    if regla == "x2": return 2 * v
    if regla == "x3": return 3 * v
    if regla == "3-x": return 3 - v
    for lim, p in regla:
        if lim is None or v < lim: return p

def puntos(esc, params):
    return sum(_pts(r, params[k]) for k, r in TABLAS[esc].items())

def prob_regla(esc, params):
    s = puntos(esc, params)
    for lim, p in CONV:
        if lim is None or s < lim: return p

# --- texto de la regla (es / en) ---
def _rango(tab, unidad, en=False):
    out, lo = [], None
    for lim, p in tab:
        if lo is None: txt = (f"less than {lim}" if en else f"menos de {lim}") + unidad
        elif lim is None: txt = (f"{lo} or more" if en else f"{lo} o más") + unidad
        else: txt = (f"{lo} to {lim-1}" if en else f"de {lo} a {lim-1}") + unidad
        out.append(f"{txt} = {p}"); lo = lim
    return "; ".join(out)

def _rango_f(tab, unidad, en=False):   # para umbrales decimales (retraso medio)
    out, lo = [], None
    for lim, p in tab:
        if lo is None: txt = (f"less than {lim}" if en else f"menos de {lim}") + unidad
        elif lim is None: txt = (f"{lo} or more" if en else f"{lo} o más") + unidad
        else: txt = (f"{lo} to under {lim}" if en else f"de {lo} a menos de {lim}") + unidad
        out.append(f"{txt} = {p}"); lo = lim
    return "; ".join(out)

def texto_regla(esc, en=False):
    T = TABLAS[esc]; pos = E.ESC[esc]["ev_pos_en" if en else "ev_pos_es"]
    if esc == "S1":
        L = [(_rango(T["dist"], " km", en), "Distance" if en else "Distancia"),
             (_rango_f(T["ret"], " days" if en else " días", en), "Average historical delay" if en else "Retraso medio histórico"),
             ("2 points per alert level (0 to 3)" if en else "2 puntos por cada nivel de alerta (0 a 3)", "Weather alert" if en else "Alerta meteorológica"),
             ("1 point per holiday" if en else "1 punto por cada festivo", "Holidays" if en else "Festivos"),
             ("3 days or fewer = 0; 4 to 5 days = -1; 6 days or more = -2" if en else "3 días o menos = 0; 4 a 5 días = -1; 6 días o más = -2", "Promised lead time" if en else "Plazo prometido")]
    elif esc == "S2":
        L = [(_rango(T["nfiles"], "", en), "Files changed" if en else "Ficheros modificados"),
             ("below 40% = 4; 40 to 59% = 3; 60 to 79% = 1; 80% or more = 0" if en else "menos de 40 % = 4; de 40 a 59 % = 3; de 60 a 79 % = 1; 80 % o más = 0", "Test coverage" if en else "Cobertura de tests"),
             ("3 points if deployed on Friday afternoon (1), 0 otherwise" if en else "3 puntos si se despliega en viernes por la tarde (1), 0 si no", "Friday deployment" if en else "Despliegue en viernes"),
             (_rango(T["edad"], " years" if en else " años", en), "Module age" if en else "Antigüedad del módulo"),
             ("3 minus the number of reviewers (0 to 3)" if en else "3 menos el número de revisores (0 a 3)", "Reviewers" if en else "Revisores")]
    else:
        L = [(_rango(T["horas"], " h", en), "Hours since last maintenance" if en else "Horas desde el último mantenimiento"),
             (_rango(T["temp"], " °C", en), "Average temperature" if en else "Temperatura media"),
             ("2 points per vibration level (0 to 3)" if en else "2 puntos por cada nivel de vibración (0 a 3)", "Vibration" if en else "Vibración"),
             (_rango(T["edad"], " years" if en else " años", en), "Machine age" if en else "Edad de la máquina"),
             ("1 point per breakdown" if en else "1 punto por cada avería", "Breakdowns in 12 months" if en else "Averías en 12 meses")]
    conv = "; ".join((f"total {lo}+ = {p}" if lim is None else f"total below {lim} = {p}") if en else
                     (f"total de {lo} o más = {p}" if lim is None else f"total menor que {lim} = {p}")
                     for (lim, p), lo in zip(CONV, [None] + [c[0] for c in CONV[:-1]]))
    if en:
        return ("Calculation rule (apply it exactly, do not modify it):\n"
                "1. Add the points of each item using these tables (0 or negative points allowed):\n" +
                "\n".join(f"- {n}: {t}" for t, n in L) +
                f"\n2. Convert the total score into the probability (%) of the event \"{pos}\":\n- {conv}\n"
                "The rule gives the probability of that event. Answer the question below by applying this rule.\n\n")
    return ("Regla de cálculo (aplícala exactamente, sin modificarla):\n"
            "1. Suma los puntos de cada dato con estas tablas (se admiten 0 o puntos negativos):\n" +
            "\n".join(f"- {n}: {t}" for t, n in L) +
            f"\n2. Convierte la puntuación total en la probabilidad (%) del evento «{pos}»:\n- {conv}\n"
            "La regla da la probabilidad de ese evento. Responde a la pregunta de abajo aplicando esta regla.\n\n")

def prompt_fase2(esc, caso, w, modo="prob"):
    return texto_regla(esc, en=(w == "W4")) + caso["prompts"][w][modo]

def respuesta_correcta(esc, caso, w):
    p = prob_regla(esc, caso["params"])
    return 100 - p if w == "W3" else p

if __name__ == "__main__":
    d = json.load(open("escenarios_v1.json", encoding="utf-8"))
    if "--chat" not in sys.argv:
        from collections import Counter
        for s, e in d["escenarios"].items():
            c = Counter(prob_regla(s, x["params"]) for x in e["casos"])
            pts = [puntos(s, x["params"]) for x in e["casos"]]
            print(s, "puntos", min(pts), "-", max(pts), "| P:", dict(sorted(c.items())))
        sys.exit()
    sel = []
    META = {"S1": dict(dist=300, ret=4.1, meteo=1, fest=2, plazo=3), "S2": dict(nfiles=80, cov=70, vier=1, edad=4, rev=3), "S3": dict(horas=1400, temp=45, vib=2, edad=10, aver=0)}
    for s, e in d["escenarios"].items():     # mismos 9 casos que prompts_chat.py
        cs = e["casos"]; pick = [c for c in cs if all(c["params"].get(k) == v for k, v in META[s].items())][:1]
        for obj in (0.30, 0.75):
            pick.append(min([c for c in cs if c not in pick], key=lambda c: abs(c["p_verdadera"] - obj)))
        sel += [(s, c) for c in pick]
    items = [(s, c, w) for s, c in sel for w in d["redacciones"]]
    random.Random(20261213).shuffle(items)
    L = ["# Fase 2 · prueba manual en chats con regla de cálculo fija (72 prompts)\n",
         f"Escenarios sha256 `{d['sha256'][:16]}` · reglas en `fase2_reglas.py` · orden aleatorio fijo (semilla 20261213)\n",
         "Protocolo idéntico al de `prompts_chat.md` (una conversación nueva por prompt, sin memoria, una sola respuesta, solo el número). "
         "**Anota además si el servicio ejecutó código o usó una calculadora/herramienta** (columna `nota`). Las soluciones están en `soluciones_fase2.csv`: no las abras antes de terminar.\n", "---\n"]
    rows, sol = [], []
    for n, (s, c, w) in enumerate(items, 1):
        pid = f"{c['id']}-{w}"
        L += [f"### {n:02d} · {pid}\n", "```", prompt_fase2(s, c, w), "```\n"]
        rows.append(dict(n=n, id=pid, escenario=s, caso=c["id"], red=w, modelo="", fecha_hora="", respuesta="", nota=""))
        sol.append(dict(n=n, id=pid, puntos=puntos(s, c["params"]), prob_evento=prob_regla(s, c["params"]), respuesta_correcta=respuesta_correcta(s, c, w)))
    open("prompts_chat_fase2.md", "w", encoding="utf-8").write("\n".join(L))
    for nom, rs in (("respuestas_fase2_plantilla.csv", rows), ("soluciones_fase2.csv", sol)):
        with open(nom, "w", encoding="utf-8", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(rs[0])); wr.writeheader(); wr.writerows(rs)
    print(len(items), "prompts escritos")
