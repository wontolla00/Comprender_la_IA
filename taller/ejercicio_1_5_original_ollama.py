# pip install openai chromadb sentence-transformers
import chromadb
from sentence_transformers import SentenceTransformer
from openai import OpenAI
import os

# ── 1. Inicializar componentes ───────────────────────────────────
cliente_openai = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
modelo_embedding = SentenceTransformer('all-MiniLM-L6-v2')
cliente_chroma = chromadb.Client()
coleccion = cliente_chroma.create_collection("documentos_empresa")

# ── 2. INDEXACIÓN: chunking + embedding + almacenamiento ─────────
documentos = [
    "La política de vacaciones permite 22 días laborables al año para todos los empleados.",
    "El teletrabajo está permitido hasta dos días por semana previo acuerdo con el responsable.",
    "Las solicitudes de vacaciones deben enviarse con un mínimo de 15 días de antelación.",
    "El RGPD establece un plazo de un mes para responder a solicitudes de acceso a datos personales.",
    "Los sistemas de IA de alto riesgo deben registrarse en la base de datos de la UE antes de su despliegue.",
]

# Chunking: en este ejemplo cada documento es un chunk
# En producción: divide documentos largos en chunks de 256-512 tokens con un overlap del 10-15%

# Generar embeddings
embeddings = modelo_embedding.encode(documentos).tolist()

# Almacenar en ChromaDB (base de datos vectorial local)
coleccion.add(
    documents=documentos,
    embeddings=embeddings,
    ids=[f"doc_{i}" for i in range(len(documentos))]
)
print(f"✅ Indexados {len(documentos)} documentos")

# ── 3. FUNCIÓN RAG: retrieval + generation ────────────────────────
def rag_query(pregunta, top_k=3, temperatura=0.2):
    """Pipeline RAG completo: recupera contexto y genera respuesta fundamentada."""
    # 3a. Embedding de la pregunta
    query_embedding = modelo_embedding.encode([pregunta]).tolist()

    # 3b. Retrieval: buscar top_k fragmentos más similares
    resultados = coleccion.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )
    fragmentos_recuperados = resultados['documents'][0]
    distancias = resultados['distances'][0]

    # 3c. Construcción del prompt con contexto (patrón sándwich)
    contexto = "\n".join([f"[{i+1}] {frag}" for i, frag in enumerate(fragmentos_recuperados)])
    prompt_sistema = """Eres un asistente que responde preguntas basándose ÚNICAMENTE en el contexto proporcionado.
Si la información no está en el contexto, indica claramente que no tienes esa información.
No inventes datos ni uses conocimiento externo al contexto."""

    prompt_usuario = f"""Contexto recuperado:
{contexto}

Pregunta: {pregunta}

Responde basándote exclusivamente en el contexto anterior."""

    # 3d. Generación
    respuesta = cliente_openai.chat.completions.create(
        model="qwen2.5:14b",  # cambia por tu modelo (ollama list)
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": prompt_usuario}
        ],
        temperature=temperatura,
    )

    return {
        "respuesta": respuesta.choices[0].message.content,
        "fragmentos": fragmentos_recuperados,
        "distancias": distancias,
    }

# ── 4. PRUEBA ────────────────────────────────────────────────────
preguntas_test = [
    "¿Cuántos días de vacaciones tengo?",
    "¿Puedo trabajar desde casa todos los días?",
    "¿Cuál es el plazo del RGPD para responder?",
]

for pregunta in preguntas_test:
    print(f"\nPregunta: {pregunta}")
    resultado = rag_query(pregunta)
    print(f"Respuesta: {resultado['respuesta']}")
    print(f"Fuentes usadas: {len(resultado['fragmentos'])} fragmentos")
    print(f"Distancias (menor = más relevante): {[round(d,3) for d in resultado['distancias']]}")

# ── 5. DIAGNÓSTICO: detectar preguntas fuera de cobertura ────────
def detectar_fuera_de_cobertura(pregunta, umbral_distancia=1.5):
    """Si el fragmento más cercano supera el umbral, probablemente el corpus no cubre la pregunta."""
    resultado = rag_query(pregunta)
    min_distancia = min(resultado['distancias'])
    if min_distancia > umbral_distancia:
        print(f"⚠️  Pregunta fuera de cobertura del corpus (distancia mín: {min_distancia:.2f})")
    return min_distancia

for q in ["¿Cuál es el salario mínimo interprofesional?", "¿Cuántos días de vacaciones tengo?"]:
    d = detectar_fuera_de_cobertura(q)
    print(f"{q} -> distancia mínima {d:.3f} (umbral 1,5)")
