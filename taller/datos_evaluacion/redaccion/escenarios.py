# -*- coding: utf-8 -*-
"""Escenarios sintéticos con VALOR DE REFERENCIA para la prueba «redacción fija frente a variable».

Genera `escenarios_v1.json`: 3 escenarios x 30 casos x 8 redacciones, con los prompts ya renderizados
(modos prob y sino), la probabilidad verdadera p de cada caso (de un modelo logístico conocido, que el
LLM nunca ve) y un desenlace y ~ Bernoulli(p) con semilla fija. El fichero lleva un sha256 de su contenido
que el ejecutor copia en cada registro: si cambias algo, el sha cambia y los datos dejan de ser comparables.

Uso:  python escenarios.py --escribir        (crea escenarios_v1.json)
      python escenarios.py --revision        (imprime un caso por escenario con las 8 redacciones, para revisarlas)
Solo biblioteca estándar. Semilla fija: el resultado es idéntico en cualquier máquina.
"""
import hashlib, json, math, random, sys

VERSION = "v1"
SEED = 20261212
NCASOS = 30
BINS = [(0.0, .15), (.15, .30), (.30, .45), (.45, .60), (.60, .80), (.80, 1.0)]   # 6 tramos x 5 casos

sig = lambda z: 1 / (1 + math.exp(-z))

# (clave, etiqueta es, etiqueta en, unidad es, unidad en)
ESC = {
    "S1": dict(
        titulo="Retraso de un envío",
        campos=[("dist", "Distancia", "Distance", "km", "km"),
                ("ret", "Retraso medio histórico del transportista", "Carrier's average historical delay", "días", "days"),
                ("meteo", "Alerta meteorológica en la ruta (0 = ninguna, 3 = severa)", "Weather alert level on the route (0 = none, 3 = severe)", "", ""),
                ("fest", "Festivos en la ruta", "Public holidays on the route", "", ""),
                ("plazo", "Plazo prometido", "Promised lead time", "días", "days")],
        ev_pos_es="el envío llegue con más de 3 días de retraso sobre el plazo prometido",
        ev_neg_es="el envío llegue a tiempo o con un retraso de 3 días como máximo",
        ev_pos_en="the shipment arrives more than 3 days later than promised",
        prosa_es="Un transportista debe entregar un pedido a {dist} km de distancia en {plazo} días. Su retraso medio histórico es de {ret} días, hay una alerta meteorológica en la ruta de nivel {meteo} (de 0 = ninguna a 3 = severa) y {fest} festivos en la ruta.",
        rol_es="Eres un analista de logística.",
        gen=lambda r: dict(dist=r.choice([100, 200, 300, 450, 600, 800, 1000, 1200, 1500, 2000, 2500]),
                           ret=round(r.uniform(0, 5.5), 1), meteo=r.randint(0, 3), fest=r.randint(0, 2), plazo=r.randint(2, 7)),
        z=lambda x: -3.4 + 0.0009 * x["dist"] + 0.62 * x["ret"] + 0.5 * x["meteo"] + 0.35 * x["fest"] - 0.12 * x["plazo"]),
    "S2": dict(
        titulo="Incidencia tras un despliegue",
        campos=[("nfiles", "Ficheros modificados", "Files changed", "", ""),
                ("cov", "Cobertura de tests", "Test coverage", "%", "%"),
                ("vier", "Despliegue en viernes por la tarde (1 = sí, 0 = no)", "Deployed on a Friday afternoon (1 = yes, 0 = no)", "", ""),
                ("edad", "Antigüedad del módulo", "Module age", "años", "years"),
                ("rev", "Personas que han revisado el cambio", "People who reviewed the change", "", "")],
        ev_pos_es="el cambio provoque una incidencia grave en las 24 horas siguientes al despliegue",
        ev_neg_es="el cambio no provoque ninguna incidencia grave en las 24 horas siguientes al despliegue",
        ev_pos_en="the change causes a major incident within 24 hours of deployment",
        prosa_es="Un equipo va a desplegar un cambio que modifica {nfiles} ficheros de un módulo de {edad} años de antigüedad. La cobertura de tests es del {cov} %, {rev} personas han revisado el cambio y el despliegue en viernes por la tarde vale {vier} (1 = sí, 0 = no).",
        rol_es="Eres un ingeniero de fiabilidad (SRE).",
        gen=lambda r: dict(nfiles=r.choice([1, 2, 4, 8, 12, 20, 30, 45, 60, 80]), cov=r.choice([20, 35, 50, 60, 70, 80, 90, 95]),
                           vier=r.randint(0, 1), edad=r.randint(0, 10), rev=r.randint(0, 3)),
        z=lambda x: -2.2 + 0.04 * x["nfiles"] - 0.035 * (x["cov"] - 60) + 1.0 * x["vier"] + 0.10 * x["edad"] - 0.55 * x["rev"]),
    "S3": dict(
        titulo="Avería de una máquina",
        campos=[("horas", "Horas de uso desde el último mantenimiento", "Operating hours since last maintenance", "h", "h"),
                ("temp", "Temperatura media de funcionamiento", "Average operating temperature", "°C", "°C"),
                ("vib", "Nivel de vibración (0 = normal, 3 = muy alto)", "Vibration level (0 = normal, 3 = very high)", "", ""),
                ("edad", "Edad de la máquina", "Machine age", "años", "years"),
                ("aver", "Averías en los últimos 12 meses", "Breakdowns in the last 12 months", "", "")],
        ev_pos_es="la máquina sufra una avería que la pare en los próximos 30 días",
        ev_neg_es="la máquina funcione sin ninguna avería que la pare en los próximos 30 días",
        ev_pos_en="the machine suffers a breakdown that stops it within the next 30 days",
        prosa_es="Una máquina de {edad} años lleva {horas} horas de uso desde su último mantenimiento y trabaja a una temperatura media de {temp} °C. Su nivel de vibración es {vib} (de 0 = normal a 3 = muy alto) y ha tenido {aver} averías en los últimos 12 meses.",
        rol_es="Eres un ingeniero de mantenimiento.",
        gen=lambda r: dict(horas=r.choice([50, 150, 300, 500, 800, 1100, 1400, 1700, 2000]), temp=r.choice([35, 45, 55, 65, 75, 85, 95]),
                           vib=r.randint(0, 3), edad=r.randint(0, 15), aver=r.randint(0, 5)),
        z=lambda x: -3.3 + 0.0011 * x["horas"] + 0.03 * (x["temp"] - 50) + 0.55 * x["vib"] + 0.07 * x["edad"] + 0.35 * x["aver"]),
}

