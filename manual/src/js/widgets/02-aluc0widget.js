
(function(){
var details={
rag:{title:'RAG con grounding',meca:'Anclar respuestas a fuentes verificables externas',red:'Alta (60-80%)',coste:'Medio',limite:'Si retrieval trae doc obsoleto, alucina con fuente. Depende de calidad corpus §3.6, vigencia y deduplicación.',ej:'Meridian: política teletrabajo marzo 2026 vs 2023'},
valid:{title:'Validación determinista',meca:'Capa código verifica afirmaciones contra BD / reglas',red:'Muy alta (>80%)',coste:'Alto',limite:'Solo verifica lo que puedes formalizar. No captura matiz semántico. Requiere mantener reglas.',ej:'Verificar importe < 10000, destino ^ES'},
umbral:{title:'Umbrales de confianza',meca:'Rechazar cuando incertidumbre supera umbral',red:'Media (30-50%)',coste:'Bajo',limite:'Calibrar umbral es difícil. Si modelo suprimió duda por RLHF, umbral no dispara.',ej:'uncertainty_level > 0.7 → abstención'},
consenso:{title:'Conjunto + consenso',meca:'N respuestas; inconsistencia semántica = señal alarma',red:'Media (40-60%)',coste:'Alto',limite:'Coste N×. Si modelo está sistemáticamente sesgado, consenso también alucina.',ej:'Generar 3 respuestas, comparar embeddings'},
cot:{title:'Chain-of-thought',meca:'Forzar razonamiento explícito paso a paso',red:'Media (30-50%)',coste:'Bajo',limite:'CoT puede alucinar pasos intermedios convincentes. No garantiza verdad.',ej:'"Piensa paso a paso"'},
hitl:{title:'Human-in-the-loop',meca:'Revisión humana obligatoria en crítico',red:'Máxima (contexto)',coste:'Muy alto',limite:'Cuello botella humano. Necesita interfaz y métrica silence_rate para medir lo no revisado.',ej:'Cap.14: HITL para crédito hipotecario, diagnóstico'}
};
var crits=[
{id:1,name:'Nivel 1 Informativo',ex:'FAQ, búsqueda interna',ctrl:'Monitorización básica, logs estándar',act:'Mínimo riesgo'},
{id:2,name:'Nivel 2 Económico',ex:'Scoring, precios, inventario',ctrl:'Golden dataset 200+, patrón sándwich, audit trail',act:'Riesgo limitado'},
{id:3,name:'Nivel 3 Social/Jurídico',ex:'Selección personal, crédito, moderación',ctrl:'HITL obligatorio, evaluación sesgo, explicabilidad, recurso',act:'Alto riesgo Anexo III'},
{id:4,name:'Nivel 4 Vital',ex:'Diagnóstico médico, autónoma, infra crítica',ctrl:'HITL doble, certificación, fallback determinista, kill switch',act:'Alto riesgo máximo'}
];
var root=document.getElementById('aluc0widget');
var activeCrit=1, plan={};
window.al0genVar=function(){
  var errs=["El plazo es 15 días (inventado)","El plazo es 20 días (inventado)","El plazo es 10 días (inventado)"];
  root.querySelector('#al-out-var').textContent=errs[Math.floor(Math.random()*errs.length)]+" — varía, detectable";
};
window.al0genDet=function(){
  root.querySelector('#al-out-det').textContent="El plazo es 15 días (inventado) — idéntico 3 veces → se naturaliza como verdad (más peligroso)";
};
root.querySelectorAll('table tr[data-id]').forEach(function(tr){
  tr.addEventListener('click',function(){
    root.querySelectorAll('table tr').forEach(function(r){r.classList.remove('active')});
    tr.classList.add('active');
    var id=tr.getAttribute('data-id'), d=details[id];
    root.querySelector('#al-ing-detail').innerHTML="<h3>"+d.title+" — "+d.red+"</h3><p style='font-size:.84rem'><b>Mecanismo:</b> "+d.meca+"<br><b>Reducción manual:</b> "+d.red+" (orientativo, sin fuente validada)<br><b>Coste:</b> "+d.coste+"<br><b>Límite:</b> "+d.limite+"<br><b>Ejemplo:</b> "+d.ej+"</p><div style='margin-top:8px'><button class='btn primary' onclick=\"al0togglePlan('"+id+"')\">+ Añadir a plan</button></div>";
    root.querySelector('#al-det-ing').classList.add('open');
  });
});
window.al0togglePlan=function(id){
  if(plan[id]) delete plan[id]; else plan[id]=true;
  var cont=root.querySelector('#al-plan'); cont.innerHTML='';
  var keys=Object.keys(plan);
  if(keys.length===0){cont.innerHTML='<span style="font-size:.76rem;color:#92400e">Plan vacío — activa estrategias de tabla</span>'; return;}
  keys.forEach(function(id){
    var d=details[id];
    var chip=document.createElement('span'); chip.className='chip';
    chip.innerHTML=d.title+' <b>×</b>';
    chip.onclick=function(){delete plan[id]; al0togglePlan(id); al0togglePlan(id);};
    cont.appendChild(chip);
  });
};
function renderCrit(){
  var grid=root.querySelector('#al-crit-grid'); grid.innerHTML='';
  crits.forEach(function(c){
    var div=document.createElement('div'); div.className='crit'+(c.id===activeCrit?' active':'');
    div.innerHTML='<b>'+c.name+'</b><span>'+c.ex+'</span><br><span style="font-size:.68rem">'+c.act+'</span>';
    div.onclick=function(){activeCrit=c.id; renderCrit(); showCrit(c);};
    grid.appendChild(div);
  });
}
function showCrit(c){
  root.querySelector('#al-op-detail').innerHTML="<h3>"+c.name+" — "+c.act+"</h3><p style='font-size:.84rem'><b>Ejemplos:</b> "+c.ex+"<br><b>Controles mínimos:</b> "+c.ctrl+"</p><p style='font-size:.78rem;color:#475569;margin-top:6px'>Mismo output alucinado, distinto impacto según nivel. Nivel 1: monitorizas. Nivel 4: no automatizas, HITL siempre, fallback determinista. Conexión directa con tabla §0.4.6.4: a mayor criticidad, necesitas validación determinista (&gt;80%) + HITL (máxima).</p>";
}
root.querySelectorAll('.level h2').forEach(function(h){
  h.addEventListener('click',function(){
    var det=h.parentElement.querySelector('.detail');
    if(det) det.classList.toggle('open');
  });
});
renderCrit(); showCrit(crits[0]);
})();
