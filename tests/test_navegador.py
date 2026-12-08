"""§9.3/§9.8 parciales: sin errores JS al cargar y las 35 funciones globales de onclick existen en window.
Uso: python -I tests/test_navegador.py ruta/index.html"""
import asyncio, sys, pathlib, re
from playwright.async_api import async_playwright
GLOB="agToggle al0genDet al0genVar attnTab chk2Show clToggle critShow cycleShow decGo decRes decReset falloShow grShow hibShow idxFilter memoTab p5Next p5Prev p5Show p6mNext p6mPrev parShow plwNext plwPrev plwShow quizAnswer ragNext ragPrev ragShow rmShow sampShow setMode showPipelineDesc supShow swShow".split()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'ERR_' not in m.text else None)
        await ctx.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
        await pg.goto('file://'+str(pathlib.Path(sys.argv[1]).resolve())); await pg.wait_for_timeout(1500)
        falta=await pg.evaluate("(l)=>l.filter(n=>typeof window[n]!=='function')",GLOB)
        fallos=await pg.evaluate("()=>[...document.querySelectorAll('link[rel=stylesheet]')].filter(l=>!l.sheet).map(l=>l.href)")
        print('errores JS:',errs); print('globales ausentes:',falta); print('css sin cargar (excl. externos):',[f for f in fallos if f.startswith('file:')])
        await b.close(); sys.exit(1 if errs or falta else 0)
asyncio.run(main())
