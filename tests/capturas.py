"""Capturas y huellas de estilo del manual (§9.7). Uso:
   python -I tests/capturas.py --src index.html --out tests/baseline/v189
Genera, por combinación (escritorio/móvil x claro/oscuro): PNG de cada widget raíz y de la
cabecera de cada h1, y un JSON con una huella (hash) de los estilos computados por zona.
No necesita red: las peticiones externas se abortan para que el resultado sea determinista."""
import asyncio, argparse, json, hashlib, pathlib, sys
from playwright.async_api import async_playwright

JS_ROOTS = r'''()=>{
  const styles=[...document.querySelectorAll('style')].slice(1,27).map(s=>s.textContent).join('\n');
  const ids=[...new Set([...styles.matchAll(/#([A-Za-z][\w-]*)/g)].map(m=>m[1]))];
  return ids.filter(i=>document.getElementById(i));
}'''
JS_H1 = r'''()=>[...document.querySelectorAll('h1, h2.h1')].map((h,i)=>{h.setAttribute('data-cap',i);return (h.id||'')+'|'+h.textContent.trim().slice(0,50)})'''
JS_FP = r'''(sel)=>{
  const props=['color','background-color','font-size','font-weight','font-family','line-height','margin-top','margin-bottom','padding-top','padding-left','border-top-width','border-top-color','display','width','height','opacity','text-align'];
  const el=document.querySelector(sel); if(!el) return null;
  let out=[]; const all=[el,...el.querySelectorAll('*')];
  for(const e of all){if(['STYLE','LINK','SCRIPT'].includes(e.tagName)) continue; const cs=getComputedStyle(e); out.push(((e.tagName==='H2'&&e.classList.contains('h1'))?'H1':e.tagName)+':'+props.map(p=>cs.getPropertyValue(p)).join('|'));}
  return out.join('\n');
}'''
VIEWS={'desk':{'width':1280,'height':900},'mov':{'width':390,'height':844}}

async def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--src',required=True); ap.add_argument('--out',required=True)
    ap.add_argument('--views',default='desk,mov'); ap.add_argument('--temas',default='claro,oscuro')
    ap.add_argument('--no-img',action='store_true'); ap.add_argument('--ocultar',help='selector CSS a ocultar (elementos añadidos a propósito en una fase)'); ap.add_argument('--base',help='huellas.json de referencia: usa sus widgets raíz (necesario cuando el CSS ya no es inline)'); a=ap.parse_args()
    out=pathlib.Path(a.out); out.mkdir(parents=True,exist_ok=True)
    fps={}; errores={}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for v in a.views.split(','):
            for tema in a.temas.split(','):
                ctx=await b.new_context(viewport=VIEWS[v],device_scale_factor=1)
                pg=await ctx.new_page(); errs=[]
                pg.on('pageerror',lambda e:errs.append('pageerror: '+str(e)))
                pg.on('console',lambda m:errs.append('console.error: '+m.text) if m.type=='error' and 'ERR_' not in m.text else None)
                await ctx.route('**/*',lambda r: r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
                await pg.goto('file://'+str(pathlib.Path(a.src).resolve()),wait_until='load'); await pg.wait_for_timeout(1200)
                if a.ocultar: await pg.add_style_tag(content=a.ocultar+'{display:none!important}')
                if tema=='oscuro':
                    await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.includes('🌙')); if(b) b.click();}")
                    await pg.wait_for_timeout(300)
                cls=await pg.evaluate('document.body.className')
                key=f'{v}-{tema}'
                roots=[k[5:] for k in json.load(open(a.base))[key] if k.startswith('root:')] if a.base else await pg.evaluate(JS_ROOTS); h1s=await pg.evaluate(JS_H1)
                fps[key]={'bodyClass':cls}; n=0
                for rid in roots:
                    sel='#'+rid
                    fp=await pg.evaluate(JS_FP,sel)
                    if fp is None: continue
                    fps[key]['root:'+rid]=hashlib.sha256(fp.encode()).hexdigest()[:16]
                    if not a.no_img:
                        el=await pg.query_selector(sel)
                        bb=await el.bounding_box() if el else None
                        if bb and bb['width']>0 and bb['height']>0:
                            await pg.evaluate('(s)=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-10)}',sel)
                            bb=await el.bounding_box(); vh=VIEWS[v]['height']
                            try:
                                await pg.screenshot(path=str(out/f'{key}__root_{rid}.png'),clip={'x':max(0,bb['x']),'y':max(0,bb['y']),'width':min(bb['width'],VIEWS[v]['width']),'height':min(bb['height'],vh-max(0,bb['y']))}); n+=1
                            except Exception as e: errs.append(f'captura {rid}: {e}')
                for i,lab in enumerate(h1s):
                    fp=await pg.evaluate(JS_FP,f'[data-cap="{i}"]')
                    fps[key][f'h1:{i}:{lab}']=hashlib.sha256((fp or '').encode()).hexdigest()[:16]
                    if not a.no_img:
                        el=await pg.query_selector(f'[data-cap="{i}"]'); bb=await el.bounding_box()
                        if bb:
                            await pg.evaluate('(s)=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-20)}',f'[data-cap="{i}"]')
                            try:
                                await pg.screenshot(path=str(out/f'{key}__h1_{i:02d}.png')); n+=1
                            except Exception as e: errs.append(f'captura h1 {i}: {e}')
                errores[key]=errs
                print(key,'body.class=',repr(cls),'roots',len(roots),'h1',len(h1s),'imgs',n,'errores',len(errs),flush=True)
                await ctx.close()
        await b.close()
    (out/'huellas.json').write_text(json.dumps(fps,ensure_ascii=False,indent=1),encoding='utf-8')
    (out/'errores.json').write_text(json.dumps(errores,ensure_ascii=False,indent=1),encoding='utf-8')
asyncio.run(main())
