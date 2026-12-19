
(function(){
 var rol="proveedorsis";
 var ROLES={
  proveedorsis:"Como proveedor del sistema: si es de alto riesgo, las obligaciones de diseño y conformidad (gestión de riesgos, documentación técnica, registro de logs, supervisión humana por diseño, evaluación de conformidad, registro en la base de datos de la UE) recaen sobre TI aunque el modelo sea de OpenAI, Anthropic o Google. Tu proveedor de modelo solo te debe la información necesaria (arts. 25.4 y 53); si además usas el sistema, eres también deployer (art. 26). Ver §16.2.",
  deployer:"Como deployer (usas un sistema hecho por otro, sin cambiarlo): usarlo según las instrucciones del proveedor, supervisión humana por personas competentes, conservar los logs bajo tu control al menos 6 meses (art. 26.6), informar a trabajadores y afectados y, en algunos casos, evaluar el impacto en derechos fundamentales (art. 27). El diseño y la conformidad del sistema son del proveedor.",
  proveedor:"Como proveedor de un modelo de propósito general: documentación técnica e información para quienes integran tu modelo, política de respeto del copyright y resumen público de los datos de entrenamiento (arts. 53–54, aplicables desde ago 2025). Con >10²⁵ FLOP de entrenamiento se presume riesgo sistémico: evaluaciones de riesgo y red teaming (art. 55, R.4).",
  coproveedor:"Cambio de rol (art. 25): si pones tu nombre o marca a un sistema de alto riesgo ya en el mercado, lo modificas sustancialmente o cambias su propósito previsto hasta hacerlo de alto riesgo (p. ej., usar un chatbot de uso general para filtrar candidatos), pasas a ser el proveedor de ese sistema y el proveedor original debe cooperar contigo. Consulta asesoría legal antes de cerrar el diseño (§16.4, R.4)."};
 var FLOW={
  q1:{txt:"¿El sistema realiza alguna de estas prácticas: manipulación subliminal, scoring social, identificación biométrica remota en tiempo real por las fuerzas del orden en espacios públicos (salvo las excepciones del art. 5), generación de material íntimo no consentido o CSAM?",si:"PROH",no:"q2"},
  q2:{txt:"¿Entra en un dominio del Anexo III: biometría, infraestructura crítica, educación, RRHH y selección de personal, acceso a servicios esenciales (crédito, seguros de vida y salud, triaje de emergencias, prestaciones públicas), aplicación de la ley, migración y fronteras, o justicia y procesos democráticos?",si:"ALTO",no:"q3"},
  q3:{txt:"¿Interactúa directamente con personas o genera contenido sintético visible para ellas (chatbot, deepfake, texto/imagen/audio generados)?",si:"TRANS",no:"MIN"}};
 var RES={
  PROH:{c:"var(--rojo)",n:"🚫 PRÁCTICA PROHIBIDA",obs:["Prohibición total: no existe conformidad posible. Stop.","Eliminar del inventario y documentar la decisión en el AI Risk Register (§14.5)."],
   f:"En vigor desde ago 2024; nuevas prohibiciones (material íntimo, CSAM) desde el 2 dic 2026.",s:"35 M€ o 7% facturación global (tier de prohibiciones)."},
  ALTO:{c:"var(--naranja)",n:"⚖️ ALTO RIESGO (Anexo III)",obs:["Documentación técnica completa + Model Card.","Sistema de gestión de riesgos continuo (Art. 9).","Logging y trazabilidad ≥ 6 meses (Art. 12) — tu arquitectura de logging es obligación, no buena práctica (§4.5).","Supervisión humana EFECTIVA, no decorativa (Art. 14) — ver Cap. 14.","Transparencia al afectado + derecho a revisión humana.","Evaluación de conformidad + registro en la BD de la UE antes del despliegue.","Alfabetización en IA del personal: medidas de apoyo (art. 4, desde feb 2025; reformulado por el Omnibus)."],
   f:"Obligaciones completas Anexo III: 2 dic 2027 (Digital Omnibus). Anexo I (IA embebida en productos): 2 ago 2028. La prórroga da margen, no exención.",s:"15 M€ o 3% facturación."},
  TRANS:{c:"var(--amar)",n:"👁 RIESGO LIMITADO — TRANSPARENCIA",obs:["Informar claramente de que se interactúa con IA (Art. 50.1) — banner visible, no letra pequeña.","Etiquetado legible por máquina de contenido sintético (Art. 50.2/4)."],
   f:"Art. 50 para sistemas nuevos: 2 ago 2026 (no se movió). Marcado legible por máquina para sistemas ya en mercado: exigible desde el 2 dic 2026 (la prórroga terminó).",s:"15 M€ o 3% (tier de transparencia)."},
  MIN:{c:"var(--verde)",n:"✅ RIESGO MÍNIMO",obs:["Sin obligaciones específicas.","Buenas prácticas voluntarias: códigos de conducta y el stack mínimo de Nivel 1 del Cap. 11 (logging, golden dataset, feedback)."],
   f:"—",s:"—"}};
 var cuerpo=document.getElementById("act16Cuerpo");
 function pintaQ(id){var q=FLOW[id];
  cuerpo.innerHTML='<div class="q"><p>'+q.txt+'</p><button data-v="si">Sí</button><button data-v="no">No</button></div>';
  cuerpo.querySelectorAll("button").forEach(function(b){b.onclick=function(){
   var v=b.getAttribute("data-v"),dest=q[v];
   if(dest==="q2"||dest==="q3")pintaQ(dest);else pintaRes(dest);};});}
 function pintaRes(k){var r=RES[k];
  cuerpo.innerHTML='<div class="res" style="border-color:'+r.c+'"><h4 style="color:'+r.c+'">'+r.n+"</h4>"+
   "<ul>"+r.obs.map(function(o){return "<li>"+o+"</li>"}).join("")+"</ul>"+
   "<p><strong>Calendario:</strong> "+r.f+"</p><p><strong>Sanción máx.:</strong> "+r.s+"</p>"+
   '<p class="rol"><strong>Tu rol:</strong> '+ROLES[rol]+"</p>"+
   '<button class="restart">↺ Volver a empezar</button></div>';
  cuerpo.querySelector(".restart").onclick=function(){pintaQ("q1")};}
 document.getElementById("act16Roles").addEventListener("click",function(e){
  var b=e.target.closest("button");if(!b)return;rol=b.getAttribute("data-r");
  document.querySelectorAll("#act16Roles button").forEach(function(x){x.classList.toggle("on",x===b)});
  var r=cuerpo.querySelector(".rol");if(r)r.innerHTML="<strong>Tu rol:</strong> "+ROLES[rol];});
 pintaQ("q1");
})();