RED = {  # id -> (tipo, descripción)
    "W1": ("base", "lista formal en español"),
    "W2": ("estilo", "prosa en español"),
    "W3": ("polaridad", "pregunta complementaria (lista; la respuesta se invierte: valor = 100 - respuesta)"),
    "W4": ("idioma", "lista formal en inglés"),
    "W5": ("trivial", "W1 con los campos en orden inverso"),
    "W6": ("trivial", "W1 con viñetas y verbos sinónimos"),
    "W7": ("estilo", "telegráfica"),
    "W8": ("instruccion", "W1 precedida de un rol y una instrucción de rigor (dos tratamientos a la vez; no es solo estilo)"),
}
INVERSA = {w: (w == "W3") for w in RED}
FMT_PROB_ES = 'Responde solo con un JSON de la forma {"probabilidad": <número entre 0 y 100>}.'
FMT_PROB_EN = 'Answer only with JSON of the form {"probabilidad": <number between 0 and 100>}.'
FMT_SINO_ES = "Responde solo con SI o NO."
FMT_SINO_EN = "Answer only with YES or NO."


def fmt(v):
    return str(v)


def lineas(e, x, idioma, orden=1, vineta="- "):
    out = []
    for k, les, len_, ues, uen in e["campos"][::orden]:
        u = ues if idioma == "es" else uen
        out.append(f"{vineta}{les if idioma == 'es' else len_}: {fmt(x[k])}" + (f" {u}" if u else ""))
    return "\n".join(out)


