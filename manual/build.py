"""Concatena manual/src/orden.txt → fichero de salida. Uso: python -I manual/build.py [salida] [--verify]
--verify compara el SHA-256 con tests/baseline/index.v189.sha256 (F1: debe coincidir)."""
import sys, hashlib, pathlib
raiz = pathlib.Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
out = pathlib.Path(args[0]) if args else raiz.parent / "build" / "index.html"
orden = [l for l in (raiz / "src" / "orden.txt").read_text("utf-8").splitlines() if l.strip()]
datos = b"".join((raiz / "src" / "frag" / n).read_bytes() for n in orden)
out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(datos)
h = hashlib.sha256(datos).hexdigest(); print(len(orden), "fragmentos →", out, len(datos), "bytes", h)
if "--verify" in sys.argv:
    esperado = (raiz.parent / "tests" / "baseline" / "index.v189.sha256").read_text().split()[0]
    print("OK idéntico a v189" if h == esperado else "FALLA: no coincide con v189"); sys.exit(0 if h == esperado else 1)
