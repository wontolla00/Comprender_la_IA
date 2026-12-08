# Variante del ejercicio 1.5 SIN instalar nada (solo biblioteca estándar de Python).
# Requiere Ollama en marcha y dos modelos descargados:
#   ollama pull nomic-embed-text        (embeddings)
#   ollama pull llama3.2                (generación; cambia MODELO_GEN por el que tengas, ver `ollama list`)
# Ejecuta:  python ejercicio_1_5_ollama.py
import json, math, urllib.request

OLLAMA = "http://localhost:11434"
MODELO_EMB = "nomic-embed-text"
MODELO_GEN = "llama3.2"

def post(ruta, cuerpo):
    req = urllib.request.Request(OLLAMA + ruta, json.dumps(cuerpo).encode("utf-8"),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read().decode("utf-8"))

def embed(textos):
    return post("/api/embed", {"model": MODELO_EMB, "input": textos})["embeddings"]

def distancia_coseno(a, b):
    p = sum(x * y for x, y in zip(a, b))
    return 1 - p / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

documentos = [
    "La política de vacaciones permite 22 días laborables al año para todos los empleados.",
    "El teletrabajo está permitido hasta dos días por semana previo acuerdo con el responsable.",
    "Las solicitudes de vacaciones deben enviarse con un mínimo de 15 días de antelación.",
    "El RGPD establece un plazo de un mes para responder a solicitudes de acceso a datos personales.",
    "Los sistemas de IA de alto riesgo deben registrarse en la base de datos de la UE antes de su despliegue.",
]
vectores = embed(documentos)
print(f"Indexados {len(documentos)} documentos")

def rag_query(pregunta, top_k=3, temperatura=0.2):
    q = embed([pregunta])[0]
    ranking = sorted(((distancia_coseno(q, v), d) for v, d in zip(vectores, documentos)))[:top_k]
    distancias = [d for d, _ in ranking]
    fragmentos = [t for _, t in ranking]
    contexto = "\n".join(f"[{i+1}] {f}" for i, f in enumerate(fragmentos))
    sistema = ("Eres un asistente que responde preguntas basándose ÚNICAMENTE en el contexto proporcionado.\n"
               "Si la información no está en el contexto, indica claramente que no tienes esa información.\n"
               "No inventes datos ni uses conocimiento externo al contexto.")
    usuario = (f"Contexto recuperado:\n{contexto}\n\nPregunta: {pregunta}\n\n"
               "Responde basándote exclusivamente en el contexto anterior.")
    r = post("/api/chat", {"model": MODELO_GEN, "stream": False,
                           "options": {"temperature": temperatura},
                           "messages": [{"role": "system", "content": sistema},
                                        {"role": "user", "content": usuario}]})
    return {"respuesta": r["message"]["content"], "fragmentos": fragmentos, "distancias": distancias}

for pregunta in ["¿Cuántos días de vacaciones tengo?",
                 "¿Puedo trabajar desde casa todos los días?",
                 "¿Cuál es el plazo del RGPD para responder?",
                 "¿Cuál es el salario mínimo interprofesional?"]:
    res = rag_query(pregunta)
    print(f"\nPregunta: {pregunta}")
    print(f"Respuesta: {res['respuesta']}")
    print(f"Fragmento más cercano: {res['fragmentos'][0]}")
    print(f"Distancias coseno (menor = más relevante): {[round(d, 3) for d in res['distancias']]}")
# La distancia coseno NO es la distancia L2 de Chroma: el umbral 1,5 del manual no se traslada.
# Compara la distancia mínima de la última pregunta con las de las tres primeras y fija tu umbral.
