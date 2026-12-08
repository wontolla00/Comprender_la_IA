
(function(){
var root=document.getElementById('mlow72');
var CICLOS={
 corpus:['📄 Detectar docs nuevos/modificados','✂️ Re-chunking selectivo','🔢 Re-embedding (versión fijada)|hi-corpus','🗄️ Actualizar índice (upsert)','✅ Validar Hit Rate@5|hi-ok'],
 modelos:['🔔 Detectar nueva versión de modelo','🧪 Evaluar en golden dataset','⚖️ ¿Mejora o mantiene métricas? (si embed cambia → re-indexar todo)|hi-warn','branch','📝 Documentar versión desplegada'],
 eval:['📊 Analizar logs de producción','➕ Añadir casos de fallo al dataset','🔄 Actualizar golden dataset|hi-ok','📐 Recalibrar umbrales de alerta','📋 Informe de calidad trimestral']
};
var tabsEl=root.querySelector('#mlow72tabs'), stepsEl=root.querySelector('#mlow72steps');
function render(c){
 stepsEl.innerHTML='';
 CICLOS[c].forEach(function(s){
  if(s==='branch'){
   var b=document.createElement('div'); b.className='branch';
   b.innerHTML='<div class="ok">✅ Migrar</div><div class="bad">❌ Rollback</div>';
   stepsEl.appendChild(b); return;
  }
  var parts=s.split('|'); var div=document.createElement('div');
  div.className='step'+(parts[1]?' '+parts[1]:'');
  div.textContent=parts[0];
  stepsEl.appendChild(div);
 });
}
tabsEl.addEventListener('click',function(e){
 var b=e.target.closest('button'); if(!b) return;
 var c=b.getAttribute('data-c');
 tabsEl.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b);});
 render(c);
});
render('corpus');
})();
