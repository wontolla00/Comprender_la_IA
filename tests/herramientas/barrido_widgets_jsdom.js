// Barrido de widgets sin navegador (jsdom): pulsa todos los elementos interactivos de cada capítulo y lista excepciones.
// Uso: cd /tmp/jt && npm i jsdom && node <ruta>/barrido_widgets_jsdom.js <ruta>/index.html   (no dibuja canvas ni mide layout)
const {JSDOM,VirtualConsole}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync(process.argv[2]||'index.html','utf8');
let cur=[];const vc=new VirtualConsole();
const push=m=>{ if(/getContext|fillStyle|strokeStyle|canvas|Not implemented/i.test(m)) return cur.push('[canvas/jsdom] '+m.slice(0,60)); cur.push(m.slice(0,170))};
vc.on('jsdomError',e=>push('jsdomError: '+String(e.message||e)));vc.on('error',(...a)=>push('console.error: '+a.join(' ')));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'http://localhost/'});
const w=dom.window,d=w.document;
w.confirm=()=>false;w.alert=()=>{};w.prompt=()=>null;
setTimeout(()=>{
 const carga=cur.filter(x=>!x.startsWith('[canvas')).length;console.log('errores en carga (sin canvas):',carga);cur=[];
 const all=[...d.querySelectorAll('*')];
 const caps=all.filter(e=>/^cap\d+$/.test(e.id));
 const sel='[onclick],button,input,select,textarea,[role=button],summary';
 let tot=0;const resumen=[];
 caps.forEach((c,k)=>{
  const i0=all.indexOf(c),i1=k+1<caps.length?all.indexOf(caps[k+1]):all.length;
  const inter=all.slice(i0,i1).filter(e=>e.matches(sel)&&!e.closest('nav,.topbar,#toolbar'));
  const fall=[];let nreal=0;
  inter.forEach(e=>{const n0=cur.length;
   try{
    if(e.matches('input,textarea')){ if(['range','number'].includes(e.type)){e.value=e.max||e.value}else if(['checkbox','radio'].includes(e.type)){e.checked=!e.checked}else e.value='¡Hola Mundo! ñ á ¿?'; e.dispatchEvent(new w.Event('input',{bubbles:true}));e.dispatchEvent(new w.Event('change',{bubbles:true}))}
    else if(e.matches('select')){ if(e.options.length>1)e.selectedIndex=e.options.length-1; e.dispatchEvent(new w.Event('change',{bubbles:true}))}
    else e.dispatchEvent(new w.MouseEvent('click',{bubbles:true,cancelable:true}));
   }catch(x){cur.push('throw: '+x.message)}
   const nuevos=cur.slice(n0).filter(x=>!x.startsWith('[canvas'));
   if(nuevos.length){nreal+=nuevos.length;fall.push((e.id?'#'+e.id:e.tagName+'.'+String(e.className).slice(0,25))+' "'+(e.textContent||e.value||'').trim().slice(0,25)+'" => '+nuevos[0])}
  });
  tot+=inter.length;resumen.push([c.id,inter.length,nreal,fall.slice(0,4)]);
 });
 console.log('capítulos:',caps.length,'| elementos interactivos probados:',tot);
 resumen.forEach(r=>{if(r[2])console.log(r[0],'interactivos',r[1],'errores',r[2]),r[3].forEach(f=>console.log('   -',f))});
 console.log('capítulos sin errores:',resumen.filter(r=>!r[2]).map(r=>r[0]).join(' '));
 w.close();process.exit(0)},3000);
