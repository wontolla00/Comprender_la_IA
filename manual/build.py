"""Construye el manual desde manual/src/orden.txt.
  python -I manual/build.py [salida.html]            → modo externo (F2): index.html + css/ + js/ junto a la salida
  python -I manual/build.py salida.html --inline     → reintegra CSS/JS inline; con --verify compara con v189 (SHA-256)"""
import sys, hashlib, pathlib, json, shutil
raiz = pathlib.Path(__file__).resolve().parent; src = raiz / "src"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
inline = "--inline" in sys.argv
out = pathlib.Path(args[0]) if args else raiz.parent / "build" / "index.html"
ext = {e["fragmento"]: e for e in json.loads((src / "externos.json").read_text("utf-8"))} if (src / "externos.json").exists() else {}
trozos = []
for n in [l for l in (src / "orden.txt").read_text("utf-8").splitlines() if l.strip()]:
    b = (src / "frag" / n).read_bytes()
    if inline and n in ext:
        e = ext[n]; b = e["abre"].encode() + (src / e["ruta"]).read_bytes() + e["cierra"].encode()
    trozos.append(b)
datos = b"".join(trozos)
out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(datos)
if not inline:
    for d in ("css", "js"):
        if (src / d).exists():
            if (out.parent / d).exists(): shutil.rmtree(out.parent / d)
            shutil.copytree(src / d, out.parent / d)
h = hashlib.sha256(datos).hexdigest(); print(len(trozos), "fragmentos →", out, len(datos), "bytes", h, "(inline)" if inline else "(externo)")
if "--verify" in sys.argv:
    esperado = (raiz.parent / "tests" / "baseline" / "index.v189.sha256").read_text().split()[0]
    print("OK idéntico a v189" if h == esperado else "FALLA: no coincide con v189"); sys.exit(0 if h == esperado else 1)
