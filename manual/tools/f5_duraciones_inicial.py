"""F5 · genera manual/src/duraciones.json (una sola vez, desde el manifiesto de v189): minutos declarados por el autor en las cabeceras
de capítulo, palabras de v189 por capítulo (sin Checkpoint/Laboratorio/Entregable) y qué capítulo y nivel de lectura tiene cada fragmento.
Los datos de entrada son del autor (minutos declarados); todo lo demás lo calcula el build."""
import json, re, glob, pathlib
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "src"
m = json.loads((raiz / "informes/f5-manifiesto.json").read_text("utf-8"))
EXCL = re.compile(r"^(🏁|Checkpoint|Laboratorio|Entregable|LABORATORIO)", re.I)
def texto(f): return (pathlib.Path(glob.glob(str(src / "**" / f), recursive=True)[0])).read_text("utf-8")
caps = {}; frs = {}
DECL = {"cap0": 60, "cap1": 55, "cap2": 60, "cap3": 55, "cap4": 50, "cap5": 80, "cap6": 55, "cap7": 60, "cap8": 90, "cap9": 55, "cap10": 60, "cap11": 55, "cap12": 60,
        "cap13": 60, "cap14": 55, "cap15": 55, "cap16": 50, "cap17": 55, "cap18": 55, "cap19": 50, "cap22": 80}   # ⏱ de las cabeceras de v189 (cap16: 50 min, el valor anterior a F5)
for u in m["unidades"]:
    c = u["capitulo"]
    if not c or not c.startswith("cap") or EXCL.match(u["titulo"] or ""): continue
    caps.setdefault(c, {"palabras_v189": 0})["palabras_v189"] += u["palabras"]
    for f in u["fragmentos"]: frs[f] = [c, 1 if u["nivel_lectura"] == "profundidad" else 0]
for c, d in DECL.items(): caps[c]["min"] = d
# mitades creadas al partir (nombres nuevos): mismo capítulo que su origen
frs.update({"00_s45_calendario.html": ["cap4", 0], "01_cap16_intro.html": ["cap16", 0],
            "01_s215_caso4.html": ["cap21", 0], "02_s215_matiz-2026-10.html": ["cap21", 0], "03_s215_aepd-2026-11.html": ["cap21", 0]})
out = {"nota": "Minutos declarados por el autor en las cabeceras de v189 (entrada); palabras de v189 por capítulo (excluye Checkpoint, Laboratorio y Entregable). El build calcula todo lo demás.",
       "modulos": {"1": ["cap0", "cap1", "cap2", "cap3", "cap4"], "2": ["cap5", "cap6", "cap7", "cap8", "cap9", "cap10"], "3": ["cap11", "cap12", "cap13", "cap14", "cap15", "cap16"],
                   "4": ["cap17", "cap18", "cap19"]},
       "capitulos": caps, "fragmentos": frs}
(src / "duraciones.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), "utf-8")
print(len(frs), "fragmentos;", {c: (caps[c].get("min"), caps[c]["palabras_v189"]) for c in ("cap11", "cap16")})
