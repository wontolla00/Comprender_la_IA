"""§9.9 (estático): un solo h1, todas las <th> con scope, todos los <button> con nombre accesible. Uso: python -I tests/test_accesibilidad.py [index.html]"""
import re, sys, subprocess, pathlib, tempfile
raiz = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) > 1: t = pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8")
else:
    with tempfile.TemporaryDirectory() as d:
        o = pathlib.Path(d) / "i.html"; subprocess.run([sys.executable, "-I", str(raiz / "manual/build.py"), str(o), "--inline"], check=True, stdout=subprocess.DEVNULL); t = o.read_bytes().decode("utf-8")
html = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", t, flags=re.S | re.I)
h1 = len(re.findall(r"<h1\b", html)); th = re.findall(r"<th\b[^>]*>", html); sin = [x for x in th if "scope=" not in x]
sinnombre = [m.group(0)[:80] for m in re.finditer(r"<button\b([^>]*)>(.*?)</button>", html, re.S)
             if not re.search(r"aria-label=|aria-labelledby=|title=", m.group(1)) and not re.search(r"[A-Za-zÀ-ÿ0-9]", re.sub(r"<[^>]+>", "", m.group(2)))]
print(f"h1={h1} | th={len(th)} sin scope={len(sin)} | botones sin nombre={len(sinnombre)} {sinnombre[:3]}")
ok = h1 == 1 and not sin and not sinnombre; print("OK" if ok else "FALLA"); sys.exit(0 if ok else 1)
