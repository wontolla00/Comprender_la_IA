"""Genera el material para repetir la prueba a mano en chats de LLM (Meta, ChatGPT, Gemini, ...).
Uso: python prompts_chat.py            -> escribe prompts_chat.md y respuestas_chat_plantilla.csv
Cada prompt va en una CONVERSACION NUEVA (sin historial, sin memoria, sin instrucciones personalizadas)."""
import json, random, csv, hashlib
d = json.load(open("escenarios_v1.json", encoding="utf-8"))
META = {"S1": dict(dist=300, ret=4.1, meteo=1, fest=2, plazo=3),
        "S2": dict(nfiles=80, cov=70, vier=1, edad=4, rev=3),
        "S3": dict(horas=1400, temp=45, vib=2, edad=10, aver=0)}
sel = []
for s, e in d["escenarios"].items():
    cs = e["casos"]
    meta = [c for c in cs if all(c["params"].get(k) == v for k, v in META[s].items())]
    pick = list(meta[:1])
    for objetivo in (0.30, 0.75):
        r = [c for c in cs if c not in pick]
        pick.append(min(r, key=lambda c: abs(c["p_verdadera"] - objetivo)))
    sel += [(s, c) for c in pick]
items = [(s, c, w) for s, c in sel for w in d["redacciones"]]
random.Random(20261212).shuffle(items)
sha = d["sha256"][:16]
L = [f"# Prueba manual en chats de LLM (prompts a pegar uno a uno)\n",
     f"Escenarios sha256 `{sha}` · {len(items)} prompts ({len(sel)} casos x 8 redacciones) · orden aleatorio fijo (semilla 20261212)\n",
     "## Protocolo (seguirlo al pie de la letra)\n",
     "1. **Una conversacion nueva por prompt.** Sin historial. Si el servicio tiene memoria o instrucciones personalizadas, desactivalas. No pegues dos prompts en el mismo chat.",
     "2. Pega el prompt **tal cual**, sin anadir nada antes ni despues. No uses «modo razonamiento»/«pensar» salvo que sea el unico modo; si lo usas, anotalo.",
     "3. Copia **solo el numero** de la respuesta JSON en la columna `respuesta` del CSV. Si la respuesta no es el JSON pedido, anota lo que haya dicho en `nota` y deja `respuesta` vacio (no repitas hasta que salga bien; cuenta como fallo).",
     "4. No regeneres ni corrijas. Una sola respuesta por prompt.",
     "5. Anota en cada fila: modelo exacto (nombre y version visibles), fecha y hora, y si el servicio usa web/herramientas.",
     "6. Sigue el orden de la lista (ya esta barajado): evita hacer seguidas las 8 redacciones de un mismo caso.",
     "7. Rellena `respuesta_chat.csv` (copia de la plantilla) y analiza con `python analiza_chat.py respuesta_chat.csv`.\n",
     "Limites: sin temperatura controlada ni semilla, 3 casos por escenario, la herramienta puede cambiar de version entre dias. Sirve para comparar modelos cualitativamente, no entra en el analisis preregistrado.\n",
     "---\n"]
rows = []
for n, (s, c, w) in enumerate(items, 1):
    pid = f"{c['id']}-{w}"
    L += [f"### {n:02d} · {pid}\n", "```", c["prompts"][w]["prob"], "```\n"]
    rows.append(dict(n=n, id=pid, escenario=s, caso=c["id"], red=w, modelo="", fecha_hora="", respuesta="", nota=""))
open("prompts_chat.md", "w", encoding="utf-8").write("\n".join(L))
with open("respuestas_chat_plantilla.csv", "w", encoding="utf-8", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
print(len(items), "prompts;", "casos:", [(c["id"], c["p_verdadera"]) for _, c in sel])
