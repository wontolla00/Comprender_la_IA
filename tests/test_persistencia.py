"""§9.6 (F4; usa la pregunta 2 de quiz-cap1 porque las opciones de la pregunta 1 tienen un error de sintaxis ya presente en v189): modo, tema, quiz, checklists y progreso se guardan y sobreviven a recargar; 'borrar mi progreso' lo limpia;
sin localStorage el manual funciona sin errores. Uso: python -I tests/test_persistencia.py ruta/index.html"""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright
URL = 'file://' + str(pathlib.Path(sys.argv[1]).resolve())
fallos = []
def chk(c, msg):
    print(('ok   ' if c else 'FALLA'), msg)
    if not c: fallos.append(msg)
async def nuevo(b, bloquear=False):
    ctx = await b.new_context(viewport={'width': 1280, 'height': 900}); errs = []
    await ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:')) else r.abort())
    if bloquear: await ctx.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('bloqueado')}})")
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'ERR_' not in m.text else None)
    return ctx, pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx, pg, errs = await nuevo(b)
        await pg.goto(URL); await pg.wait_for_timeout(1000)
        chk(await pg.evaluate('ManualAlmacen.disponible'), 'localStorage disponible')
        chk((await pg.inner_text('#btn-modo')).endswith('Núcleo'), 'por defecto: modo núcleo')
        await pg.click('#btn-modo'); await pg.evaluate("document.querySelector('.topbar button[aria-label]').click()")
        await pg.evaluate("document.querySelectorAll('#quiz-cap1 .quiz-opts')[1].querySelector('.quiz-opt').click()")
        await pg.evaluate("document.getElementById('cb-1').click()")
        await pg.evaluate("document.querySelector('.check-box') && document.querySelector('.check-box').click()")
        y = await pg.evaluate("(()=>{const c=[...document.querySelectorAll('.chapter-header[id]')][5];return c.getBoundingClientRect().top+scrollY+400})()")
        await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(1200)
        k = await pg.evaluate("Object.fromEntries(Object.keys(localStorage).filter(x=>x.startsWith('manual.')).map(x=>[x,localStorage.getItem(x)]))")
        print('claves:', {a: v[:70] for a, v in k.items()})
        for c in ('manual.modo', 'manual.tema', 'manual.quiz', 'manual.checklists', 'manual.progreso'): chk(c in k, 'guardado ' + c)
        await pg.reload(); await pg.wait_for_timeout(1200)
        chk((await pg.inner_text('#btn-modo')).endswith('Completo'), 'tras recargar: modo completo')
        chk(await pg.evaluate("document.body.classList.contains('dark')"), 'tras recargar: tema oscuro')
        chk(await pg.evaluate("document.querySelectorAll('#quiz-cap1 .quiz-opts')[1].querySelector('.quiz-opt').disabled && !!document.querySelector('#quiz-cap1 .q-correct, #quiz-cap1 .q-wrong')"), 'tras recargar: quiz marcado')
        chk(await pg.evaluate("document.getElementById('cb-1').checked"), 'tras recargar: casilla marcada')
        chk(await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('manual.progreso'))).length>0"), 'tras recargar: progreso conservado')
        print('estado:', await pg.inner_text('#progreso-estado'))
        await pg.click('#btn-borrar-progreso'); chk('Seguro' in await pg.inner_text('#btn-borrar-progreso'), 'borrar pide confirmación')
        async with pg.expect_navigation(): await pg.click('#btn-borrar-progreso')
        await pg.wait_for_timeout(1000)
        chk(await pg.evaluate("Object.keys(localStorage).filter(x=>x.startsWith('manual.')).length===0"), 'borrado: sin claves manual.*')
        chk((await pg.inner_text('#btn-modo')).endswith('Núcleo') and not await pg.evaluate("document.body.classList.contains('dark')"), 'borrado: vuelve a núcleo y claro')
        chk(not errs, f'sin errores JS {errs[:2]}'); await ctx.close()
        ctx, pg, errs = await nuevo(b, True); await pg.goto(URL); await pg.wait_for_timeout(1000)
        chk(not await pg.evaluate('ManualAlmacen.disponible'), 'sin localStorage: degrada (no disponible)')
        await pg.click('#btn-modo'); await pg.evaluate("document.querySelector('.topbar button[aria-label]').click()"); await pg.evaluate("document.querySelectorAll('#quiz-cap1 .quiz-opts')[1].querySelector('.quiz-opt').click()")
        chk((await pg.inner_text('#btn-modo')).endswith('Completo') and await pg.evaluate("document.body.classList.contains('dark')"), 'sin localStorage: modo y tema siguen funcionando')
        print('estado:', await pg.inner_text('#progreso-estado')); chk(not errs, f'sin localStorage: sin errores JS {errs[:2]}')
        await b.close()
    sys.exit(1 if fallos else 0)
asyncio.run(main())
