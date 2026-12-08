"""Compara dos carpetas de capturas.py. Uso: python -I tests/comparar.py base nueva [--tol 0.002]
Huellas de estilo: deben ser idénticas. PNG: fracción de píxeles distintos <= tol (0.01 por defecto) (las cabeceras h1 pueden variar
por la barra de progreso; los widgets raíz son estables en v189)."""
import sys, json, pathlib
from PIL import Image, ImageChops
a, b = map(pathlib.Path, sys.argv[1:3]); tol = float(sys.argv[sys.argv.index('--tol')+1]) if '--tol' in sys.argv else 0.01
fa, fb = json.loads((a/'huellas.json').read_text('utf-8')), json.loads((b/'huellas.json').read_text('utf-8'))
mal = [(k, z) for k in fa for z in set(fa[k])|set(fb.get(k, {})) if fa[k].get(z) != fb.get(k, {}).get(z)]
print('huellas distintas:', len(mal)); [print('  ', m) for m in mal[:30]]
bad = 0
for p in sorted(a.glob('*.png')):
    q = b/p.name
    if not q.exists(): print('falta', p.name); bad += 1; continue
    x, y = Image.open(p).convert('RGB'), Image.open(q).convert('RGB')
    if x.size != y.size: print('tamaño', p.name); bad += 1; continue
    d = ImageChops.difference(x, y).convert('L').point(lambda v: 255 if v > 8 else 0)
    f = sum(1 for v in d.getdata() if v) / (x.size[0]*x.size[1])
    if f > tol: print(f'dif {f:.4f}', p.name); bad += 1
print('PNG fuera de tolerancia:', bad)
sys.exit(1 if mal or bad else 0)
