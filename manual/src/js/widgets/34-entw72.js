
(function(){
var root=document.getElementById('entw72');
var pEl=root.querySelector('#ew72p'), nEl=root.querySelector('#ew72n'), cEl=root.querySelector('#ew72c');
var pVal=root.querySelector('#ew72p-val'), nVal=root.querySelector('#ew72n-val'), cVal=root.querySelector('#ew72c-val');
var barsEl=root.querySelector('#ew72bars'), formulaEl=root.querySelector('#ew72formula');
var kIdeal=root.querySelector('#ew72k-ideal'), kReal=root.querySelector('#ew72k-real'), kLoss=root.querySelector('#ew72k-loss'), warnEl=root.querySelector('#ew72warn');
function calc(p,n,c){
  var ideal=Math.pow(p,n);
  var p_ef=Math.max(0.05, p - c*(1-p));
  var real=p*Math.pow(p_ef, n-1);
  return {ideal:ideal,real:real,p_ef:p_ef};
}
function render(){
  var p=pEl.value/100, n=parseInt(nEl.value), c=parseFloat(cEl.value);
  pVal.textContent=pEl.value+'%'; nVal.textContent=n; cVal.textContent=c.toFixed(1);
  var r=calc(p,n,c), ideal=r.ideal, real=r.real;
  kIdeal.textContent=(ideal*100).toFixed(1)+'%'; kReal.textContent=(real*100).toFixed(1)+'%'; kLoss.textContent=((ideal-real)*100).toFixed(1)+' pts';
  formulaEl.textContent='p='+p.toFixed(2)+' n='+n+' c='+c.toFixed(1)+' | ideal='+ideal.toFixed(4)+' | real='+real.toFixed(4)+(c===0?' (c=0 → real=ideal ✔)':'');
  var cls='warn-box ', txt='';
  if(real>=0.9){cls+='blue'; txt='Bajo riesgo (modelo simplificado). No usar como cálculo real.';}
  else if(real>=0.75){cls+='yellow'; txt='Medio: necesitas golden + HITL. Evita 4º agente.';}
  else{cls+='red'; txt='Muy alto: rediseña a patrón sándwich (Cap.10.5).';}
  warnEl.className=cls; warnEl.textContent=txt;
  barsEl.innerHTML='';
  for(var i=1;i<=10;i++){
    var ri=calc(p,i,c), hI=Math.max(6, ri.ideal*180), hR=Math.max(6, ri.real*180);
    var div=document.createElement('div'); div.className='bar';
    div.innerHTML='<div class="bar-track"><div class="bar-fill indep" style="height:'+hI+'px"></div><div class="bar-fill real" style="height:'+hR+'px"></div></div><div style="font-size:.7rem;font-weight:700">'+i+' ag.</div><div style="font-family:monospace;font-size:.72rem">'+(ri.real*100).toFixed(0)+'%</div>';
    div.style.cursor='pointer';
    (function(idx){div.onclick=function(){nEl.value=idx; render();};})(i);
    barsEl.appendChild(div);
  }
}
pEl.oninput=render; nEl.oninput=render; cEl.oninput=render; render();
})();
