"""Test de chunking, parte 2: truncado del modelo y solape del 10-15 %.
Uso:  python test_chunking_2.py [B]       STUB=1 -> codificador falso (solo humo)
Qué añade respecto a test_chunking.py:
  1) Imprime max_seq_length de cada modelo y el % de trozos que lo superan (el modelo SOLO ve el principio del trozo).
  2) Métrica 'visto': el hecho tiene que estar entero dentro de la parte del trozo que el modelo realmente embebe (no truncada).
  3) Estrategias nuevas: solape 0/10/15/20 % con 150 palabras, y trozos de 75, 100 y 120 palabras con solape ~15 %.
Misma muestra, mismas preguntas y misma métrica estricta que test_chunking.py. Datos sintéticos, una ejecución."""
import json, os, sys, pathlib, numpy as np
from test_chunking import (LANGS, MODELOS, ventana, wilson, auc, Falso, tipo_corte, AQUI)
ESTR = [("V75 (75/64)", ventana(75, 64)), ("V100 (100/85)", ventana(100, 85)), ("V120 (120/102)", ventana(120, 102)),
        ("V150 sin solape (150/150)", ventana(150, 150)), ("V150 solape 10% (150/135)", ventana(150, 135)),
        ("V150 solape 15% (150/128)", ventana(150, 128)), ("V150 solape 20% (150/120) [base]", ventana(150, 120)),
        ("V250 solape 15% (250/212)", ventana(250, 212)), ("V400 solape 15% (400/340)", ventana(400, 340))]

def cobertura(modelo, textos):
    """Para cada texto: nº de caracteres del principio que el modelo ve (None si no hay tokenizador)."""
    tok = getattr(modelo, "tokenizer", None); msl = getattr(modelo, "max_seq_length", None)
    if tok is None or msl is None: return [len(t) for t in textos], None
    out = []
    for t in textos:
        enc = tok(t, return_offsets_mapping=True, truncation=True, max_length=msl, add_special_tokens=True)
        offs = [o for o in enc["offset_mapping"] if o[1] > 0]
        out.append(max(o[1] for o in offs) if offs else 0)
    return out, msl

def evaluar(fuente, modo, datos, lang, modelo, mn, qp, dp, salida):
    docs = {d["doc_id"]: d for d in datos["documents"] if lang in d["text"]}
    preg = [q for q in datos["answerable"] if not q["excluir"] and q["doc_id"] in docs]
    Qa = modelo.encode([qp + q["text"][lang] for q in preg], normalize_embeddings=True)
    spans = {}
    for qi, q in enumerate(preg):
        d = docs[q["doc_id"]]; sp = []; ok = True
        for fid in q["fact_ids"]:
            f = next((x for x in d["facts"] if x["fact_id"] == fid), None)
            p = d["text"][lang].find(f["text"][lang]) if f and lang in f["text"] else -1
            if p < 0: ok = False; break
            sp.append((p, p + len(f["text"][lang])))
        if ok and sp: spans[qi] = sp
    for enom, ef in ESTR:
        items = []
        for d in docs.values():
            for (s, e) in ef(d["text"][lang]): items.append((d["doc_id"], s, e, d["text"][lang][s:e]))
        cob, msl = cobertura(modelo, [dp + it[3] for it in items])
        pref = len(dp)
        visto_fin = [it[1] + max(0, c - pref) for it, c in zip(items, cob)]   # posición (en el documento) hasta donde llega lo embebido
        trunc = np.mean([c < len(dp + it[3]) - 1 for it, c in zip(items, cob)]) * 100
        E = modelo.encode([dp + it[3] for it in items], normalize_embeddings=True)
        D = 1 - Qa @ E.T; orden = np.argsort(D, axis=1)
        n = intv = s1 = s3 = s1v = s3v = 0
        for qi, q in enumerate(preg):
            if qi not in spans: continue
            sp = spans[qi]; top = list(orden[qi, :3])
            est = lambda j: items[j][0] == q["doc_id"] and all(items[j][1] <= s and e <= items[j][2] for s, e in sp)
            vis = lambda j: est(j) and all(e <= visto_fin[j] for s, e in sp)
            n += 1; intv += any(vis(j) for j in range(len(items)) if items[j][0] == q["doc_id"])
            s1 += est(top[0]); s3 += any(est(j) for j in top); s1v += vis(top[0]); s3v += any(vis(j) for j in top)
        f = lambda k: f"{100*k/n:.0f}% [{wilson(k,n)[0]:.0f}-{wilson(k,n)[1]:.0f}]"
        linea = (f"{fuente}/{modo} | {mn.split('/')[-1]} | max_seq_length={msl} | {lang} | {enom} | n={n} trozos={len(items)} truncados={trunc:.0f}% | "
                 f"estricto top1 {f(s1)} top3 {f(s3)} | VISTO (hecho dentro de lo embebido): intactos {f(intv)} top1 {f(s1v)} top3 {f(s3v)}")
        print(linea); salida.append(linea)

if __name__ == "__main__":
    nombre = (sys.argv[1] if len(sys.argv) > 1 else "B")[0]
    datos = json.loads((AQUI / f"corpus_{nombre}.json").read_text(encoding="utf-8"))
    salida = ["fuente/modo | modelo | max_seq_length | idioma | estrategia | n | estricto | visto"]
    for mn, qp, dp in (MODELOS if not os.environ.get("STUB") else [("stub", "", "")]):
        if os.environ.get("STUB"): m = Falso()
        else:
            from sentence_transformers import SentenceTransformer
            m = SentenceTransformer(mn); print(mn, "max_seq_length =", m.max_seq_length)
        ids = {d["doc_id"] for d in datos["documents"] if all(l in d["text"] for l in LANGS)}
        comun = {"documents": [d for d in datos["documents"] if d["doc_id"] in ids], "answerable": [q for q in datos["answerable"] if q["doc_id"] in ids], "unanswerable": datos["unanswerable"]}
        for lang in LANGS: evaluar(nombre, "comun", comun, lang, m, mn, qp, dp, salida)
        evaluar(nombre, "todos-en", datos, "en", m, mn, qp, dp, salida)
    salida.append("\nLectura: 'truncados' = % de trozos más largos que max_seq_length (el modelo no ve su final). 'VISTO' exige además que el hecho esté dentro de lo que el modelo embebió. IC95 entre corchetes. Datos sintéticos, una ejecución.")
    (AQUI / ("resultados_chunking_2_STUB.txt" if os.environ.get("STUB") else "resultados_chunking_2.txt")).write_text("\n".join(salida), encoding="utf-8")
