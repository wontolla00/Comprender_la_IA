
(function(){
  var S={arch:'rec',r:95,N:5,D:3,k:3,c:0.05,err:null},nodes=[];
  var $=function(id){return document.getElementById(id)};
  function build(){nodes=[];
    if(S.arch==='lin'){for(var i=0;i<S.N;i++)nodes.push({id:i,parent:i?i-1:null,children:[]});}
    else{var id=0;(function rec(d,p){var me=id++;nodes.push({id:me,parent:p,children:[]});
      if(d<S.D)for(var j=0;j<S.k;j++){rec(d+1,me);nodes[me].children.push(nodes.length-1);}})(0,null);}
    if(S.err!==null&&S.err>=nodes.length)S.err=null;}
  function desc(id,out){nodes[id].children.forEach(function(c){out[c]=1;desc(c,out)});return out}
  function render(){build();
    var af={},up={};
    if(S.err!==null){af=desc(S.err,{});var a=nodes[S.err].parent;while(a!==null){up[a]=1;a=nodes[a].parent;}}
    var btn=function(n){var c=S.err===n.id?'fallo':af[n.id]?'derivado':up[n.id]?'sint':'';
      return '<button class="nodo '+c+'" data-id="'+n.id+'" aria-label="nodo '+n.id+'"></button>'};
    var html;
    if(S.arch==='lin'){html='<div class="fila">'+nodes.map(btn).join('<span class="arr">→</span>')+'</div>';}
    else{var rec2=function(id){var n=nodes[id];return '<div class="rama">'+btn(n)+
      (n.children.length?'<div class="hijos">'+n.children.map(rec2).join('')+'</div>':'')+'</div>'};
      html=rec2(0);}
    $('arbZona').innerHTML=html;
    var calls=nodes.length,cost=calls*S.c,p=Math.pow(S.r/100,calls);
    $('arbCalls').textContent=calls;
    $('arbCost').textContent=cost<1?cost.toFixed(2)+' €':cost.toFixed(0)+' €';
    $('arbP').textContent=(p*100).toFixed(1)+'%';
    if(S.arch==='rec'){$('arbEqW').style.display='';$('arbEq').textContent=(S.D+1)+' llamadas · '+((S.D+1)*S.c).toFixed(2)+' €';}
    else $('arbEqW').style.display='none';
    var v;
    if(S.err===null)v='Haz clic en un nodo: en la cadena el error contamina todo lo posterior; en el árbol, su subárbol entero y todas las síntesis hasta la raíz.';
    else if(S.arch==='lin')v='Error en el paso '+(S.err+1)+' de '+S.N+': todos los pasos posteriores construyen sobre una premisa falsa. El output final queda contaminado.';
    else if(S.err===0)v='Error en la RAÍZ: el 100% del árbol queda contaminado a la vez. Ninguna rama, por bien que se ejecute, puede recuperar un objetivo mal descompuesto. Este es el riesgo que el pipeline lineal no tiene.';
    else v='Error en un nodo intermedio/hoja: contamina su subárbol (derivados) y cada síntesis ascendente hasta la raíz. El output final integra el error.';
    $('arbVered').textContent=v;}
  $('arbZona').addEventListener('click',function(e){var b=e.target.closest('.nodo');if(!b)return;
    var id=+b.getAttribute('data-id');S.err=(S.err===id)?null:id;render();});
  function seg(lin){S.arch=lin?'lin':'rec';S.err=null;
    $('arbLin').classList.toggle('on',lin);$('arbRec').classList.toggle('on',!lin);
    $('arbNw').style.display=lin?'':'none';$('arbDw').style.display=lin?'none':'';$('arbKw').style.display=lin?'none':'';render();}
  $('arbLin').onclick=function(){seg(true)};$('arbRec').onclick=function(){seg(false)};
  $('arbR').oninput=function(){S.r=+this.value;$('arbRv').textContent=S.r+'%';render()};
  $('arbN').oninput=function(){S.N=+this.value;$('arbNv').textContent=S.N;render()};
  $('arbD').oninput=function(){S.D=+this.value;$('arbDv').textContent=S.D;render()};
  $('arbK').oninput=function(){S.k=+this.value;$('arbKv').textContent=S.k;render()};
  $('arbC').onchange=function(){S.c=+this.value;render()};
  render();
})();
