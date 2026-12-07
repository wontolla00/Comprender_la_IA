"""F5 · ai-act, ajustes pedidos por el autor (una sola vez): cabecera del Cap. 16 coherente con lo que queda, hueco de 21.11,
llamadas del Checkpoint del Módulo 3 y rótulo de la continuación de §4.5. Solo cambian títulos, la meta y los enlaces/frases indicados."""
import pathlib, re
raiz = pathlib.Path(__file__).resolve().parents[1]; src = raiz / "src"; frag = src / "frag"
def sub(path, old, new, n=1):
    t = path.read_text("utf-8")
    if t.count(old) == 0 and t.count(new) >= 1: return          # ya aplicado
    assert t.count(old) == n, (path.name, old[:60], t.count(old)); path.write_text(t.replace(old, new), "utf-8", newline="")
f340 = frag / "0340_html_ai-act-en-la-practica.html"
sub(f340, '<h2 class="h1">AI Act en la práctica</h2>', '<h2 class="h1">Detección técnica de proxies discriminatorios en producción</h2>')
sub(f340, '<p class="chapter-subtitle">Qué te obliga a hacer la regulación, cuándo, y cómo prepararte sin paralizarte.</p>',
    '<p class="chapter-subtitle">Cómo detectar técnicamente variables proxy de atributos protegidos en un sistema en producción.</p>')
sub(f340, '<span>⏱ 50 minutos</span>', '<span>⏱ ≈ 11 min de lectura, sin ejecutar el código</span>')
sub(f340, 'El contenido regulatorio de este capítulo (clasificador, roles, alto riesgo, GPAI, plan de acción) vive en <a href="#s161">volatil/ai-act</a>, porque caduca más rápido que el resto del manual.',
    'La parte regulatoria que antes abría este capítulo (arquitectura del AI Act, roles, alto riesgo, GPAI, plan de acción, ecosistema global y métricas de riesgo) vive en <a href="#s161">volatil/ai-act</a>, porque caduca más rápido que el resto del manual.')
# TOC y tabla de consulta
sub(frag / "0004_html_indice-general-2025-11.html", '<a href="#cap16">Cap. 16 — AI Act en la práctica <span style="font-size:0.78em;color:#64748b;font-weight:normal;">· señalización normativa actualizada</span></a>',
    '<a href="#cap16">Cap. 16 — Detección técnica de proxies discriminatorios <span style="font-size:0.78em;color:#64748b;font-weight:normal;">· el AI Act, en el material volátil</span></a>')
sub(frag / "0008_html_modo-consulta.html", '<a href="#cap16">Cap. 16 — AI Act en la práctica</a>', '<a href="#s161">AI Act en la práctica (material volátil, §16.1–16.7)</a>')
# 16.x necesita id para poder enlazarla
sub(frag / "0353_html_16-x-deteccion-tecnica-de-proxies-discri.html", "<h2>16.x Detección técnica", '<h2 id="s16x">16.x Detección técnica')
# puente de entrada al capítulo
sub(frag / "0339_html_s156.html", 'Cap. 16</a> cubre la capa que lo hace legal en producción: el AI Act.', 'Cap. 16</a> cubre la capa que lo hace legal en producción: el AI Act (el detalle regulatorio vive en <a href="#s161">el material volátil</a>; aquí, la técnica estable para detectar proxies discriminatorios).')
# Checkpoint del Módulo 3
ck = frag / "0354_html_checkpoint-del-modulo-3.html"
sub(ck, "lista las tres acciones más urgentes para cada uno.</p>", 'lista las tres acciones más urgentes para cada uno.</p>\n<p style="margin:8px 0 0;font-size:.82rem;color:var(--muted);">El marco normativo para resolverlo (roles, alto riesgo, plazos) vive en <a href="#s162">el material volátil del AI Act</a>.</p>')
sub(ck, "📋 Prerrequisito: haber leído Caps. 11–16</span>", '📋 Prerrequisito: haber leído Caps. 11–16 (el contenido normativo del Cap. 16 está en <a href="#s161">el material volátil</a>)</span>')
# hueco de 21.11 en el Cap. 21
(frag / "0401_html_s2111.html").write_text('<p class="vida-enlace"><strong>21.11 AI Act, RGPD y CNIL: qué obligación es de quién.</strong> <em>Esta sección vive en el <a href="#s2111">material volátil del AI Act</a>, porque se actualiza con la regulación.</em></p>\n', "utf-8", newline="")
o = (src / "orden.txt").read_text("utf-8").splitlines(); i = o.index("0398_html_s2110.html"); assert o[i + 1] != "0401_html_s2111.html"
o.insert(i + 1, "0401_html_s2111.html"); (src / "orden.txt").write_text("\n".join(o) + "\n", "utf-8", newline="")
# rótulo estructural de la continuación de §4.5 (volátil)
sub(src / "volatil/ai-act/00_s45_calendario.html", "4.5 (continuación) Calendario del AI Act: lo que cambió con el Digital Omnibus ", "4.5 El AI Act y lo que implica para ti (continuación) ")
print("hecho")
