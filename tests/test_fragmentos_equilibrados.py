"""F5 · cada fragmento de volatil/ tiene los <div> y <details> equilibrados. Un <div> sin cerrar en el fragmento movido engulliría lo que venga después en la página volátil
y dejaría un </div> suelto en el núcleo (v189 tiene uno: 13.14 abre un resultado-final que no cierra; por eso 13.14 no se ha movido). Con --lista imprime también los fragmentos
del núcleo desequilibrados (informativo: son defectos de v189)."""
import re, sys, pathlib
src = pathlib.Path(__file__).resolve().parents[1] / "manual" / "src"
def bal(t):
    t = re.sub(r"<(script|style|pre)\b.*?</\1>", "", t, flags=re.S); t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    return len(re.findall(r"<div\b", t)) - len(re.findall(r"</div>", t)), len(re.findall(r"<details\b", t)) - len(re.findall(r"</details>", t))
mal = 0
for f in sorted((src / "volatil").rglob("*.html")):
    b = bal(f.read_text("utf-8"))
    if b != (0, 0): print("DESEQUILIBRADO en volatil:", f.relative_to(src), b); mal += 1
if "--lista" in sys.argv:
    for f in sorted((src / "frag").glob("*.html")):
        b = bal(f.read_text("utf-8"))
        if b != (0, 0): print("núcleo (v189):", f.name, b)
print("fragmentos volátiles desequilibrados:", mal); sys.exit(1 if mal else 0)
