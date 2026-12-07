"""F5 · verificación de un arreglo de marcado (solo nube, con Playwright): compara el DOM de dos construcciones del núcleo (antes/después del arreglo del
<div class="resultado-final"> del Cap. 13). Requisito: mismos elementos, en el mismo orden, a la misma profundidad (sin contar el recuadro); la ÚNICA diferencia admitida es
que los elementos de 13.14.6, 13.15 y 13.16 dejan de ser descendientes del recuadro, que pasa a envolver solo el h3 y el párrafo del «Resultado de este capítulo».
Uso: python3 verif_dom_resultado_final.py <antes.html> <despues.html>   (los dos junto a css/ y js/)"""
import asyncio, sys, pathlib
from playwright.async_api import async_playwright
JS = """()=>{const out=[];
 const boxEl=[...document.querySelectorAll('.resultado-final')].find(b=>/Tienes el framework completo de QA/.test(b.textContent));
 const w=(e,d)=>{ if(['SCRIPT','STYLE','LINK'].includes(e.tagName)) return;
   if(e!==boxEl){ out.push([e.tagName+(e.id?'#'+e.id:'')+'.'+(e.classList[0]||''), d, boxEl.contains(e) ? 1 : 0]); }
   for(const k of e.children) w(k, e===boxEl ? d : d+1); };
 for(const k of boxEl.parentElement.children) w(k,0); return {seq:out, kids:[...boxEl.children].map(k=>k.tagName+(k.id?'#'+k.id:''))}}"""
async def main(pre, post):
    async with async_playwright() as p:
        b = await p.chromium.launch(); r = {}
        for k, u in (("pre", pre), ("post", post)):
            pg = await b.new_page(viewport={"width": 1100, "height": 900}); await pg.route("**/*", lambda x: x.abort() if x.request.url.startswith("http") else x.continue_())
            await pg.goto(pathlib.Path(u).resolve().as_uri()); await pg.wait_for_timeout(700); r[k] = await pg.evaluate(JS)
        A, B = r["pre"]["seq"], r["post"]["seq"]; mal = 0; salen = 0
        print("elementos:", len(A), len(B)); mal += len(A) != len(B)
        for i, (a, c) in enumerate(zip(A, B)):
            if a[0] != c[0] or a[1] != c[1]: print("diferencia (firma o profundidad)", i, a, c); mal += 1; break
            if a[2] != c[2]:
                if (a[2], c[2]) == (1, 0): salen += 1
                else: print("pertenencia inesperada", i, a, c); mal += 1
        print("salen del recuadro:", salen, "| hijos del recuadro antes:", len(r["pre"]["kids"]), "→ después:", r["post"]["kids"])
        print("RESULTADO", "OK" if not mal else "DIFERENCIAS"); await b.close(); return mal
sys.exit(1 if asyncio.run(main(sys.argv[1], sys.argv[2])) else 0)
