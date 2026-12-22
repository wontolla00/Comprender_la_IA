# pip install "ragas==0.4.4" openai
# ollama pull llama3.1  &&  ollama pull nomic-embed-text
import asyncio
import os

os.environ["RAGAS_DO_NOT_TRACK"] = "true"  # sin telemetría; debe ir antes de importar ragas

from openai import AsyncOpenAI
from ragas.embeddings import OpenAIEmbeddings
from ragas.llms import llm_factory
from ragas.metrics.collections import (
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall,
    Faithfulness,
)

# Ollama ofrece una API compatible con OpenAI: no hace falta clave ni salir de tu máquina.
cliente = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
juez = llm_factory("llama3.1", provider="openai", client=cliente)
embeddings = OpenAIEmbeddings(client=cliente, model="nomic-embed-text")

# Dataset de evaluación: en producción, estas filas vienen de tu sistema RAG real.
casos = [
    {
        "user_input": "¿Cuál es el plazo del RGPD para responder a solicitudes de acceso?",
        "response": "Según el RGPD, el plazo es de un mes, prorrogable dos meses en casos complejos.",
        "retrieved_contexts": ["El artículo 12.3 del RGPD establece que el responsable responderá en el plazo de un mes..."],
        "reference": "Un mes, prorrogable dos meses adicionales previa notificación.",
    },
    {
        "user_input": "¿Qué garantía legal tienen los productos en la UE?",
        "response": "La garantía legal mínima es de dos años desde la fecha de entrega.",
        "retrieved_contexts": ["La Directiva (UE) 2019/771 establece una garantía mínima de dos años..."],
        "reference": "Dos años desde la entrega del producto.",
    },
    {
        "user_input": "¿Cuándo entra en vigor el AI Act?",
        "response": "El AI Act entró en vigor en agosto de 2024 con un periodo de transición escalonado.",
        "retrieved_contexts": ["El Reglamento (UE) 2024/1689 (AI Act) fue publicado en el DOUE el 12 de julio de 2024..."],
        "reference": "Publicado en julio de 2024, en vigor en agosto de 2024, con aplicación escalonada.",
    },
]


async def evaluar():
    fidelidad = Faithfulness(llm=juez)
    pertinencia = AnswerRelevancy(llm=juez, embeddings=embeddings)
    cobertura = ContextRecall(llm=juez)
    precision = ContextPrecision(llm=juez)
    suma = {"faithfulness": 0.0, "answer_relevancy": 0.0, "context_recall": 0.0, "context_precision": 0.0}
    for c in casos:
        suma["faithfulness"] += (await fidelidad.ascore(
            user_input=c["user_input"], response=c["response"],
            retrieved_contexts=c["retrieved_contexts"])).value
        suma["answer_relevancy"] += (await pertinencia.ascore(
            user_input=c["user_input"], response=c["response"])).value
        suma["context_recall"] += (await cobertura.ascore(
            user_input=c["user_input"], retrieved_contexts=c["retrieved_contexts"],
            reference=c["reference"])).value
        suma["context_precision"] += (await precision.ascore(
            user_input=c["user_input"], retrieved_contexts=c["retrieved_contexts"],
            reference=c["reference"])).value
    return {nombre: total / len(casos) for nombre, total in suma.items()}


resultado = asyncio.run(evaluar())

print("=== DIAGNÓSTICO RAG ===")
print(f"Faithfulness (respuesta soportada por contexto): {resultado['faithfulness']:.2f}")
print(f"Answer Relevancy (respuesta responde la pregunta): {resultado['answer_relevancy']:.2f}")
print(f"Context Recall (contexto cubre la respuesta esperada): {resultado['context_recall']:.2f}")
print(f"Context Precision (contexto recuperado es relevante): {resultado['context_precision']:.2f}")

# Diagnóstico accionable automático
print("\n=== DIAGNÓSTICO ACCIONABLE ===")
if resultado["faithfulness"] < 0.7:
    print("⚠️  Faithfulness bajo → el LLM está generando más allá del contexto.")
    print("   Acción: añade instrucción explícita de grounding ('responde SOLO con el contexto').")
    print("   Considera temperatura más baja (0.1–0.2) o patrón sándwich.")
if resultado["context_recall"] < 0.7:
    print("⚠️  Context Recall bajo → el retriever no recupera los fragmentos necesarios.")
    print("   Acción: revisa chunk_size y overlap. Prueba búsqueda híbrida (BM25 + semántica).")
    print("   Aumenta top_k de 3 a 5 o 7.")
if resultado["context_precision"] < 0.7:
    print("⚠️  Context Precision bajo → se recuperan fragmentos irrelevantes.")
    print("   Acción: añade filtrado por metadatos. Revisa el modelo de embedding.")
    print("   Considera reranking (Cohere Rerank, cross-encoder).")
if resultado["answer_relevancy"] < 0.7:
    print("⚠️  Answer Relevancy bajo → respuestas que no responden la pregunta.")
    print("   Acción: revisa el prompt de sistema. Añade instrucción de foco ('responde directamente').")
if all(v >= 0.8 for v in resultado.values()):
    print("✅  Todas las métricas superan 0.8. Sistema en buen estado.")
