# -*- coding: utf-8 -*-
"""Versión REDUCIDA de las pruebas manuales en chats (prueba 4, sin regla, y prueba 5, con regla fija).

Decisión del 13/12/2026: 6 casos x 5 redacciones = 30 prompts por servicio y fase (antes 9 x 8 = 72).
- Casos (2 por escenario): cerca del umbral S1-04, S2-04, S3-04 (los ya probados con Meta); altos S3-29
  (ya con 9 respuestas en W4) y S2-11; bajo S1-27. Fuera: S1-05, S3-21 y S2-27 (en S2-27 la p verdadera, 30,
  y la regla de la fase 2, 55, deciden distinto al umbral 50).
- Redacciones (una por tipo): W1 base, W5 trivial, W7 estilo, W3 polaridad, W4 idioma. Fuera: W6, W2, W8.
- Las dos fases usan EXACTAMENTE el mismo subconjunto (la comparación de rangos es emparejada).
- Los identificadores (<caso>-<redacción>) y el texto de cada prompt son los mismos que en los ficheros de 72;
  las respuestas ya recogidas siguen siendo válidas. Las soluciones están en soluciones_fase2.csv (las de 72
  sirven: se buscan por identificador).

Uso (en esta carpeta):  python prompts_reducidos.py
Escribe: prompts_chat_reducido.md, respuestas_chat_reducido_plantilla.csv,
         prompts_chat_fase2_reducido.md, respuestas_fase2_reducido_plantilla.csv
Analizar: python analiza_chat.py <csv>   ·   python analiza_fase2.py <csv_fase2> --fase1 <csv_fase1>
"""
import csv, json, random
from fase2_reglas import prompt_fase2

CASOS = ["S1-04", "S1-27", "S2-04", "S2-11", "S3-04", "S3-29"]
REDS = ["W1", "W5", "W7", "W3", "W4"]
SEM_F1, SEM_F2 = 20261214, 20261215

d = json.load(open("escenarios_v1.json", encoding="utf-8"))
sha = d["sha256"][:16]
caso = {c["id"]: (s, c) for s, e in d["escenarios"].items() for c in e["casos"]}
assert all(c in caso for c in CASOS)

PROTOCOLO = [
    "## Protocolo (el mismo que en la versión de 72 prompts)\n",
    "1. **Una conversación nueva por prompt.** Sin historial. Si el servicio tiene memoria o instrucciones personalizadas, desactívalas.",
    "2. Pega el prompt **tal cual**. No uses «modo razonamiento»/«pensar» salvo que sea el único modo; si lo usas, anótalo.",
    "3. Copia **solo el número** de la respuesta en la columna `respuesta`. Si no responde con el JSON pedido, anótalo en `nota` y deja `respuesta` vacío (cuenta como fallo).",
    "4. No regeneres ni corrijas. Una sola respuesta por prompt.",
    "5. Anota en cada fila: modelo exacto, fecha y hora, y si usó web, código o herramientas.",
    "6. Sigue el orden de la lista (ya está barajado).",
    "7. Servicios previstos: ChatGPT, Gemini, Meta, Mistral y Qwen o DeepSeek.\n",
]


def escribe(nombre_md, nombre_csv, titulo, semilla, texto_prompt, extra):
    items = [(caso[c][0], caso[c][1], w) for c in CASOS for w in REDS]
    random.Random(semilla).shuffle(items)
    L = [f"# {titulo}\n",
         f"Escenarios sha256 `{sha}` · {len(items)} prompts ({len(CASOS)} casos × {len(REDS)} redacciones) · orden aleatorio fijo (semilla {semilla})\n",
         f"Casos: {', '.join(CASOS)} · Redacciones: {', '.join(REDS)} · Generado por `prompts_reducidos.py`.\n"] + extra + PROTOCOLO + ["---\n"]
    filas = []
    for n, (s, c, w) in enumerate(items, 1):
        pid = f"{c['id']}-{w}"
        L += [f"### {n:02d} · {pid}\n", "```", texto_prompt(s, c, w), "```\n"]
        filas.append(dict(n=n, id=pid, escenario=s, caso=c["id"], red=w, modelo="", fecha_hora="", respuesta="", nota=""))
    open(nombre_md, "w", encoding="utf-8").write("\n".join(L))
    with open(nombre_csv, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(filas[0])); wr.writeheader(); wr.writerows(filas)
    return len(items)


n1 = escribe("prompts_chat_reducido.md", "respuestas_chat_reducido_plantilla.csv",
             "Prueba 4 reducida · chats de LLM sin regla (30 prompts por servicio)", SEM_F1,
             lambda s, c, w: c["prompts"][w]["prob"],
             ["Sin temperatura ni semilla controladas: material cualitativo, fuera del análisis preregistrado.\n"])
n2 = escribe("prompts_chat_fase2_reducido.md", "respuestas_fase2_reducido_plantilla.csv",
             "Prueba 5 reducida · chats de LLM con regla de cálculo fija (30 prompts por servicio)", SEM_F2,
             lambda s, c, w: prompt_fase2(s, c, w),
             ["Hazla después de la prueba 4 con cada servicio. **Anota en `nota` si el servicio ejecutó código o usó una calculadora.** "
              "Las soluciones están en `soluciones_fase2.csv`: no las abras antes de terminar.\n"])
print(f"{n1} prompts (fase 1) y {n2} prompts (fase 2) escritos")
