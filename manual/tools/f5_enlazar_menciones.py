"""F5 · convierte en enlaces las menciones en prosa de secciones movidas al volátil («§16.2», «16.6b», «21.11», «R.4», «Cap. 16»).
Solo envuelve el texto existente en <a href="#id">; no cambia palabras. Los '#id' los resuelve el build."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tests"))
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "src"
ESCAPE = re.compile(r"<(script|style|pre|code)\b.*?</\1>|<a\b.*?</a>|<[^>]+>", re.S)
SEC = {"16.1": "s161", "16.2": "s162", "16.3": "s163", "16.4": "s164", "16.5": "s165", "16.6": "s166", "16.6b": "s166b", "16.7": "s167", "21.11": "s2111", "R.4": "r-m4"}
NUM = re.compile(r"(?<![\w.\-/#])(?:§\s?|Caps?\. ?)?(16\.[1-7]b?|21\.11|R\.4)(?![A-Za-z0-9])(?!\.\d)|(?<![\w.\-/#])(Cap\. ?16)(?![\d.]\d)(?![\w])")
total = 0
for f in sorted((src / "frag").glob("*.html")):
    t = f.read_text("utf-8"); mask = ESCAPE.sub(lambda m: " " * len(m.group(0)), t); sal = []; ult = 0; n = 0
    for m in NUM.finditer(mask):
        dest = SEC[m.group(1)] if m.group(1) else "cap16"
        sal.append(t[ult:m.start()]); sal.append('<a href="#%s">%s</a>' % (dest, t[m.start():m.end()])); ult = m.end(); n += 1
    if n:
        sal.append(t[ult:]); f.write_text("".join(sal), encoding="utf-8", newline=""); total += n; print(f.name, n)
print("enlazadas", total)
