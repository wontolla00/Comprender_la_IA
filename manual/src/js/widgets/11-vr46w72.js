
(function(){
var root=document.getElementById('vr46w72');
var levels=[
 {id:'bajo',title:'✅ RIESGO BAJO',verif:'Alta (inmediata)',rev:'Total',color:'bajo',ctrl:'Monitorización básica, logs estándar',ex:'FAQ, búsqueda interna, recomendaciones de contenido, resúmenes internos'},
 {id:'medio',title:'⚠️ RIESGO MEDIO',verif:'Media (experto)',rev:'Parcial',color:'medio',ctrl:'Golden dataset, evaluación periódica, revisión de casos límite',ex:'Asistentes internos, scoring de riesgo básico, optimización de precios'},
 {id:'alto',title:'🛑 ALTO — no automatizar la decisión',verif:'Baja o imposible',rev:'Irreversible',color:'alto',ctrl:'No automatizar la decisión. IA como apoyo; decisión final humana siempre.',ex:'Selección de personal con impacto, crédito hipotecario, diagnóstico médico final, justicia penal'}
];
var cases=[
 {t:'Chatbot FAQ vacaciones',lvl:'bajo'},
 {t:'Recomendador de cursos internos',lvl:'bajo'},
 {t:'Resumen de contrato interno',lvl:'bajo'},
 {t:'Asistente de redacción de emails',lvl:'medio'},
 {t:'Scoring de crédito básico (pre-filtro)',lvl:'medio'},
 {t:'Selección de personal (screening CV)',lvl:'medio'},
 {t:'Aprobación de crédito hipotecario',lvl:'alto'},
 {t:'Diagnóstico médico final',lvl:'alto'},
 {t:'Justicia penal',lvl:'alto'}
];
var active='bajo';
var levelsEl=root.querySelector('#vr46w72levels'), poolEl=root.querySelector('#vr46w72pool'), detailEl=root.querySelector('#vr46w72detail');
function renderLevels(){
 levelsEl.innerHTML='';
 levels.forEach(function(l){
  var d=document.createElement('div'); d.className='level '+l.color+(active===l.id?' active':'');
  d.innerHTML='<h3>'+l.title+'</h3><div class="meta"><b>Verificabilidad:</b> '+l.verif+' · <b>Reversibilidad:</b> '+l.rev+'<br><b>Control mínimo:</b> '+l.ctrl+'<br><b>Ejemplos:</b> '+l.ex+'</div><div style="margin-top:6px">'+cases.filter(function(c){return c.lvl===l.id;}).map(function(c){return '<span class="tag">'+c.t+'</span>';}).join('')+'</div>';
  d.onclick=function(){active=l.id; renderLevels(); showDetail(l);};
  levelsEl.appendChild(d);
 });
}
function renderPool(){
 poolEl.innerHTML='';
 cases.forEach(function(c){
  var d=document.createElement('div'); d.className='case';
  d.innerHTML='<b>'+c.t+'</b>';
  d.onclick=function(){active=c.lvl; renderLevels(); showDetail(levels.find(function(l){return l.id===c.lvl;}));};
  poolEl.appendChild(d);
 });
}
function showDetail(l){
 detailEl.innerHTML='<h3>'+l.title+'</h3><p><b>Verificabilidad:</b> '+l.verif+'<br><b>Reversibilidad:</b> '+l.rev+'</p><p><b>Control mínimo necesario (§4.6):</b> '+l.ctrl+'</p><p><b>Ejemplos:</b> '+l.ex+'</p>';
}
renderLevels(); renderPool(); showDetail(levels[0]);
})();
