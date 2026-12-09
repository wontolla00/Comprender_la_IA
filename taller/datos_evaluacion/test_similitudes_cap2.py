"""Similitud coseno real entre los pares de texto del Cap. 2 (§2.3 y §2.6), con varios modelos de embeddings.
Uso:  python test_similitudes_cap2.py        STUB=1 -> codificador falso (solo humo)
Mide lo que el manual afirma sin fuente: la tabla de similitudes típicas de §2.3 y los casos de negación / inversión lógica de §2.3 y §2.6.
Cada modelo se usa como corresponde (e5: prefijo 'query: ' en los dos textos, que es lo recomendado para tareas simétricas). Datos: frases cortas escritas por Claude; una sola ejecución;
las similitudes dependen del modelo, del idioma y de la redacción: sirven de ejemplo, no de valor típico universal."""
import os, re, pathlib, numpy as np
AQUI = pathlib.Path(__file__).resolve().parent
MODELOS = [("all-MiniLM-L6-v2", ""), ("paraphrase-multilingual-MiniLM-L12-v2", ""), ("intfloat/multilingual-e5-small", "query: ")]
PARES = [  # (grupo, texto A, texto B, qué afirma el manual)
 ("tabla §2.3", "el sistema falla bajo carga", "la plataforma cae con mucho tráfico", "0,88–0,94 (mismo concepto, distinto vocabulario)"),
 ("tabla §2.3", "factura de proveedor", "invoice from supplier", "0,85–0,92 (mismo concepto, distinto idioma)"),
 ("tabla §2.3", "análisis de rentabilidad", "margen de contribución", "0,70–0,82 (relacionados)"),
 ("tabla §2.3", "política de devoluciones", "protocolo de seguridad", "0,20–0,40 (no relacionados)"),
 ("negación/inversión", "La empresa ganó 10 millones", "La empresa perdió 10 millones", "~0,85 (texto) / 0,91 (simulador)"),
 ("negación/inversión", "el sistema funciona", "el sistema no funciona", "«más parecidos de lo que querrías» (§2.6)"),
 ("negación/inversión", "A implica B", "B implica A", "«embeddings parecidos» (§2.6)"),
 ("negación/inversión", "The company made a profit of 10 million", "The company made a loss of 10 million", "(versión en inglés, comparación)"),
 ("palabras sueltas", "gato", "perro", "simulador: 0,85"),
 ("palabras sueltas", "gato", "avión", "simulador: 0,12"),
 ("palabras sueltas", "feliz", "triste", "simulador: 0,68"),
 ("controles", "el sistema falla bajo carga", "el sistema falla bajo carga", "1,00 (idénticos)"),
 ("controles", "política de devoluciones", "receta de paella valenciana", "(no relacionados, tema muy distinto)"),
]
class Falso:
    def encode(self, t, normalize_embeddings=True, **kw):
        M = np.zeros((len(t), 256))
        for i, x in enumerate(t):
            for w in re.findall(r"\w+", x.lower()): M[i, hash(w) % 256] += 1
        return M / np.maximum(np.linalg.norm(M, axis=1, keepdims=True), 1e-9)
res = {}
for mn, pre in (MODELOS if not os.environ.get("STUB") else [("stub", "")]):
    if os.environ.get("STUB"): m = Falso()
    else:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(mn)
    A = m.encode([pre + p[1] for p in PARES], normalize_embeddings=True); B = m.encode([pre + p[2] for p in PARES], normalize_embeddings=True)
    res[mn.split("/")[-1]] = (A * B).sum(axis=1)
nombres = list(res)
lin = ["grupo | texto A | texto B | " + " | ".join(nombres) + " | lo que dice el manual"]
for i, p in enumerate(PARES): lin.append(f"{p[0]} | {p[1]} | {p[2]} | " + " | ".join(f"{res[n][i]:.2f}" for n in nombres) + f" | {p[3]}")
lin.append("\nLectura: similitud coseno entre embeddings normalizados. Frases escritas por Claude, una ejecución, tres modelos: ejemplos, no valores típicos universales.")
print("\n".join(lin))
(AQUI / ("resultados_similitudes_cap2_STUB.txt" if os.environ.get("STUB") else "resultados_similitudes_cap2.txt")).write_text("\n".join(lin), encoding="utf-8")
