
  var _DEC_RESULTS = {
    R_FULL: {
      color:'#0891b2', bg:'var(--teal-light)', border:'var(--teal)',
      title:'✅ Arquitectura híbrida completa: PageIndex + LightRAG + Embeddings',
      body:'Tienes documentos estructurados, preguntas relacionales y capacidad de cómputo suficiente. Implementa las tres capas. LightRAG con <code>mode="hybrid"</code> como señal de grafo, PageIndex para recuperación estructural y embeddings integrados en LightRAG para similitud semántica. Este es el stack de mayor cobertura.',
      nota:'Tiempo de indexación estimado: 30-90 minutos por libro de 300 páginas con modelo 14B en GPU. → Ver sección 6.10 para desglose.'
    },
    R_PI_ONLY: {
      color:'#16a34a', bg:'var(--green-light)', border:'var(--green)',
      title:'🌲 PageIndex + retrieval por keywords y títulos',
      body:'La indexación jerárquica cubre tu caso de uso sin necesitar grafo. Las preguntas son estructurales y los documentos tienen TOC claro. Añadir LightRAG añadiría coste sin beneficio significativo.',
      nota:'Stack mínimo: PageIndex + normalización de acentos + scoring multi-señal (títulos ×3 + texto log-normalizado) + fallback distribuido.'
    },
    R_PI_EMB: {
      color:'#2563eb', bg:'var(--accent-light)', border:'var(--border)',
      title:'🌲🔢 PageIndex + Embeddings (sin grafo)',
      body:'Documentos estructurados pero con preguntas semánticas. Combina PageIndex para la recuperación por sección con <code>nomic-embed-text</code> para similitud semántica dentro de los nodos. Sin grafo — las preguntas no requieren razonamiento relacional.',
      nota:'Ventaja: sin LLM calls durante indexación para el grafo. Embeddings locales con nomic-embed-text via Ollama (768 dims, rápido).'
    },
    R_LRAG: {
      color:'#0891b2', bg:'var(--teal-light)', border:'var(--teal)',
      title:'🕸 LightRAG standalone (sin PageIndex)',
      body:'Corpus sin estructura jerárquica (emails, artículos cortos, transcripciones) pero con entidades relacionadas. LightRAG es la arquitectura correcta. PageIndex no aporta valor sin TOC.',
      nota:'Usa <code>mode="local"</code> para preguntas sobre entidades específicas, <code>mode="global"</code> para síntesis temática.'
    },
    R_VEC: {
      color:'#475569', bg:'var(--bg)', border:'var(--border)',
      title:'🔢 RAG vectorial estándar',
      body:'Corpus sin estructura y preguntas factuales puntuales. El RAG vectorial estándar (BM25 + embeddings) es suficiente y más simple de mantener. No añadas complejidad innecesaria.',
      nota:'Stack: chunking semántico + nomic-embed-text + BM25 híbrido. → Ver sección 6.4 (búsqueda híbrida BM25 + semántica).'
    }
  };
  function decGo(n) {
    ['dec-q0','dec-q1','dec-q2','dec-q3','dec-q5','dec-result'].forEach(function(id){
      var el=document.getElementById(id); if(el) el.style.display='none';
    });
    var target=document.getElementById('dec-q'+n);
    if(target) target.style.display='block';
  }
  function decRes(key) {
    var r=_DEC_RESULTS[key];
    ['dec-q0','dec-q1','dec-q2','dec-q3','dec-q5'].forEach(function(id){
      var el=document.getElementById(id); if(el) el.style.display='none';
    });
    var res=document.getElementById('dec-result');
    res.innerHTML='<div style="padding:18px 20px;background:'+r.bg+';border:2px solid '+r.border+';border-radius:10px;">'
      +'<div style="font-weight:700;color:'+r.color+';font-size:.9rem;margin-bottom:10px;">'+r.title+'</div>'
      +'<div style="font-size:.82rem;color:var(--text);margin-bottom:10px;">'+r.body+'</div>'
      +'<div style="font-size:.75rem;color:var(--muted);background:var(--card-bg);border-radius:6px;padding:8px 12px;">💡 '+r.nota+'</div>'
      +'</div>';
    res.style.display='block';
    document.getElementById('dec-reset-btn').style.display='inline-block';
  }
  function decReset() {
    decGo(0);
    document.getElementById('dec-reset-btn').style.display='none';
    document.getElementById('dec-result').style.display='none';
    document.getElementById('dec-q0').style.display='block';
  }
  