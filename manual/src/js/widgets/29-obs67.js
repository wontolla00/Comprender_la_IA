
(function(){
  var root=document.getElementById('obs67'); if(!root) return;
  function hs(t){var x=5381,i;for(i=0;i<t.length;i++){x=((x<<5)+x+t.charCodeAt(i))>>>0;}return x.toString(16);}
  var V3=["Los registros de facturación se conservan 10 años.","Los registros de actividad se conservan 12 meses.","Las solicitudes de baja se tramitan en 30 dias.","Las copias de seguridad se guardan 35 días."];
  var V4=[V3[0],"Los registros de actividad se conservan 6 meses.","Las solicitudes de baja se tramitan en 30 días.",V3[3]];
  var C0=[
    {t:"La facturación se conserva 10 años.",f:0,ev:true,vive:true},
    {t:"Los registros de actividad duran 12 meses.",f:1,ev:true,vive:false,nuevo:"Los registros de actividad duran 6 meses."},
    {t:"Las bajas se resuelven en 30 días.",f:2,ev:true,vive:true},
    {t:"Las copias de seguridad se cifran con AES-256.",f:3,ev:false,vive:false}
  ];
  var src,ver,cl,comps,llam;
  function gran(){var r=root.querySelector('input[name=obs67g]:checked');return r?r.value:'frag';}
  function rec(c){return gran()==='frag'?hs(src[c.f]):hs(src.join('|'));}
  function reset(){
    src=V3.slice();ver='v3';comps=0;llam=0;
    cl=C0.map(function(c){return {t:c.t,f:c.f,ev:c.ev,vive:c.vive,nuevo:c.nuevo,st:c.ev?'ok':'unk',r:null,nt:'',falsa:false};});
    cl.forEach(function(c){if(c.ev)c.r=rec(c);});
    document.getElementById('obs67Cambia').disabled=false;
    document.getElementById('obs67Log').textContent='';
    draw();
  }
  var LAB={ok:'✓ Respaldada',old:'⏳ Obsoleta',bad:'✗ Alucinada',unk:'? No verificada'};
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;}
  function draw(){
    var S=document.getElementById('obs67Src');S.textContent='';
    document.getElementById('obs67SrcT').textContent='Fuente · política de retención · '+ver;
    src.forEach(function(t,i){
      var d=el('div','frag'+(t!==V3[i]?' chg':''),t);
      var sm=el('small','','fragmento '+(i+1)+' · huella '+hs(t)+(t!==V3[i]?' · cambió':''));d.appendChild(sm);S.appendChild(d);
    });
    var L=document.getElementById('obs67Cl');L.textContent='';
    cl.forEach(function(c,i){
      var d=el('div','cl '+c.st);
      d.appendChild(el('div','st',LAB[c.st]));
      d.appendChild(el('div','tx',c.t));
      d.appendChild(el('div','mt',c.r?('evidencia: fragmento '+(c.f+1)+' · recibo '+c.r):('evidencia citada: fragmento '+(c.f+1)+' · sin recibo')));
      if(c.nt)d.appendChild(el('div','nt',c.nt));
      if(c.st==='old'||c.st==='unk'){
        var b=el('button','sec',c.falsa?'Reescribir desde la fuente actual':'Verificar');
        b.type='button';b.addEventListener('click',function(){accion(i);});d.appendChild(b);
      }
      L.appendChild(d);
    });
    document.getElementById('obs67Cnt').textContent='Recibos comparados: '+comps+' · llamadas al modelo en la comprobación: '+llam;
  }
  function say(m){document.getElementById('obs67Log').textContent=m;}
  document.getElementById('obs67Cambia').addEventListener('click',function(){
    src=V4.slice();ver='v4';var n=0,k=0;
    cl.forEach(function(c){if(c.r!==null&&c.st==='ok'){k++;comps++;if(rec(c)!==c.r){c.st='old';c.nt='La fuente cambió. No se sabe aún si sigue siendo cierta.';n++;}}});
    this.disabled=true;
    say('Comprobación determinista: '+k+' recibos comparados, 0 llamadas al modelo, '+n+' afirmaciones marcadas como obsoletas. Ninguna se ha borrado ni se ha dado por falsa.');
    draw();
  });
  document.getElementById('obs67Reset').addEventListener('click',reset);
  root.querySelectorAll('input[name=obs67g]').forEach(function(r){r.addEventListener('change',reset);});
  function accion(i){
    var c=cl[i];
    if(!c.ev){c.st='bad';c.nt='Verificada: ninguna versión de la fuente dice esto. No está obsoleta: es una alucinación. Hay que retirarla y revisar cómo pasó la puerta.';say('Afirmación sin respaldo en ninguna versión de la fuente.');draw();return;}
    if(c.falsa){c.t=c.nuevo;c.st='ok';c.falsa=false;c.nt='';c.r=rec(c);say('Reescrita desde la fuente actual y con recibo nuevo.');draw();return;}
    if(c.vive){c.st='ok';c.nt='';c.r=rec(c);say('Verificada: sigue siendo cierta. Solo se renueva el recibo; el cambio en la fuente era cosmético o ajeno a esta afirmación.');draw();return;}
    c.falsa=true;c.nt='Verificada contra '+ver+': ya no es cierta (la fuente dice 6 meses). Sigue marcada hasta que se reescriba; no se corrige sola.';say('La marca de obsoleta estaba justificada: la afirmación quedó falsa.');draw();
  }
  reset();
})();
