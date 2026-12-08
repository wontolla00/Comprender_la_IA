"""Normaliza y valida los bancos de evaluación generados por LLM (taller/datos_evaluacion/raw/*.json).
Uso:  python prep_corpus.py          -> escribe corpus_A.json, corpus_B.json e informe_validacion.md junto a este script (carpeta datos_evaluacion/)
Reglas (todas visibles en el informe): no se corrige ni se inventa contenido; solo se normaliza el esquema, se resuelven ids duplicados
por solape léxico con sus preguntas, y se MARCAN (no se borran) los elementos dudosos para excluirlos del cómputo principal."""
import json, re, collections, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
RAW = AQUI / "raw"
LANGS = ("en", "es", "fr")
tok = lambda s: set(re.findall(r"[a-z0-9]{4,}", s.lower()))
STOP = tok("what which does must have each their there about under with from this that when where would should could employees company staff within after before")

def objetos(path):
    raw = path.read_text(encoding="utf-8"); dec = json.JSONDecoder(); i = 0; out = []
    while True:
        while i < len(raw) and raw[i] in " \n\r\t,": i += 1
        if i >= len(raw): break
        o, j = dec.raw_decode(raw, i); out.append(o); i = j
    return out

def norm_doc(d):
    t = d.get("text") or d.get("content")
    hechos = []
    for f in d["facts"]:
        ft = f["text"] if "text" in f else {k: f[k] for k in LANGS if k in f}
        hechos.append({"fact_id": f["fact_id"], "text": ft, "literal": {l: (l in t and ft[l] in t[l]) for l in ft}})
    return {"doc_id": d["doc_id"], "length": d["length"], "domain": d["domain"], "near_duplicate_of": d.get("near_duplicate_of"),
            "text": t, "facts": hechos}

def procesar(nombre, fichero):
    informe = [f"## Fuente {nombre} · `{fichero}`"]
    objs = objetos(RAW / fichero)
    versiones = collections.defaultdict(list)
    for n, o in enumerate(objs):
        for d in o.get("documents", []): versiones[d["doc_id"]].append(norm_doc(d))
    preguntas = [q for o in objs for k in ("answerable", "questions") for q in o.get(k, [])]
    sinresp = [u for o in objs for u in o.get("unanswerable", [])]
    # ids duplicados: elegir la versión que mejor encaja con sus preguntas
    docs = {}
    for did, vs in versiones.items():
        if len(vs) == 1: docs[did] = vs[0]; continue
        qq = [q for q in preguntas if q["doc_id"] == did]
        def score(v):
            t = tok(v["text"]["en"]) if "en" in v["text"] else set()
            return sum(len(tok(q["text"]["en"]) & t) / max(1, len(tok(q["text"]["en"]))) for q in qq) / max(1, len(qq))
        pts = [round(score(v), 2) for v in vs]; docs[did] = vs[max(range(len(vs)), key=lambda i: pts[i])]
        informe.append(f"- ID duplicado {did}: {len(vs)} versiones; solape medio con sus preguntas {pts}; elegida la de mayor solape.")
    hechos = {f["fact_id"]: (d, f) for d in docs.values() for f in d["facts"]}
    textos_hechos = [(fid, tok(f["text"].get("en", ""))) for fid, (d, f) in hechos.items()]
    vistos = set(); n_excl = collections.Counter(); outq = []
    for q in preguntas:
        motivos = []
        if q["doc_id"] not in docs: motivos.append("documento_ausente")
        elif any(x not in hechos for x in q["fact_ids"]): motivos.append("hecho_ausente")
        else:
            if any(not all(hechos[x][1]["literal"].values()) for x in q["fact_ids"]): motivos.append("hecho_no_literal")
            t = tok(docs[q["doc_id"]]["text"].get("en", "")); qt = tok(q["text"]["en"])
            if len(qt & t) / max(1, len(qt)) < 0.12: motivos.append("solape_bajo_con_su_documento")
        clave = q["text"]["en"].strip().lower()
        if clave in vistos: motivos.append("repetida")
        vistos.add(clave)
        if not all(q["text"].get(l) for l in LANGS): motivos.append("falta_idioma")
        for m in motivos: n_excl[m] += 1
        outq.append({**q, "excluir": motivos})
    vistos = set(); outu = []; nu = collections.Counter()
    for u in sinresp:
        motivos = []
        clave = u["text"]["en"].strip().lower()
        if clave in vistos: motivos.append("repetida")
        vistos.add(clave)
        if u["group"] == "C2":
            if u.get("related_doc_id") not in docs: motivos.append("doc_relacionado_ausente")
            q = tok(u["text"]["en"]) - STOP
            mejor = max((len(q & ft) / max(1, len(q)) for _, ft in textos_hechos), default=0)
            if mejor >= 0.5: motivos.append("C2_posiblemente_respondible_revisar")
        for m in motivos: nu[m] += 1
        outu.append({**u, "excluir": motivos})
    informe += [f"- Documentos: {len(docs)} · largos: {sum(d['length']=='long' for d in docs.values())} · hechos: {len(hechos)}"
                f" · hechos no literales: {sum(not all(f['literal'].values()) for d in docs.values() for f in d['facts'])}",
                f"- Preguntas con respuesta: {len(outq)} · utilizables: {sum(not q['excluir'] for q in outq)} · exclusiones: {dict(n_excl)}",
                f"- Preguntas sin respuesta: {len(outu)} (C1 {sum(u['group']=='C1' for u in outu)}, C2 {sum(u['group']=='C2' for u in outu)})"
                f" · utilizables: {sum(not u['excluir'] for u in outu)} · exclusiones: {dict(nu)}", ""]
    (AQUI / f"corpus_{nombre}.json").write_text(json.dumps({"fuente": fichero, "documents": list(docs.values()), "answerable": outq, "unanswerable": outu}, ensure_ascii=False, indent=1), encoding="utf-8")
    return informe

lineas = ["# Informe de validación de los bancos de evaluación", "", "Generado por `prep_corpus.py`. No se corrige contenido: se marcan elementos dudosos en el campo `excluir`.", ""]
lineas += procesar("B", "B_met_bruto.json") + procesar("A", "A_cha_bruto.json")
(AQUI / "informe_validacion.md").write_text("\n".join(lineas), encoding="utf-8")
print("\n".join(lineas))
