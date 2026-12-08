"""F5 · visual y de interacción por tema volátil (se ejecuta en el navegador de la nube, con build/ descomprimido en /tmp/f5:
index.html, orig-v189.html, css/, js/, volatil/).  uso: python test_volatil_visual.py <tema> <id,id,...> [<id_widget>]
Compara estilos calculados de cada unidad movida (h2 + hermanos hasta el siguiente h2) entre v189 y la página volátil, en claro y oscuro.
La v189 se pasa a modo 'completo' pulsando su botón; la página volátil usa el modo guardado. Se espera 900 ms tras activar 'dark' (base.css anima el color)."""
import asyncio, sys
from playwright.async_api import async_playwright
tema = sys.argv[1]; EXP = {}
for _x in sys.argv[2].split(","):
    _x, _w, _ = _x.partition("~"); SINANCHO = globals().setdefault("SINANCHO", set())   # «id:delta~w» = además, el ancho no se compara (el original cuelga de un contenedor sin ancho máximo)
    if _w: SINANCHO.add(_x.partition(":")[0])
    _i, _, _d = _x.partition(":"); EXP[_i] = int(_d) if _d else 0   # «id:delta» = diferencia de nodos esperada (nuevo − original), declarada
ids = list(EXP); widget = sys.argv[3] if len(sys.argv) > 3 else None
JS = """([id,txt])=>{const h=document.getElementById(id)||(txt?[...document.querySelectorAll('h2')].find(e=>e.textContent.trim().startsWith(txt)):null); if(!h) return null; const props=['color','backgroundColor','fontSize','fontWeight','marginTop','marginBottom','paddingTop','paddingLeft','borderLeftWidth','borderRadius','lineHeight','display','width'];
 const out=[]; let n=h; while(n){ if(n!==h && (/^H[12]$/.test(n.tagName)||n.classList.contains('chapter-header'))) break;
  for(const x of [n,...n.querySelectorAll('*')]){ if(['STYLE','LINK','SCRIPT'].includes(x.tagName)) continue; if(x.closest('.vida-sello')||x.classList.contains('vida-sello')) continue; if(x.tagName==='A'&&/^←/.test(x.textContent.trim())) continue; if(x.tagName==='P'&&/^←/.test(x.textContent.trim())&&x.querySelector('a')&&x.textContent.trim().length<40) continue;
   const cs=getComputedStyle(x); out.push(x.tagName+':'+props.map(p=>cs[p]).join('|'));} n=n.nextElementSibling;} return out;}"""
async def vista(b, url, tema_c, errs, modo="completo"):
    pg = await b.new_page(viewport={"width": 1280, "height": 900}); pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == "error" and "Failed to load resource" not in m.text and errs.append("console: " + m.text))
    await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_())
    await pg.goto(url); await pg.evaluate("(m)=>{try{localStorage.setItem('manual.modo',JSON.stringify(m))}catch(e){}}", modo); await pg.reload(); await pg.wait_for_timeout(500)
    if "orig" in url and modo == "completo" and "Núcleo" in (await pg.inner_text("#btn-modo")): await pg.click("#btn-modo"); await pg.wait_for_timeout(300)
    if tema_c == "oscuro": await pg.evaluate("document.body.classList.add('dark')"); await pg.wait_for_timeout(900)
    return pg
async def main():
    mal = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for tc in ("claro", "oscuro"):
            e1, e2 = [], []; o = await vista(b, "file:///tmp/f5/orig-v189.html", tc, e1); n = await vista(b, "file:///tmp/f5/volatil/%s.html" % tema, tc, e2)
            d_tot = 0
            for i in ids:
                txt = await n.evaluate("id=>{const e=document.getElementById(id);return e&&e.tagName==='H2'?e.firstChild.textContent.trim().slice(0,20):null}", i)   # la v189 puede no tener ese id (A.2, A.3): se busca el h2 por su texto
                a, c = await o.evaluate(JS, [i, txt]), await n.evaluate(JS, [i, None])
                if a is None or c is None: print(tc, i, "FALTA", a is None, c is None); mal += 1; continue
                d = [k for k, (x, y) in enumerate(zip(a, c)) if ((x.rsplit('|', 1)[0] != y.rsplit('|', 1)[0]) if i in SINANCHO else x != y)]
                if d or len(c) - len(a) != EXP[i]: print(tc, i, "nodos", len(a), len(c), "difs", len(d), (a[d[0]], c[d[0]]) if d else ""); mal += 1
                d_tot += len(a)
            print(tc, "unidades", len(ids), "nodos comparados", d_tot, "| errores JS página volátil:", e2); mal += len(e2)
            if tc == "claro" and widget:
                for sel in ("#%s button" % widget, "#%s input" % widget, "#%s select" % widget):
                    for k in range(min(3, await n.locator(sel).count())):
                        try: await n.locator(sel).nth(k).click(timeout=2000)
                        except Exception: pass
                await n.wait_for_timeout(300); print("interacción con widget #%s: errores JS" % widget, len(e2), e2[:2]); mal += len(e2)
            await n.screenshot(path="/tmp/f5/%s-%s.png" % (tema, tc)); await o.close(); await n.close()
        e3 = []; pg = await vista(b, "file:///tmp/f5/index.html", "claro", e3, "nucleo")
        print("núcleo: errores JS", e3); mal += len(e3)
        for i in ids[:2]: print("enlaces entrantes a #%s en el núcleo:" % i, await pg.locator('a[href="volatil/%s.html#%s"]' % (tema, i)).count())
        await b.close()
    print("RESULTADO", "OK" if not mal else "DIFERENCIAS"); raise SystemExit(1 if mal else 0)
asyncio.run(main())
