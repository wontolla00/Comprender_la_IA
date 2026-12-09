"""Test de recuperación, parte 2: repite test_recuperacion.py con tres tamaños de trozo (60, 100 y 150 palabras, solape ~15 %)
y mide cuántos trozos supera el límite de cada modelo (max_seq_length), para separar el efecto del truncado del efecto del modelo.
Uso:  python test_recuperacion_2.py [A|B|AB]   (por defecto AB)    STUB=1 -> codificador falso (solo humo)
Reutiliza las funciones de test_recuperacion.py sin modificarlas (se ejecuta solo la parte de definiciones). Datos sintéticos, una ejecución."""
import sys, os, pathlib, json, re, numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
src = (AQUI / "test_recuperacion.py").read_text(encoding="utf-8")
src = src[:src.index("fuentes = sys.argv")]          # solo definiciones
g = {"__name__": "tr", "__file__": str(AQUI / "test_recuperacion.py")}
exec(compile(src, "test_recuperacion.py", "exec"), g)
CONFIGS = [(60, 51), (100, 85), (150, 120)]

def truncados(m, datos, lang):
    tok = getattr(m, "tokenizer", None); msl = getattr(m, "max_seq_length", None)
    if tok is None or msl is None: return None, None
    n = t = 0
    for d in datos["documents"]:
        if lang not in d["text"]: continue
        for (s, e) in g["trozos"](d["text"][lang]):
            n += 1; t += len(tok(d["text"][lang][s:e], truncation=False, add_special_tokens=True)["input_ids"]) > msl
    return 100 * t / max(n, 1), msl

if __name__ == "__main__":
    fuentes = sys.argv[1] if len(sys.argv) > 1 else "AB"
    salida = []
    for nombre in fuentes:
        datos = json.loads((AQUI / f"corpus_{nombre}.json").read_text(encoding="utf-8"))
        for mn, qp, dp in (g["MODELOS"] if not os.environ.get("STUB") else [("stub", "", "")]):
            if os.environ.get("STUB"): m = g["Falso"]()
            else:
                from sentence_transformers import SentenceTransformer
                m = SentenceTransformer(mn)
            g["modelo_nombre"] = mn
            for tam, paso in CONFIGS:
                g["TAM"], g["PASO"] = tam, paso
                tr = {l: truncados(m, datos, l) for l in g["LANGS"]}
                cab = f"##### trozos {tam}/{paso} palabras | {mn.split('/')[-1]} | max_seq_length={tr['en'][1]} | trozos truncados: " + ", ".join(f"{l} {v[0]:.0f}%" if v[0] is not None else f"{l} n/d" for l, v in tr.items())
                print(cab); salida.append(cab)
                for modo in ("comun", "todos"):
                    if modo == "comun":
                        ids = {d["doc_id"] for d in datos["documents"] if all(l in d["text"] for l in g["LANGS"])}
                        dd = {"documents": [d for d in datos["documents"] if d["doc_id"] in ids], "answerable": [q for q in datos["answerable"] if q["doc_id"] in ids], "unanswerable": datos["unanswerable"]}
                    else: dd = datos
                    g["evaluar"](f"{nombre}/{modo}/{tam}", dd, m, qp, dp, salida)
    salida.append("\nLectura: igual que test_recuperacion.py (acierto de trozo = el trozo recuperado contiene el hecho, métrica laxa; IC95 entre corchetes). Aquí lo que importa es comparar tamaños para un mismo modelo e idioma; 'trozos truncados' = % de trozos que el modelo no ve enteros. Datos sintéticos, una ejecución.")
    (AQUI / ("resultados_recuperacion_2_STUB.txt" if os.environ.get("STUB") else "resultados_recuperacion_2.txt")).write_text("\n".join(salida), encoding="utf-8")
