
(function(){
 var root=document.getElementById('tsr68q-root');
 if(!root)return;
 var qs=function(s){return root.querySelector(s)};
 var stage=qs('#tsr68q-stage'),readout=qs('#tsr68q-readout'),spinBtn=qs('#tsr68q-spin'),addBtn=qs('#tsr68q-addAxis');
 var d=0,cells=[],seed=7,auto=true,dragging=false,last=null,rotX=58,rotZ=40;
 var ph=[{p1:1,p2:2}],growth=false,lock=false;

 function rnd(){seed=(seed*9301+49297)%233280;return seed/233280}
 function clamp01(v){return Math.max(0,Math.min(1,v))}
 function smooth(x,y,ch,b){var p=ph[b||0]||ph[0];
  return clamp01(.5+.47*Math.sin(x*.95+p.p1+ch*2.1)*Math.cos(y*.85+p.p2+ch*1.2))}
 function heat(v){return 'hsl('+Math.round(260-205*v)+','+Math.round(58+27*v)+'%,'+Math.round(16+46*v)+'%)'}
 var chBg=[
  function(v){return 'rgba(255,93,93,'+(.14+.82*v).toFixed(3)+')'},
  function(v){return 'rgba(94,234,146,'+(.14+.82*v).toFixed(3)+')'},
  function(v){return 'rgba(99,167,255,'+(.14+.82*v).toFixed(3)+')'}];
 var chSolid=['#ff5d5d','#5eea92','#63a7ff'];

 function mkdiv(cls,parent){var e=document.createElement('div');if(cls)e.className=cls;if(parent)parent.appendChild(e);return e}
 function caption(parent,html){var e=mkdiv('tsr68q-caption',parent);e.innerHTML=html;return e}
 function clearStage(){stage.innerHTML='';cells=[];readout.textContent='Pasa el cursor por una celda…'}

 function makeCell(parent,coordFn,valFn,colorFn,o){
  o=o||{};var size=o.size||34;
  var el=document.createElement('div');el.className='tsr68q-cell';
  el.style.width=el.style.height=size+'px';
  el.style.animationDelay=(o.delay||0)+'ms';
  var cur=valFn();
  function paint(){el.style.background=colorFn(cur);if(o.text)el.textContent=cur.toFixed(2)}
  paint();
  el.addEventListener('mouseenter',function(){
   readout.innerHTML=o.fmt?o.fmt(cur):'<code>'+coordFn()+'</code> = <b>'+cur.toFixed(2)+'</b>';
   el.classList.add('tsr68q-hot')});
  el.addEventListener('mouseleave',function(){el.classList.remove('tsr68q-hot')});
  cells.push({update:function(){cur=valFn();paint()}});
  parent.appendChild(el);return el;
 }

 function render0(){clearStage();
  var w=mkdiv('tsr68q-col',stage);
  caption(w,'Un único número, sin dimensiones que recorrer');
  var sc=makeCell(w,function(){return 'temperatura'},function(){return .2+rnd()*.8},heat,{size:140,text:true,delay:80});
  sc.classList.add('tsr68q-scalar');
  caption(w,'forma <code>()</code> · ndim 0 · para llegar al dato necesitas <b>0 índices</b>');
 }
 function render1(){clearStage();
  var w=mkdiv('tsr68q-col',stage);
  caption(w,'Una fila de números: el <b>embedding</b> de una palabra — 768 valores en fila (§2.1)');
  var row=mkdiv('tsr68q-row1',w);
  for(var i=0;i<12;i++)(function(i){makeCell(row,function(){return 'x['+i+']'},function(){return rnd()},heat,{size:40,delay:i*(growth?75:35)})})(i);
  var more=mkdiv('tsr68q-more',row);more.textContent='… +756 valores más';
  caption(w,'índices 0 … 767 · única dimensión → forma <code>(768,)</code>');
 }
 function render2(){clearStage();
  var w=mkdiv('tsr68q-col',stage);
  caption(w,'Una tabla: lote de frases, cada fila un embedding (<b>frases x dimensiones</b>)');
  var g=mkdiv('tsr68q-grid2',w);g.style.gridTemplateColumns='auto repeat(8,34px)';
  for(var r=0;r<4;r++){
   var lab=mkdiv('tsr68q-rowlab',g);lab.textContent='frase '+(r+1);
   if(growth){lab.classList.add('tsr68q-appears');lab.style.animationDelay=(r*340)+'ms'}
   for(var c=0;c<8;c++)(function(r,c){
    makeCell(g,function(){return 'X['+r+', '+c+']'},function(){return rnd()},heat,
     {size:34,delay:growth? r*340+c*18 : (r*8+c)*22})})(r,c);
  }
  caption(w,'cada fila = 1 embedding (aquí 8 dims de 768) → forma real <code>(n_frases, 768)</code>');
 }
 function pixel(parent,x,y,b,size,delay){
  var el=document.createElement('div');el.className='tsr68q-cell';
  el.style.width=el.style.height=size+'px';el.style.animationDelay=delay+'ms';
  function update(){
   var rgb=[0,1,2].map(function(ch){return smooth(x,y,ch,b)});
   el.style.background='rgb('+rgb.map(function(v){return Math.round(v*255)}).join(',')+')';
   el._t='píxel ['+y+', '+x+'] → rgb('+rgb.map(function(v){return Math.round(v*255)}).join(', ')+')';
  }
  update();
  el.addEventListener('mouseenter',function(){readout.textContent=el._t;el.classList.add('tsr68q-hot')});
  el.addEventListener('mouseleave',function(){el.classList.remove('tsr68q-hot')});
  cells.push({update:update});parent.appendChild(el);
 }
 function render3(){clearStage();
  ph=[{p1:rnd()*6.3,p2:rnd()*6.3}];
  var w=mkdiv('tsr68q-flex3',stage);
  var sw=mkdiv('tsr68q-scenewrap',w);var sc=mkdiv('tsr68q-scene',sw);
  for(var ch=0;ch<3;ch++){(function(ch){
   var L=mkdiv('tsr68q-layer',sc);
   L.style.gridTemplateColumns='repeat(6,26px)';
   L.style.transform='translate(-50%,-50%) translateZ('+((1-ch)*46)+'px)';
   L.style.boxShadow='0 0 0 1px '+chSolid[ch]+'55, 0 26px 60px rgba(0,0,0,.55)';
   if(growth){L.classList.add('tsr68q-appears');L.style.animationDelay=(ch*450)+'ms'}
   for(var y=0;y<6;y++)for(var x=0;x<6;x++)(function(y,x){
    makeCell(L,function(){return 'img['+ch+', '+y+', '+x+']'},function(){return smooth(x,y,ch,0)},chBg[ch],
     {size:26,delay:growth? ch*450+(y*6+x)*9 : (ch*36+y*6+x)*7})})(y,x);
  })(ch)}
  var side=mkdiv('tsr68q-side3',w);
  if(growth){side.classList.add('tsr68q-appears');side.style.animationDelay='1500ms'}
  var t=mkdiv('tsr68q-minititle',side);t.textContent='los 3 canales juntos → una imagen';
  var comp=mkdiv('tsr68q-comp',side);comp.style.gridTemplateColumns='repeat(6,22px)';
  for(var y2=0;y2<6;y2++)for(var x2=0;x2<6;x2++)pixel(comp,x2,y2,0,22,(y2*6+x2)*8);
  var lg=mkdiv('tsr68q-legend',side);
  lg.innerHTML=['R','G','B'].map(function(n,i){return '<span><i class="tsr68q-legenddot" style="background:'+chSolid[i]+'"></i>'+n+' · canal '+i+'</span>'}).join('');
  var note=mkdiv('tsr68q-minititle',side);note.innerHTML='cada capa es una matriz (6×6);<br>apiladas forman <code>(3, 6, 6)</code>';
 }
 function render4(){clearStage();
  ph=[0,1].map(function(){return {p1:rnd()*6.3,p2:rnd()*6.3}});
  var w=mkdiv('tsr68q-col4',stage);
  caption(w,'Un <b>lote de imágenes</b>: la misma pila 3D repetida — forma <code>(2, 3, 5, 5)</code> = lote × canales × alto × ancho');
  var row=mkdiv('tsr68q-row4',w);
  for(var b=0;b<2;b++){(function(b){
   var it=mkdiv('tsr68q-item4',row);
   if(growth){it.classList.add('tsr68q-appears');it.style.animationDelay=(b*650)+'ms'}
   var sw=mkdiv('tsr68q-scenewrap tsr68q-small',it);var sc=mkdiv('tsr68q-scene',sw);
   for(var ch=0;ch<3;ch++){(function(ch){
    var L=mkdiv('tsr68q-layer',sc);
    L.style.gridTemplateColumns='repeat(5,18px)';
    L.style.transform='translate(-50%,-50%) translateZ('+((1-ch)*30)+'px)';
    L.style.boxShadow='0 0 0 1px '+chSolid[ch]+'55, 0 18px 40px rgba(0,0,0,.5)';
    for(var y=0;y<5;y++)for(var x=0;x<5;x++)(function(y,x){
     makeCell(L,function(){return 'T['+b+', '+ch+', '+y+', '+x+']'},function(){return smooth(x,y,ch,b)},chBg[ch],
      {size:18,delay:growth? b*650+ch*140+(y*5+x)*4 : b*75+ch*25+(y*5+x)*5})})(y,x);
   })(ch)}
   var tag=mkdiv('tsr68q-tag',it);tag.innerHTML='imagen '+b+' · <code>T['+b+', :, :, :]</code>';
  })(b)}
  var kv=mkdiv('tsr68q-kvnote',w);
  if(growth){kv.classList.add('tsr68q-appears');kv.style.animationDelay='1400ms'}
  kv.innerHTML='¿Y más dimensiones? A partir de aquí pueden aparecer más ejes: 5D, 6D, etc. La <b>KV cache</b> (§5.5c) hace justo eso: <code>(capas, cabezas, lote, seq, dim)</code>. El objeto es el mismo; solo crece la lista de índices.';
 }

 var META=[
  {shape:'( )',ndim:'ndim = 0',el:'1 elemento',
   desc:'Un número suelto. <b>temperatura = 0.7</b>. Sin dimensiones que recorrer.',
   extra:'Es el caso límite: un tensor sin ejes.'},
  {shape:'(768,)',ndim:'ndim = 1',el:'768 elementos',
   desc:'Una fila de números. El <b>embedding de una palabra</b>: 768 valores en fila (§2.1).',
   extra:'Se localiza con 1 índice: <code>x[i]</code>.'},
  {shape:'(frases, 768)',ndim:'ndim = 2',el:'n_frases × 768',
   desc:'Una tabla. Un <b>lote de frases</b>, cada fila un embedding: (frases × dimensiones).',
   extra:'Se localiza con 2 índices: <code>X[frase, dim]</code>.'},
  {shape:'(3, 6, 6)',ndim:'ndim = 3',el:'3 × 6 × 6 = 108',
   desc:'Tablas apiladas. Una <b>imagen</b>: cada canal R, G, B es una matriz que se apila en la tercera dimensión.',
   extra:'Se localiza con 3 índices: <code>img[canal, fila, col]</code>.'},
  {shape:'(2, 3, 5, 5)',ndim:'ndim = 4',el:'2 × 3 × 5 × 5 = 150',
   desc:'Un <b>lote de imágenes</b>: (lote × canales × alto × ancho). A partir de aquí pueden aparecer más ejes: 5D, 6D, etc.',
   extra:'Se localiza con 4 índices: <code>T[b, c, y, x]</code> — y la idea sigue valiendo para 5, 6 o más.'}
 ];
 function updateInfo(){var m=META[d];
  qs('#tsr68q-shape').textContent=m.shape;qs('#tsr68q-ndim').textContent=m.ndim;qs('#tsr68q-elems').textContent=m.el;
  qs('#tsr68q-desc').innerHTML=m.desc;qs('#tsr68q-extra').innerHTML=m.extra;
  spinBtn.style.display=d>=3?'':'none'}
 function updateAddBtn(){addBtn.textContent=d<4?'Añadir un eje':'Volver a 0D'}

 var GROWTXT=[
  '↺ Sin ejes: vuelve a haber un único número',
  '＋1 eje → el número se estira en una fila · 1 índice',
  '＋1 eje → la fila se repite en vertical · 2 índices',
  '＋1 eje → la tabla se apila en profundidad · 3 índices',
  '＋1 eje → la pila se repite en un lote · 4 índices'
 ];
 function banner(t){var b=document.createElement('div');b.className='tsr68q-banner';
  b.textContent=t;stage.appendChild(b);setTimeout(function(){b.remove()},2900)}

 var build=[render0,render1,render2,render3,render4];
 function setD(n,g){if(lock)return;lock=true;growth=!!g;d=n;
  root.querySelectorAll('.tsr68q-tabs button').forEach(function(b,i){b.classList.toggle('tsr68q-active',i===n)});
  stage.classList.add('tsr68q-swap');
  setTimeout(function(){build[n]();updateInfo();updateAddBtn();stage.classList.remove('tsr68q-swap');
   if(growth)banner(GROWTXT[n]);lock=false},340)}

 root.querySelectorAll('.tsr68q-tabs button').forEach(function(b){b.addEventListener('click',function(){setD(+b.dataset.d,false)})});
 addBtn.addEventListener('click',function(){setD(d<4?d+1:0,true)});

 qs('#tsr68q-regen').addEventListener('click',function(){
  seed=Math.floor(Math.random()*233280);
  if(d>=3)ph=ph.map(function(){return {p1:rnd()*6.3,p2:rnd()*6.3}});
  cells.forEach(function(c){c.update()})});
 spinBtn.addEventListener('click',function(){auto=!auto;spinBtn.textContent=auto?'Pausar giro':'Girar'});

 stage.addEventListener('pointerdown',function(e){
  var sw=e.target.closest('.tsr68q-scenewrap');if(!sw)return;
  dragging=true;last=[e.clientX,e.clientY];
  try{sw.setPointerCapture(e.pointerId)}catch(_){}});
 root.addEventListener('pointermove',function(e){
  if(!dragging)return;
  rotZ+=(e.clientX-last[0])*.35;
  rotX=Math.max(15,Math.min(85,rotX-(e.clientY-last[1])*.3));
  last=[e.clientX,e.clientY]});
 window.addEventListener('pointerup',function(){dragging=false});

 (function tick(){
  if(auto&&!dragging)rotZ+=.12;
  root.querySelectorAll('.tsr68q-scene').forEach(function(s){
   s.style.transform='rotateX('+rotX+'deg) rotateZ('+rotZ+'deg)'});
  if(document.body.contains(root))requestAnimationFrame(tick);
 })();

 setD(0,false);
})();
