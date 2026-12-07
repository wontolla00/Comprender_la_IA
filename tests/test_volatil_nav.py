"""F5 · navegación entre archivos (nube, build/ descomprimido en /tmp/f5): modo núcleo en la página volátil, TOC del núcleo → volátil
e índice temático.  uso: test_volatil_nav.py <tema> <id_profundidad|-> [consulta ...]"""
import asyncio, sys
from playwright.async_api import async_playwright
tema = sys.argv[1]; prof = sys.argv[2]
async def main():
    mal = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def nueva(url, modo):
            pg = await b.new_page(viewport={"width": 1280, "height": 900}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_())
            await pg.goto(url); await pg.evaluate("(m)=>localStorage.setItem('manual.modo',JSON.stringify(m))", modo); await pg.reload(); await pg.wait_for_timeout(600); return pg, errs
        for modo in ("nucleo", "completo"):
            pg, errs = await nueva("file:///tmp/f5/volatil/%s.html" % tema, modo)
            if prof != "-":
                oc = await pg.evaluate("(i)=>{const h=document.getElementById(i); let n=h.nextElementSibling, ocultos=0, tot=0; while(n&&!/^H[12]$/.test(n.tagName)){ if(!n.classList.contains('stub-profundidad')){tot++; if(getComputedStyle(n).display==='none') ocultos++;} n=n.nextElementSibling;} return [ocultos,tot,document.querySelectorAll('.stub-profundidad').length]}", prof)
                esp = (oc[0] == oc[1] and oc[2] >= 1) if modo == "nucleo" else (oc[0] == 0)
                print("modo", modo, "→ ocultos/total/stubs en #%s:" % prof, oc, "OK" if esp else "MAL"); mal += not esp
            print("   errores JS:", errs); mal += len(errs); await pg.close()
        pg, errs = await nueva("file:///tmp/f5/index.html", "completo")
        enl = pg.locator('.toc-item a[href^="volatil/%s.html"]' % tema); n = await enl.count(); print("entradas del TOC hacia el volátil:", n)
        if n:
            await enl.first.evaluate("e=>e.click()"); await pg.wait_for_timeout(700); print("tras clic en el TOC:", pg.url.split("/")[-1], "| errores:", errs); mal += not pg.url.endswith(".html") and "#" not in pg.url
        await pg.close()
        pg, errs = await nueva("file:///tmp/f5/index.html", "nucleo")
        for q in sys.argv[3:]:
            ok = await pg.evaluate("""(q)=>{const i=document.querySelector('#indice-tematico input, #idx-input'); if(!i) return 'sin input'; i.value=q; i.dispatchEvent(new Event('input',{bubbles:true})); return [...document.querySelectorAll('#idx-results a')].map(a=>a.getAttribute('href')).slice(0,4)}""", q)
            print("índice temático «%s»:" % q, ok)
        print("errores núcleo:", errs); mal += len(errs)
        await b.close()
    print("RESULTADO", "OK" if not mal else "REVISAR"); raise SystemExit(1 if mal else 0)
asyncio.run(main())
