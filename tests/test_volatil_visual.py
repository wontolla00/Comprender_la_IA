"""F5 · visual: los bloques movidos a volatil/ se ven igual que en v189 (estilos calculados, claro y oscuro).
Ejecutar en el navegador de la nube con build/ descomprimido en /tmp/f5 (index.html, orig-v189.html, css/, js/, volatil/).
Espera 900 ms tras activar 'dark' porque base.css anima el color (sin espera da falsos positivos)."""
import asyncio
from playwright.async_api import async_playwright
SEL = {"caso4": "#s215-caso4", "m10": "#s215-matiz-2026-10", "m11": "#s215-aepd-2026-11"}
BUSCA = {"#s215-caso4": ["div.callout.concept", "Caso 4 — EchoLeak"], "#s215-matiz-2026-10": ["div.nota", "La inyección que se copia"]}
JS = """([sel,busca])=>{let e=document.querySelector(sel); if(!e){const f=busca[sel]; e=[...document.querySelectorAll(f[0])].find(x=>x.textContent.includes(f[1]));} if(!e) return null;
 const props=['color','backgroundColor','fontSize','fontWeight','fontFamily','marginTop','marginBottom','paddingTop','paddingLeft','borderLeftWidth','borderLeftColor','borderRadius','lineHeight','width']; const out=[];
 for(const n of [e,...e.querySelectorAll('*')]){ if(n.closest('.vida-sello')) continue; if(n.tagName==='A'&&/volver/.test(n.textContent)) continue; if(n.tagName==='P'&&n.textContent.trim().startsWith('←')) continue;
  const cs=getComputedStyle(n); out.push(n.tagName+':'+props.map(p=>cs[p]).join('|'));} return out;}"""
async def vista(b, url, tema, errs):
    pg = await b.new_page(viewport={"width": 1280, "height": 900}); pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_()); await pg.goto(url)
    if tema == "oscuro": await pg.evaluate("document.body.classList.add('dark')"); await pg.wait_for_timeout(900)
    return pg
async def main():
    mal = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for tema in ("claro", "oscuro"):
            errs = []; o = await vista(b, "file:///tmp/f5/orig-v189.html", tema, []); n = await vista(b, "file:///tmp/f5/volatil/ciberseguridad-casos.html", tema, errs)
            for k, s in SEL.items():
                a, c = await o.evaluate(JS, [s, BUSCA]), await n.evaluate(JS, [s, BUSCA])
                d = None if a is None or c is None else [i for i, (x, y) in enumerate(zip(a, c)) if x != y]
                print(tema, k, "nodos", a and len(a), c and len(c), "difs", d if d is None else len(d)); mal += d is None or len(d) > 0 or len(a) != len(c)
            print(tema, "errores JS en la página volátil:", errs); mal += len(errs)
        pg = await b.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_()); await pg.goto("file:///tmp/f5/index.html"); await pg.wait_for_timeout(800)
        print("núcleo: errores JS", len(errs)); mal += len(errs)
        await b.close()
    print("RESULTADO", "OK" if not mal else "DIFERENCIAS"); raise SystemExit(1 if mal else 0)
asyncio.run(main())
