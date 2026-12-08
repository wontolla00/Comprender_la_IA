
(function(){
var nodes1=[
{id:'docs',ico:'📄',title:'Documentos',sub:'PDF·Web',desc:'Corpus con duplicados, versiones obsoletas. Sin vigencia, RAG mezcla.',code:'docs = list_pdfs("/meridian")'},
{id:'chunks',ico:'✂️',title:'Chunking',sub:'512 tok',desc:'Particionado que más importa. Fijo vs semántico vs jerárquico.',code:'chunks = semantic_split(doc,512)'},
{id:'emb',ico:'🧭',title:'Embeddings',sub:'1024-d',desc:'Modelo embedding = mayor impacto. Usa MTEB.',code:'vec = embed.encode(chunk)'},
{id:'index',ico:'🗄️',title:'Índice ANN',sub:'FAISS',desc:'Búsqueda rápida. HNSW vs Flat.',code:'index = faiss.IndexHNSW(1024)'}
];
var nodes2=[
{id:'query',ico:'💬',title:'Query',sub:'NL',desc:'Reformulación + historial.',code:'q2 = rewrite(q)'},
{id:'retr',ico:'🔍',title:'Retrieval híbrido',sub:'BM25+Vec',desc:'20-50 candidatos. BM25 para IDs exactos.',code:'cands = hybrid.search(q2,k=30)'},
{id:'rerank',ico:'⚖️',title:'Re-ranking',sub:'BGE',desc:'+10-20% calidad. 500ms/20 docs local.',code:'top5 = reranker.rerank(q2,cands)'},
{id:'prompt',ico:'📝',title:'Prompt+ctx',sub:'5 chunks',desc:'Reconstrucción por turno, no acumulación.',code:'prompt = build(q2,top5)'},
{id:'llm',ico:'🤖',title:'LLM',sub:'T 0.2',desc:'Generación fundamentada.',code:'ans = llm.generate(prompt)'},
{id:'log',ico:'📋',title:'Logging',sub:'AI Act',desc:'Log mínimo: query, chunks, modelo, temp.',code:'logger.log({...})'}
];
var root=document.getElementById('ragw72');
var active=null;
function mkNode(n){
  var d=document.createElement('div'); d.className='node'+(active===n.id?' active':'');
  d.innerHTML='<div class="ico">'+n.ico+'</div><b>'+n.title+'</b><span>'+n.sub+'</span>';
  d.onclick=function(){active=n.id; root.querySelector('#rw72detail').innerHTML='<h3 style="margin:0 0 6px;font-size:.95rem">'+n.ico+' '+n.title+'</h3><p style="font-size:.86rem;margin:0">'+n.desc+'</p><div class="code">'+n.code+'</div>'; render();};
  return d;
}
function render(){
  var f1=root.querySelector('#rw72flow1'), f2=root.querySelector('#rw72flow2'); f1.innerHTML=''; f2.innerHTML='';
  nodes1.forEach(function(n,i){f1.appendChild(mkNode(n)); if(i<nodes1.length-1){var a=document.createElement('span'); a.className='arrow'; a.textContent='→'; f1.appendChild(a);}});
  nodes2.forEach(function(n,i){f2.appendChild(mkNode(n)); if(i<nodes2.length-1){var a=document.createElement('span'); a.className='arrow'; a.textContent='→'; f2.appendChild(a);}});
}
root.querySelector('#rw72play').onclick=function(){
  var order=nodes1.concat(nodes2), i=0;
  function step(){
    if(i>=order.length){root.querySelector('#rw72status').textContent='Completo ✔'; return;}
    active=order[i].id; root.querySelector('#rw72detail').innerHTML='<h3 style="margin:0 0 6px;font-size:.95rem">'+order[i].ico+' '+order[i].title+'</h3><p style="font-size:.86rem;margin:0">'+order[i].desc+'</p><div class="code">'+order[i].code+'</div>'; render();
    root.querySelector('#rw72status').textContent='Paso '+(i+1)+'/'+order.length;
    i++; setTimeout(step,800);
  }
  step();
};
root.querySelector('#rw72reset').onclick=function(){active=null; render(); root.querySelector('#rw72detail').innerHTML='<h3 style="margin:0 0 6px;font-size:.95rem">Selecciona un nodo</h3>'; root.querySelector('#rw72status').textContent='Listo';};
render();
})();
