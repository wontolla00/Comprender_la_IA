
(function(){
var root=document.getElementById('critw72');
var cells=[
 {col:'total',row:'inmediata',cls:'bajo',title:'✅ RIESGO BAJO',req:'Validación ligera · Monitorización básica',ex:'Chatbots FAQ · Recomendadores'},
 {col:'parcial',row:'inmediata',cls:'medio',title:'⚠ MEDIO',req:'Golden dataset · Evaluación periódica',ex:'Asistentes internos'},
 {col:'irre',row:'inmediata',cls:'medioalto',title:'⚠ MEDIO-ALTO',req:'Supervisión humana pre-ejecución obligatoria',ex:'Clasificación a escala'},
 {col:'total',row:'experta',cls:'medio',title:'⚠ MEDIO',req:'Doble verificación · Golden dataset experto',ex:'Scoring crediticio básico'},
 {col:'parcial',row:'experta',cls:'alto',title:'❌ ALTO',req:'Validación rigurosa · HITL obligatorio',ex:'Selección de personal'},
 {col:'irre',row:'experta',cls:'muyalto',title:'🚨 MUY ALTO',req:'Revisión humana SIEMPRE · Trazabilidad total',ex:'Justicia · crédito crítico'},
 {col:'total',row:'imposible',cls:'medio',title:'⚠ MEDIO',req:'Calibración de confianza · Umbrales de incertidumbre',ex:'Predicciones de demanda'},
 {col:'parcial',row:'imposible',cls:'muyalto',title:'🚨 MUY ALTO',req:'Experto continuo · Umbrales estrictos',ex:'Diagnóstico asistido'},
 {col:'irre',row:'imposible',cls:'noauto',title:'🛑 NO AUTOMATIZAR',req:'IA como apoyo únicamente · Decisión final: HUMANO siempre',ex:'Diagnóstico médico · Justicia penal'}
];
var cases=[
 {t:'Chatbot FAQ vacaciones',v:'inmediata',r:'total'},
 {t:'Recomendador de contenido interno',v:'inmediata',r:'total'},
 {t:'Asistente de redacción de emails',v:'inmediata',r:'parcial'},
 {t:'Clasificación de tickets, 10k/día',v:'inmediata',r:'irre'},
 {t:'Scoring crediticio, pre-filtro',v:'experta',r:'total'},
 {t:'Selección de personal (screening CV)',v:'experta',r:'parcial'},
 {t:'Recargo automático a clientes industriales (Meridian)',v:'experta',r:'parcial'},
 {t:'Aprobación de crédito hipotecario',v:'experta',r:'irre'},
 {t:'Predicción de demanda a 18 meses',v:'imposible',r:'total'},
 {t:'Diagnóstico médico asistido (sugerencia)',v:'imposible',r:'parcial'},
 {t:'Diagnóstico médico final / Justicia penal',v:'imposible',r:'irre'}
];
var colLabels={total:'Totalmente reversible',parcial:'Parcialmente reversible',irre:'Irreversible'};
var rowLabels={inmediata:'Verif. inmediata',experta:'Verif. experta',imposible:'Verif. imposible'};
var activeCell=null;
var poolEl=root.querySelector('#critw72pool'), matrixEl=root.querySelector('#critw72matrix'), detailEl=root.querySelector('#critw72detail');
function cellFor(v,r){return cells.find(function(c){return c.row===v&&c.col===r;});}
function renderPool(){
 poolEl.innerHTML='';
 cases.forEach(function(c){
  var d=document.createElement('div');
  d.className='case';
  d.innerHTML='<b>'+c.t+'</b><span>Verif: '+c.v+' · Rev: '+colLabels[c.r]+'</span>';
  d.onclick=function(){
   var cfg=cellFor(c.v,c.r);
   activeCell={col:c.r,row:c.v};
   renderMatrix();
   showDetail(cfg,c.v,c);
  };
  poolEl.appendChild(d);
 });
}
function headCell(t){var d=document.createElement('div');d.className='mh';d.textContent=t;return d;}
function renderMatrix(){
 matrixEl.innerHTML='';
 matrixEl.appendChild(headCell(''));
 ['total','parcial','irre'].forEach(function(col){
  var h=document.createElement('div'); h.className='mh col'; h.textContent=colLabels[col]; matrixEl.appendChild(h);
 });
 ['inmediata','experta','imposible'].forEach(function(row){
  var rh=document.createElement('div'); rh.className='mh row'; rh.textContent=rowLabels[row]; matrixEl.appendChild(rh);
  ['total','parcial','irre'].forEach(function(col){
   var cfg=cellFor(row,col);
   var isActive=activeCell&&activeCell.col===col&&activeCell.row===row;
   var cell=document.createElement('div');
   cell.className='cell '+cfg.cls+(isActive?' active':'');
   var matches=cases.filter(function(c){return c.v===row&&c.r===col;});
   cell.innerHTML='<div class="cell-title">'+cfg.title+'</div><div class="cell-req">'+cfg.req+'</div><div class="cell-ex">'+cfg.ex+'</div><div class="dropped">'+matches.map(function(m){return '<span class="tag">'+m.t+'</span>';}).join('')+'</div>';
   cell.onclick=function(){activeCell={col:col,row:row}; renderMatrix(); showDetail(cfg,row,null);};
   matrixEl.appendChild(cell);
  });
 });
}
function showDetail(cfg,row,caso){
 var html='<h3>'+cfg.title+'</h3><p><b>Verificabilidad × Reversibilidad:</b> '+rowLabels[row]+' / '+colLabels[cfg.col]+'</p><p><b>Control mínimo (manual §11.2):</b> '+cfg.req+'</p><p><b>Ejemplos del manual:</b> '+cfg.ex+'</p>';
 if(caso) html+='<p style="font-size:.78rem;color:var(--muted);margin-top:8px">Caso seleccionado: <b>'+caso.t+'</b></p>';
 detailEl.innerHTML=html;
}
renderPool();
renderMatrix();
showDetail(cells[0],'inmediata',null);
})();
