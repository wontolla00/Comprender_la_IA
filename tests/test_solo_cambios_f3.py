"""(HISTÓRICO: solo válido en el commit etiquetado refactor-f3; F4 añade código y marcado nuevos) F3: el manual construido (inline) solo difiere de v189 en los cambios autorizados del §7 del encargo.
Normaliza ambos lados quitando/revirtiendo esos cambios y exige igualdad. Uso: python -I tests/test_solo_cambios_f3.py"""
import re, subprocess, sys, pathlib, tempfile
raiz = pathlib.Path(__file__).resolve().parent.parent
orig = subprocess.run(["git", "show", "v189:index.html"], cwd=raiz, capture_output=True, check=True).stdout.decode("utf-8")
with tempfile.TemporaryDirectory() as d:
    o = pathlib.Path(d) / "i.html"
    subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(o), "--inline"], check=True, stdout=subprocess.DEVNULL)
    nuevo = o.read_bytes().decode("utf-8")
def norm(t):
    t = re.sub(r'(<th\b[^>]*?) scope="(?:row|col)"', r"\1", t)
    t = re.sub(r'<h2 class="h1"([^>]*)>(.*?)</h2>', r"<h1\1>\2</h1>", t, flags=re.S)
    t = re.sub(r'<meta (?:name="description"|property="og:)[^>]*/>\n', "", t)
    t = t.replace('<button aria-label="Cambiar entre tema claro y oscuro">', "<button>")
    t = t.replace("rev. diciembre 2026", "rev. octubre 2026")
    t = re.sub(r"\n/\* F3 ·.*?\*/\n(?:[^\n]*:where\(\.h1\)[^\n]*\n)+", "", t, flags=re.S)
    t = re.sub(r"\n#(?:ragw72|hibw72|entw72) h2\.h1\{[^\n]*\}\n", "", t)
    t = re.sub(r"\n#labtok-widget header h2:where\(\.h1\)[^\n]*\n", "", t)
    return t
a, b = norm(orig), norm(nuevo)
if a == b: print("OK: solo cambios autorizados"); sys.exit(0)
i = next(k for k, (x, y) in enumerate(zip(a, b)) if x != y) if a[:min(len(a),len(b))] != b[:min(len(a),len(b))] else min(len(a), len(b))
print("FALLA en", i, "\n v189 :", repr(a[i-80:i+120]), "\n nuevo:", repr(b[i-80:i+120])); sys.exit(1)
