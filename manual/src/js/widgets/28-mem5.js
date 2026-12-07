
(function(){
  var M=[
   {i:"⚖️",n:"Memoria de política",
    c:"Reglas, restricciones, umbrales de aprobación, guardrails de tenant. Ej.: «gastos > 500 € requieren aprobación de manager».",
    r:"Lookup exacto por clave. Nunca por similitud: una regla está vigente o no lo está; no existe «parecido bastante».",
    k:"Deriva silenciosa de la regla en vigor si se «actualiza» sin versionar ni marcar superación.",
    m:"Una regla de compliance pierde frente a una conversación que mencionó el mismo concepto: el ranking por similitud decide qué regla aplica."},
   {i:"🎛️",n:"Memoria de preferencia",
    c:"Formato, tono, unidades, idioma del usuario. Ej.: «responder en euros, dos decimales, sin jerga técnica».",
    r:"Lookup exacto por user_id. Se carga en cada turno, lo mencione o no la query actual.",
    k:"Si falla, el sistema se siente genérico y el usuario repite las mismas instrucciones en cada sesión.",
    m:"Las preferencias solo se recuperan cuando son semánticamente similares a la query: el sistema «recuerda» tu formato únicamente cuando preguntas sobre formato."},
   {i:"📚",n:"Memoria factual",
    c:"Afirmaciones duraderas sobre entidades. Ej.: «la BD de producción está en eu-west-1», «el contrato vigente es v3.1».",
    r:"Híbrido léxico + vectorial con re-ranking, y filtrado por scope ANTES del ranking (tenant, entidad).",
    k:"Envenenamiento con afirmaciones ruidosas o contradictorias: un hecho nuevo debe abrir superación (superseded_by), no coexistir.",
    m:"Dos versiones contradictorias coexisten y gana la que tenga mejor embedding, no la más reciente ni la verificada."},
   {i:"🗂️",n:"Memoria episódica",
    c:"Resúmenes de tareas completadas con resultado y pasos clave. Ej.: «incidente #4412 resuelto re-indexando tras cambio de embedding».",
    r:"Híbrido léxico + vectorial sobre el resumen. Solo se promociona en el cierre de una tarea completada (puerta de promoción).",
    k:"El precedente se convierte en política no declarada: un episodio es un caso, no una regla.",
    m:"Anécdotas recuperadas como si fueran normas: el sistema aplica el caso único de alguien como política general."},
   {i:"🧾",n:"Memoria de traza",
    c:"Log append-only de eventos de ejecución por run_id: qué se recuperó, qué se decidió, qué herramientas se llamaron.",
    r:"Replay por run_id. Búsqueda vectorial solo para análisis forense; nunca para construir respuestas.",
    k:"Sin ella no hay auditoría, ni post-mortem, ni HOTL posible (§10.9.4): la trazabilidad es el prerequisito, no un añadido.",
    m:"Búsqueda semántica sobre logs: el sistema recupera sus propios errores pasados como contexto y aprende la personalidad de sus propios errores."}
  ];
  var root=document.getElementById("mem5"),box=document.getElementById("mem5Tipos"),
      det=document.getElementById("mem5Det"),anti=document.getElementById("mem5Anti"),sel=0;
  M.forEach(function(m,i){
    box.insertAdjacentHTML("beforeend",'<button data-i="'+i+'">'+m.i+" "+m.n+"</button>");
  });
  function paint(){
    var m=M[sel];
    det.innerHTML="<h4>"+m.i+" "+m.n+"</h4>"+
      '<p class="campo"><b>Qué contiene</b>'+m.c+"</p>"+
      '<p class="campo rec"><b>Cómo se recupera (correcto)</b>'+m.r+"</p>"+
      '<p class="campo ries"><b>Riesgo propio</b>'+m.k+"</p>"+
      '<p class="mono">🚨 En el vector store único: '+m.m+"</p>";
    box.querySelectorAll("button").forEach(function(b,j){b.classList.toggle("on",j===sel)});
  }
  box.addEventListener("click",function(e){var b=e.target.closest("button");if(b){sel=+b.getAttribute("data-i");paint()}});
  anti.addEventListener("change",function(){root.classList.toggle("mal",anti.checked)});
  paint();
})();
