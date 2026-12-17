"""Reproduce las tres similitudes coseno de §8.8 (caché semántica, umbral 0.92).

Uso (en el entorno de HyperRAG, con red a Hugging Face):
    pip install sentence-transformers
    python reproducir_similitudes_cache_semantica.py

Valores publicados en el manual (medidos en v77, ver Registro_manual_v76_a_v77.md):
    0.928 / 0.966 / 0.992
Si salen otros, actualiza §8.8 y anota la diferencia en taller/ (versiones de
sentence-transformers y de torch incluidas).
"""
import sentence_transformers as st
from sentence_transformers import SentenceTransformer, util

PARES = [
    ("Is the API rate limited?", "Is the API not rate limited?"),
    ("hay límite de peticiones", "no hay límite de peticiones"),
    ("How do I reset my password?", "How can I reset my password?"),
]
m = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
print("sentence-transformers", st.__version__)
for a, b in PARES:
    s = util.cos_sim(m.encode(a), m.encode(b)).item()
    print(f"{s:.3f}  {'HIT' if s >= 0.92 else 'miss'} (umbral 0.92)  {a!r} / {b!r}")
