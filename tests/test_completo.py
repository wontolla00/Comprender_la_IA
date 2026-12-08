"""Archivo único (--completo): ids únicos, todos los ids de v189 presentes, ningún enlace roto, ningún enlace a volatil/ ni resto de remisiones.
python3 -I tests/test_completo.py [archivo] [v189.html]"""
import re, sys, pathlib, collections
r = pathlib.Path(__file__).resolve().parents[1]
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else r / "build" / "completo.html"
v = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else r / "archivo" / "Comprender_la_IA_2026_v189.html"
t = f.read_text("utf-8"); ids = re.findall(r'\sid="([^"]+)"', t); c = collections.Counter(ids); err = []
err += ["id duplicado: " + i for i, n in c.items() if n > 1]
if v.exists():
    err += ["falta id de v189: " + i for i in set(re.findall(r'\sid="([^"]+)"', v.read_text("utf-8"))) if i not in c]
err += ["ancla rota: #" + a for a in sorted(set(re.findall(r'href="#([^"]+)"', t))) if a not in c and "$" not in a]
err += ["enlace externo a volatil/: " + a for a in set(re.findall(r'href="([^"]*volatil/[^"]*)"', t))]
for pat in ('class="vida-enlace"', 'class="aviso-ejemplos"', "{{"):
    if t.count(pat) > (v.read_text("utf-8").count(pat) if pat == "{{" and v.exists() else 0): err.append("resto en el archivo: " + pat)
print("ids:", len(ids), "únicos:", len(c), "· problemas:", len(err)); [print(" ", e) for e in err[:30]]
sys.exit(1 if err else 0)
