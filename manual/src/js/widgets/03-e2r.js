
(function(){
  var P=[
   {etl:"Fuentes de datos",etlSub:"bases de datos, APIs, ficheros",
    rag:"Fuentes de documentos",ragSub:"PDF, web, wikis, emails",
    conserva:"Ingesta con validación, versionado y detección de novedades.",
    cambia:"El input ya no son registros estructurados: es texto libre. El parseo (OCR, tablas, columnas) se convierte en el primer punto de pérdida de información.",
    decision:"Metadatos de vigencia (fecha, versión, fuente) obligatorios desde la ingesta (§4.7, §15.2)."},
   {etl:"Extracción y transformación",etlSub:"reglas, joins, calidad del dato",
    rag:"Chunking + embeddings",ragSub:"fragmentos y vectores",
    conserva:"La transformación determina la calidad final: garbage in, garbage out.",
    cambia:"No transformas campos: cortas fragmentos y los proyectas a vectores. El chunking es la decisión que ningún componente posterior puede compensar (§1.4).",
    decision:"Tamaño, solapamiento y estrategia de corte según la estructura del documento."},
   {etl:"Carga en warehouse / lake",etlSub:"batch, particiones, retención",
    rag:"Carga en base de datos vectorial",ragSub:"vectores + metadatos",
    conserva:"Cargas batch con estrategia blue-green y rollback inmediato (§15.5).",
    cambia:"El almacén indexa vectores. Cambiar el modelo de embedding invalida TODO el índice, no una tabla (§15.3).",
    decision:"La versión del modelo de embedding es parte del esquema del índice, no un parámetro de runtime."},
   {etl:"Índices para búsqueda rápida",etlSub:"B-tree, bitmap, columnstore",
    rag:"Índice vectorial (ANN)",ragSub:"FAISS, Pinecone, Weaviate",
    conserva:"El índice existe para no escanear todo cada vez.",
    cambia:"ANN sacrifica exactitud por velocidad; HNSW es el estándar de facto en producción (§6.4).",
    decision:"Búsqueda exacta (Flat) hasta ~100K vectores; HNSW por encima, sin tunear hasta tener evidencia."},
   {etl:"Query del usuario (SQL)",etlSub:"el usuario aprende el esquema",
    rag:"Query en lenguaje natural",ragSub:"la query se embedda en el mismo espacio",
    conserva:"La pregunta la formula el usuario; el sistema la traduce al motor.",
    cambia:"No hay esquema que memorizar, pero tampoco hay JOIN: cruzar información dispersa es fallo típico de retrieval (§7.1).",
    decision:"Evalúa híbrido BM25+vectorial antes de asumir que la semántica basta (§6.2)."},
   {etl:"Resultado estructurado",etlSub:"filas, tipos, constraints",
    rag:"Resultado generado por el LLM",ragSub:"texto probabilístico",
    conserva:"El resultado debe validarse antes de entregarse al usuario.",
    cambia:"El output puede ser fluido y falso a la vez. Necesita grounding, umbral de rechazo y cita de fragmentos (§7.3, §12).",
    decision:"Desde el día 1: instrucción de grounding + logging de fragmentos recuperados por cada respuesta."}
  ];
  var root=document.getElementById("e2r"),grid=document.getElementById("e2rGrid"),
      det=document.getElementById("e2rDet");
  P.forEach(function(p,i){
    grid.insertAdjacentHTML("beforeend",
      '<button class="f l" data-i="'+i+'"><strong>'+p.etl+'</strong><small>'+p.etlSub+'</small></button>'+
      '<div class="a" data-i="'+i+'" aria-hidden="true">→</div>'+
      '<button class="f r" data-i="'+i+'"><strong>'+p.rag+'</strong><small>'+p.ragSub+'</small></button>');
  });
  function sel(i){
    grid.querySelectorAll("[data-i]").forEach(function(el){el.classList.toggle("on",+el.getAttribute("data-i")===i)});
    var p=P[i];
    det.innerHTML='<h5>Fase '+(i+1)+' · '+p.etl+' → '+p.rag+'</h5>'+
      '<p><span class="k k-ok">Se conserva</span>'+p.conserva+'</p>'+
      '<p><span class="k k-ch">Cambia</span>'+p.cambia+'</p>'+
      '<p><span class="k k-de">Decisión</span>'+p.decision+'</p>';
  }
  grid.addEventListener("click",function(e){
    var b=e.target.closest("button.f"); if(b) sel(+b.getAttribute("data-i"));
  });

  /* Mini-laboratorio: exacta vs semántica */
  var D={d1:"colapso económico y recesión global",d2:"política de vacaciones: 22 días laborables",
         d3:"crisis financiera: causas y regulación",d4:"contrato marco C-2024-0891, anexo II"};
  var Q=[
   {q:"«crisis financiera»",ex:["d3"],se:["d3","d1"],
    n:"La semántica agrupa lo que significa lo mismo aunque no comparta palabras; la exacta solo acierta si el documento repite el literal."},
   {q:"«¿cuántos días libres me corresponden?»",ex:[],se:["d2"],
    n:"Nadie escribió «días libres» en el corpus: el motor léxico devuelve cero; el vectorial entiende que es la pregunta de vacaciones."},
   {q:"«C-2024-0891»",ex:["d4"],se:[],
    n:"Y al revés: un ID no tiene semántica, y el vectorial lo devuelve casi al azar. Aquí gana tu motor de siempre — por eso en producción se fusionan ambos (§6.2)."}
  ];
  var chips=document.getElementById("e2rChips"),ex=document.getElementById("e2rEx"),
      se=document.getElementById("e2rSe"),nota=document.getElementById("e2rNota");
  Q.forEach(function(c,i){
    chips.insertAdjacentHTML("beforeend",'<button data-q="'+i+'">'+c.q+'</button>');
  });
  function paint(el,hits){
    el.innerHTML=Object.keys(D).map(function(id){
      return '<div class="doc'+(hits.indexOf(id)>-1?" hit":"")+'">'+D[id]+'</div>';
    }).join("");
  }
  function run(i){
    chips.querySelectorAll("button").forEach(function(b,j){b.classList.toggle("on",j===i)});
    paint(ex,Q[i].ex); paint(se,Q[i].se); nota.textContent=Q[i].n;
  }
  chips.addEventListener("click",function(e){
    var b=e.target.closest("button"); if(b) run(+b.getAttribute("data-q"));
  });
  run(0);
})();
