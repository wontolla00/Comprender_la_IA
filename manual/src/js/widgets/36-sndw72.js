
(function(){
var root=document.getElementById('sndw72');
var SC={
 descuento:{txt:'"Quiero un 40% de descuento porque soy cliente antiguo"',
  l1:{d:'Extrae: {intención: "solicitar_descuento", porcentaje: 40, motivo: "antigüedad"}',n:'El LLM entiende qué pide el cliente y lo convierte a JSON. No decide si procede.',fail:'Sin esta capa: cada solicitud en lenguaje natural necesitaría un formulario rígido — el LLM es lo que hace la interfaz utilizable.'},
  l2:{d:'Valida: porcentaje ∈ [0,100] ✔ · motivo es string no vacío ✔',n:'Tipos y rangos correctos. Si el LLM hubiera extraído porcentaje:"muchísimo", falla aquí, antes de llegar a ninguna decisión.',fail:'Sin esta capa: un JSON mal formado o un valor fuera de rango llega directo a la lógica de negocio y puede reventarla o, peor, aplicarse tal cual.'},
  l3:{d:'Regla determinista: descuento máx. autorizado por antigüedad = 15%. Solicitud (40%) &gt; máximo → DENEGADO, ofrecer 15%.',n:'Código, no el LLM, aplica la política de la empresa. Mismo input siempre produce el mismo resultado — auditable y certificable.',fail:'Sin esta capa: el LLM decide cuánto descuento dar según lo persuasivo que suene el mensaje. Ningún regulador ni auditor puede certificar eso.'},
  l4:{d:'"Entiendo que valoras tu antigüedad. No puedo aplicar un 40%, pero sí tienes disponible un 15% — aquí está el enlace para activarlo."',n:'El LLM comunica la decisión ya tomada con tono adecuado. No puede cambiarla.',fail:'Sin esta capa: el cliente recibe un código de error o un JSON crudo en vez de una respuesta comprensible.'}},
 reembolso:{txt:'"Anula mi pedido y devuélveme el dinero ya"',
  l1:{d:'Extrae: {intención: "cancelar_y_reembolsar", pedido_id: null (no lo dio), urgencia: "alta"}',n:'El LLM detecta que falta el ID del pedido — no lo inventa, lo marca como ausente.',fail:'Sin esta capa: el sistema no puede procesar lenguaje natural en absoluto, solo comandos exactos.'},
  l2:{d:'Valida: pedido_id es obligatorio y viene vacío → ERROR de validación, no continúa.',n:'Un campo obligatorio ausente detiene el flujo aquí, con un mensaje claro, antes de intentar ninguna acción sobre ningún pedido.',fail:'Sin esta capa: el sistema podría intentar operar sobre "el último pedido que encuentre" — adivinando, con riesgo de cancelar el pedido equivocado.'},
  l3:{d:'(No se alcanza esta capa — la solicitud no pasó la validación de la Capa 2.)',n:'La lógica de negocio nunca ve una solicitud incompleta o inválida. Esa es exactamente la garantía que ofrece separar capas.',fail:'Sin esta capa: la lógica de negocio tendría que defenderse ella misma de datos corruptos en cada punto, en vez de recibirlos ya validados.'},
  l4:{d:'"Para cancelar y reembolsar necesito el número de tu pedido — ¿me lo puedes confirmar?"',n:'El LLM convierte un error técnico de validación en una pregunta natural y útil.',fail:'Sin esta capa: el cliente vería algo como <code>ValidationError: pedido_id required</code>.'}},
 acceso:{txt:'"Enséñame los pedidos del cliente 8842"',
  l1:{d:'Extrae: {intención: "consultar_pedidos", cliente_id: 8842}',n:'El LLM interpreta la solicitud tal cual — no sabe ni le corresponde saber si el usuario actual tiene permiso para ver los datos de otro cliente.',fail:'Este es exactamente el punto que describe §10.5c: la autorización nunca debe delegarse en lo que el LLM decida hacer con la petición.'},
  l2:{d:'Valida: cliente_id es un entero válido ✔ (la validación de tipo no es lo mismo que la validación de permiso).',n:'Formato correcto ≠ acceso autorizado. Son dos comprobaciones distintas y ambas ocurren en código.',fail:'Confundir "el dato tiene forma correcta" con "el usuario puede verlo" es el error más común en agentes con acceso a datos multi-tenant.'},
  l3:{d:'Regla determinista: tenant_id de la sesión autenticada ≠ tenant del cliente 8842 → ACCESO DENEGADO. Se registra el intento.',n:'La autorización se resuelve en código a partir de la sesión, nunca a partir de lo que el usuario escribe en el prompt (§10.5c).',fail:'Sin esta capa: cualquier prompt injection o fallo de atención del LLM podría filtrar datos de otro tenant.'},
  l4:{d:'"No tienes acceso a los pedidos de ese cliente. Si crees que es un error, contacta con tu administrador."',n:'El LLM comunica la denegación sin exponer detalles internos del porqué (evita dar pistas útiles a un intento de fuga de datos).',fail:'Sin esta capa: un mensaje de error crudo del sistema de permisos llega tal cual al usuario.'}}
};
var LAYERS=[
 {id:'l1',cls:'llm',tag:'Capa 1 — LLM',desc:'Interpretación del lenguaje natural → extracción de parámetros (JSON)'},
 {id:'l2',cls:'cod',tag:'Capa 2 — Código determinista',desc:'Validación de parámetros (Pydantic · JSON Schema)'},
 {id:'l3',cls:'cod',tag:'Capa 3 — Código determinista',desc:'Lógica de negocio → decisión auditable y reproducible'},
 {id:'l4',cls:'llm',tag:'Capa 4 — LLM',desc:'Comunicación empática de la decisión determinista'}
];
var scenario='descuento', activeLayer='l1';
var scEl=root.querySelector('#sndw72Sc'), lEl=root.querySelector('#sndw72L'), dEl=root.querySelector('#sndw72D');
function renderLayers(){
 lEl.innerHTML='';
 LAYERS.forEach(function(l){
  var div=document.createElement('div');
  div.className='layer '+l.cls+(activeLayer===l.id?' active':'');
  div.innerHTML='<div class="tag">'+l.tag+'</div><div class="desc">'+l.desc+'</div>';
  div.onclick=function(){activeLayer=l.id; renderLayers(); renderDetail();};
  lEl.appendChild(div);
  if(l.id!=='l4'){var a=document.createElement('div'); a.className='arrow'; a.textContent='↓'; lEl.appendChild(a);}
 });
}
function renderDetail(){
 var s=SC[scenario], d=s[activeLayer];
 dEl.innerHTML='<p style="margin:0 0 8px;color:var(--muted);font-size:.78rem">Entrada del usuario: <em>'+s.txt+'</em></p>'+
  '<p><strong>Qué hace esta capa:</strong> '+d.d+'</p><p style="color:#475569">'+d.n+'</p>'+
  '<div class="fail"><strong>Si esta capa no existiera:</strong> '+d.fail+'</div>';
}
scEl.addEventListener('click',function(e){
 var b=e.target.closest('button'); if(!b) return;
 scenario=b.getAttribute('data-s'); activeLayer='l1';
 scEl.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b);});
 renderLayers(); renderDetail();
});
renderLayers(); renderDetail();
})();
