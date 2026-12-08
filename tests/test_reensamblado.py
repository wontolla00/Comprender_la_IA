"""§9.1 (F1): el build desde fragmentos reproduce byte a byte el HTML inline de F4 (F1/F2 reproducían v189; F3 cambia contenido, ver test_solo_cambios_f3.py). Uso: python -I tests/test_reensamblado.py"""
import subprocess, sys, pathlib, hashlib, tempfile
raiz = pathlib.Path(__file__).resolve().parent.parent
esperado = (raiz / "tests/baseline/index.f5.sha256").read_text().split()[0]
orden = [l for l in (raiz / "manual/src/orden.txt").read_text("utf-8").splitlines() if l.strip()]
faltan = [n for n in orden if not (raiz / "manual/src/frag" / n).exists()]
huerfanos = sorted(set(p.name for p in (raiz / "manual/src/frag").iterdir()) - set(orden))
with tempfile.TemporaryDirectory() as d:
    out = pathlib.Path(d) / "index.html"
    subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(out), "--inline"], check=True, stdout=subprocess.DEVNULL)
    h = hashlib.sha256(out.read_bytes()).hexdigest()
print("fragmentos:", len(orden), "| faltan:", faltan, "| sin listar:", huerfanos)
print("OK" if h == esperado and not faltan and not huerfanos else f"FALLA sha {h}")
sys.exit(0 if h == esperado and not faltan and not huerfanos else 1)
