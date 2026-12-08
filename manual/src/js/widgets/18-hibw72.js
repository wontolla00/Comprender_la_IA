
(function(){
var docs=[
{id:1,t:'Crisis 2008 colapso económico',b:{'crisis financiera':0.95,'F-17 reemplazado':0.05,'SBI MF':0.02,'teletrabajo marzo':0.01},v:{'crisis financiera':0.88,'F-17 reemplazado':0.1,'SBI MF':0.05,'teletrabajo marzo':0.2},s:'...colapso económico y recesión...'},
{id:2,t:'Formulario F-17 obsoleto',b:{'crisis financiera':0.05,'F-17 reemplazado':0.98,'SBI MF':0.01,'teletrabajo marzo':0.02},v:{'crisis financiera':0.1,'F-17 reemplazado':0.6,'SBI MF':0.02,'teletrabajo marzo':0.05},s:'F-17 reemplazado por G-03'},
{id:3,t:'SBI MF = SBI Funds Management',b:{'crisis financiera':0.01,'F-17 reemplazado':0.02,'SBI MF':0.97,'teletrabajo marzo':0.01},v:{'crisis financiera':0.05,'F-17 reemplazado':0.05,'SBI MF':0.85,'teletrabajo marzo':0.01},s:'Resolución entidades'},
{id:4,t:'Recesión y colapso mercado',b:{'crisis financiera':0.1,'F-17 reemplazado':0.02,'SBI MF':0.01,'teletrabajo marzo':0.05},v:{'crisis financiera':0.92,'F-17 reemplazado':0.05,'SBI MF':0.02,'teletrabajo marzo':0.1},s:'...crisis del crédito...'},
{id:5,t:'Política teletrabajo marzo 2026',b:{'crisis financiera':0.02,'F-17 reemplazado':0.03,'SBI MF':0.01,'teletrabajo marzo':0.9},v:{'crisis financiera':0.15,'F-17 reemplazado':0.05,'SBI MF':0.01,'teletrabajo marzo':0.88},s:'3 días teletrabajo'}
];
var root=document.getElementById('hibw72');
var qEl=root.querySelector('#hw72q'), aEl=root.querySelector('#hw72alpha'), av=root.querySelector('#hw72av');
var mode='ponderada';
function rrfScore(doc, q, k){
  k = k||60;
  var byB=docs.slice().sort(function(a,b){return (b.b[q]||0)-(a.b[q]||0)});
  var byV=docs.slice().sort(function(a,b){return (b.v[q]||0)-(a.v[q]||0)});
  var rankB=byB.findIndex(function(d){return d.id===doc.id})+1;
  var rankV=byV.findIndex(function(d){return d.id===doc.id})+1;
  return 1/(k+rankB) + 1/(k+rankV);
}
function render(){
  var q=qEl.value, alpha=parseFloat(aEl.value);
  av.textContent=alpha.toFixed(2);
  var byB=docs.slice().sort(function(a,b){return (b.b[q]||0)-(a.b[q]||0)});
  var byV=docs.slice().sort(function(a,b){return (b.v[q]||0)-(a.v[q]||0)});
  root.querySelector('#hw72l1').innerHTML=byB.slice(0,5).map(function(d){return '<div class="doc '+(d.b[q]>0.5?'hit':'')+'"><span class="score">'+(d.b[q]||0).toFixed(2)+'</span><b>'+d.t+'</b><br><span style="color:#64748b">'+d.s+'</span></div>';}).join('');
  root.querySelector('#hw72l2').innerHTML=byV.slice(0,5).map(function(d){return '<div class="doc '+(d.v[q]>0.5?'hit':'')+'"><span class="score">'+(d.v[q]||0).toFixed(2)+'</span><b>'+d.t+'</b><br><span style="color:#64748b">'+d.s+'</span></div>';}).join('');
  if(mode==='ponderada'){
    var scored=docs.map(function(d){var b=d.b[q]||0,v=d.v[q]||0,h=alpha*v+(1-alpha)*b; return Object.assign({},d,{h:h});}).sort(function(a,b){return b.h-a.h});
    root.querySelector('#hw72hybrid-title').textContent='⭐ Híbrido ponderada h=α·v+(1-α)·b';
    root.querySelector('#hw72l3').innerHTML=scored.slice(0,5).map(function(d,i){return '<div class="doc hit"><span class="score">'+d.h.toFixed(2)+' #'+(i+1)+'</span><b>'+d.t+'</b><br><span style="color:#64748b">'+d.s+'</span></div>';}).join('');
  } else {
    var scored2=docs.map(function(d){var r=rrfScore(d,q); return Object.assign({},d,{r:r});}).sort(function(a,b){return b.r-a.r});
    root.querySelector('#hw72hybrid-title').textContent='⭐ Híbrido RRF real Σ 1/(60+rank)';
    root.querySelector('#hw72l3').innerHTML=scored2.slice(0,5).map(function(d,i){return '<div class="doc hit"><span class="score">'+d.r.toFixed(4)+' #'+(i+1)+'</span><b>'+d.t+'</b><br><span style="color:#64748b">'+d.s+'</span><br><span style="font-size:.68rem;color:#64748b">RRF no usa scores, solo ranks</span></div>';}).join('');
  }
}
qEl.onchange=render; aEl.oninput=render;
root.querySelector('#hw72tab-p').onclick=function(){mode='ponderada'; root.querySelector('#hw72tab-p').classList.add('active'); root.querySelector('#hw72tab-r').classList.remove('active'); render();};
root.querySelector('#hw72tab-r').onclick=function(){mode='rrf'; root.querySelector('#hw72tab-r').classList.add('active'); root.querySelector('#hw72tab-p').classList.remove('active'); render();};
render();
})();
