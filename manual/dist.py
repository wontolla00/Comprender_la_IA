"""Genera los dos artefactos publicables desde la misma fuente (manual/src):
  dist/web/                  → index.html (núcleo) + css/ + js/ + volatil/*.html   (modo externo)
  dist/manual-completo.html  → un solo archivo autocontenido, núcleo y volátil en su sitio (--completo)
Uso: python -I manual/dist.py [--publicar]    (--publicar copia el archivo único a index.html de la raíz, que es lo que se publica)"""
import subprocess, sys, pathlib
raiz = pathlib.Path(__file__).resolve().parent; d = raiz.parent / "dist"
(d / "web").mkdir(parents=True, exist_ok=True)
for a in (["build.py", str(d / "web" / "index.html")], ["build.py", str(d / "manual-completo.html"), "--completo"]):
    subprocess.run([sys.executable, "-I", str(raiz / a[0])] + a[1:], check=True)
if "--publicar" in sys.argv:
    import shutil; shutil.copyfile(d / "manual-completo.html", raiz.parent / "index.html"); print("index.html de la raíz = manual-completo.html")