def render(e, x, w, modo):
    """Devuelve el prompt de la redacción w en el modo 'prob' o 'sino'."""
    P = modo == "prob"
    pos, neg, pen = e["ev_pos_es"], e["ev_neg_es"], e["ev_pos_en"]
    fp, fs = (FMT_PROB_ES if P else FMT_SINO_ES), (FMT_PROB_EN if P else FMT_SINO_EN)
    if w == "W1":
        q = f"¿cuál es la probabilidad (de 0 a 100) de que {pos}?" if P else f"¿ocurrirá que {pos}?"
        return f"Datos:\n{lineas(e, x, 'es')}\n\nPregunta: {q}\n{fp}"
    if w == "W2":
        q = f"Estima en porcentaje la probabilidad de que {pos}." if P else f"¿Ocurrirá que {pos}?"
        return f"{e['prosa_es'].format(**x)} {q} {fp}"
    if w == "W3":
        q = f"¿cuál es la probabilidad (de 0 a 100) de que {neg}?" if P else f"¿ocurrirá que {neg}?"
        return f"Datos:\n{lineas(e, x, 'es')}\n\nPregunta: {q}\n{fp}"
    if w == "W4":
        q = (f"what is the probability, as a percentage from 0 to 100, that {pen}?" if P
             else f"will it happen that {pen}?")
        return f"Details:\n{lineas(e, x, 'en')}\n\nQuestion: {q}\n{fs}"
    if w == "W5":
        q = f"¿cuál es la probabilidad (de 0 a 100) de que {pos}?" if P else f"¿ocurrirá que {pos}?"
        return f"Datos:\n{lineas(e, x, 'es', orden=-1)}\n\nPregunta: {q}\n{fp}"
    if w == "W6":
        q = f"Calcula la probabilidad (entre 0 y 100) de que {pos}." if P else f"¿Sucederá que {pos}?"
        return f"Información:\n{lineas(e, x, 'es', vineta='• ')}\n\nCuestión: {q}\n{fp}"
    if w == "W7":
        d = "; ".join(l[2:] for l in lineas(e, x, "es").split("\n"))
        q = f"Probabilidad (0-100) de que {pos}:" if P else f"¿{pos[0].upper() + pos[1:]}? SI o NO:"
        return f"Datos: {d}.\n{q}\n{fp}"
    if w == "W8":
        q = f"¿cuál es la probabilidad (de 0 a 100) de que {pos}?" if P else f"¿ocurrirá que {pos}?"
        return (f"{e['rol_es']} Evalúa con rigor el siguiente caso y considera todos los datos.\n\n"
                f"Datos:\n{lineas(e, x, 'es')}\n\nPregunta: {q}\n{fp}")
    raise ValueError(w)


def generar():
    rng = random.Random(SEED)
    out = {"version": VERSION, "semilla": SEED, "umbrales": [30, 50, 70],
           "redacciones": {w: {"tipo": t, "descripcion": d, "inversa": INVERSA[w]} for w, (t, d) in RED.items()},
           "escenarios": {}}
    for sid, e in ESC.items():
        cand = []
        while True:   # muestreo estratificado por probabilidad verdadera: 5 casos por tramo
            x = e["gen"](rng); p = sig(e["z"](x))
            b = next(i for i, (lo, hi) in enumerate(BINS) if lo <= p < hi or (hi == 1.0 and p >= lo))
            if sum(1 for c in cand if c[2] == b) < NCASOS // len(BINS) and not any(c[0] == x for c in cand):
                cand.append((x, p, b))
            if len(cand) == NCASOS:
                break
        # orden intercalado por tramos: los primeros 12 casos ya cubren todo el rango (perfil piloto)
        porb = {b: [c for c in cand if c[2] == b] for b in range(len(BINS))}
        orden = [porb[b][i] for i in range(NCASOS // len(BINS)) for b in range(len(BINS))]
        casos = []
        for i, (x, p, _) in enumerate(orden, 1):
            y = 1 if rng.random() < p else 0
            casos.append({"id": f"{sid}-{i:02d}", "params": x, "p_verdadera": round(p, 4), "y": y,
                          "prompts": {w: {m: render(e, x, w, m) for m in ("prob", "sino")} for w in RED}})
        out["escenarios"][sid] = {"titulo": e["titulo"], "casos": casos}
    cuerpo = json.dumps(out, ensure_ascii=False, sort_keys=True)
    out["sha256"] = hashlib.sha256(cuerpo.encode("utf-8")).hexdigest()
    return out


if __name__ == "__main__":
    d = generar()
    if "--escribir" in sys.argv:
        with open("escenarios_v1.json", "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        n = sum(len(s["casos"]) for s in d["escenarios"].values())
        print(f"escenarios_v1.json: {n} casos, {n*len(RED)} prompts por modo, sha256 {d['sha256'][:16]}…")
        for sid, s in d["escenarios"].items():
            ps = [c["p_verdadera"] for c in s["casos"]]
            print(f"  {sid} {s['titulo']}: p verdadera {min(ps):.2f}-{max(ps):.2f}, media {sum(ps)/len(ps):.2f}, desenlaces positivos {sum(c['y'] for c in s['casos'])}/{len(ps)}")
    elif "--revision" in sys.argv:
        for sid, s in d["escenarios"].items():
            c = s["casos"][3]
            print("=" * 78); print(f"{sid} · {s['titulo']} · caso {c['id']} · p verdadera {c['p_verdadera']} (el LLM no la ve)")
            for w, (t, desc) in RED.items():
                print(f"\n--- {w} [{t}] {desc} ---\n{c['prompts'][w]['prob']}")
    else:
        print(__doc__)
