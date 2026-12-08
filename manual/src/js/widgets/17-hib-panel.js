
  (function(){
    var queries=[
      {q:'Art. 6(2)(b) AI Act',bm25:'🟢 MUY ALTO — coincidencia exacta de la cita legal: "Art.", "6", "(2)", "(b)", "AI", "Act". TF-IDF dará score muy alto al documento que contiene exactamente esta referencia.',vec:'🔴 BAJO — el embedding no puede distinguir "Art. 6(2)(a)" de "Art. 6(2)(b)". Los vectores son semánticamente similares porque ambas son referencias legales al mismo artículo.',winner:'BM25',why:'Cuando la búsqueda requiere coincidencia exacta de identificadores (artículos, cláusulas, referencias), BM25 es insustituible. Un embedding no puede capturar la diferencia entre sub-apartados del mismo artículo.'},
      {q:'¿Cómo saber si un sistema es de alto riesgo?',bm25:'🔴 BAJO — ninguna palabra clave de la query ("cómo", "saber", "si") coincide exactamente con los términos técnicos del corpus. "alto riesgo" podría tener buen score si aparece en los documentos.',vec:'🟢 ALTO — el embedding entiende la intención: "cómo saber si" → criterios de clasificación. Recuperará documentos que expliquen los criterios de alto riesgo aunque no usen las mismas palabras.',winner:'Vectorial',why:'Queries en lenguaje natural con intención conceptual son el territorio de la búsqueda vectorial. El usuario pregunta por un proceso, no por un término exacto.'},
      {q:'BERT-family domain adaptation',bm25:'🟢 ALTO — "BERT-family" es un término técnico específico con alta TF-IDF (infrecuente en el corpus general). "domain adaptation" también es un término técnico distintivo.',vec:'🟡 MEDIO — el embedding conoce BERT y domain adaptation como conceptos relacionados, pero puede recuperar documentos sobre fine-tuning general que no mencionan explícitamente BERT.',winner:'Híbrida (ventaja BM25)',why:'Términos técnicos específicos del dominio técnico favorecen a BM25. La búsqueda híbrida aprovecha la precisión léxica de BM25 mientras la vectorial complementa con contexto semántico.'},
      {q:'¿Qué requisitos hay para los proveedores de IA?',bm25:'🔴 BAJO — "requisitos", "proveedores" son palabras comunes con bajo IDF. La query no contiene términos técnicos que discriminen bien.',vec:'🟢 ALTO — el embedding entiende que "requisitos para proveedores" → obligaciones, compliance, AI Act. Recuperará documentos sobre obligaciones legales aunque usen vocabulario distinto.',winner:'Vectorial',why:'Preguntas genéricas sobre obligaciones o requisitos son consultas conceptuales donde la semántica importa más que las palabras exactas. El vectorial supera claramente al léxico aquí.'},
      {q:'error 429 rate limit exceeded',bm25:'🟢 MUY ALTO — "429" es un código de estado HTTP con TF-IDF altísimo (rarísimo en corpus técnicos genéricos). "rate limit exceeded" es una cadena exacta que aparece literalmente en logs y documentación.',vec:'🔴 BAJO — el embedding puede no haber visto suficientes ejemplos de "429" como código HTTP. La similitud semántica puede confundir con otros errores HTTP.',winner:'BM25',why:'Códigos de error exactos, mensajes de log literales y códigos numéricos son casos paradigmáticos de búsqueda léxica. El número exacto importa más que la semántica del concepto.'},
      {q:'¿Cómo manejar errores de la API?',bm25:'🟡 MEDIO — "errores", "API" tienen TF-IDF moderado. "manejar" es una palabra común de bajo valor.',vec:'🟢 ALTO — el embedding captura la intención: manejo de errores → retry logic, circuit breaker, exponential backoff, exception handling. Recupera documentos técnicos relacionados aunque usen terminología distinta.',winner:'Híbrida (ventaja vectorial)',why:'La query busca un concepto (estrategias de manejo de errores) no un término. La búsqueda vectorial recupera la semántica del problema; BM25 añade precisión para los términos técnicos específicos que aparezcan.'}
    ];
    var winners={BM25:'#86efac',Vectorial:'#93c5fd','Híbrida (ventaja BM25)':'#fbbf24','Híbrida (ventaja vectorial)':'#fbbf24'};
    window.hibShow=function(n){
      document.querySelectorAll('.hib-btn').forEach(function(b){
        var h=parseInt(b.getAttribute('data-h'));
        b.style.background=h===n?'rgba(34,197,94,.3)':'rgba(255,255,255,.08)';
        b.style.borderColor=h===n?'rgba(34,197,94,.6)':'rgba(255,255,255,.2)';
        b.style.color=h===n?'#86efac':'rgba(255,255,255,.7)';
      });
      var q=queries[n];
      var wc=winners[q.winner]||'#fbbf24';
      document.getElementById('hib-panel').innerHTML=
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:10px;">'
        +'<div><div style="font-size:.72rem;font-weight:700;color:#86efac;margin-bottom:5px;text-transform:uppercase;letter-spacing:.04em;">BM25 — léxica</div>'
        +'<div style="font-size:.76rem;color:rgba(255,255,255,.8);line-height:1.6;background:rgba(34,197,94,.08);border-radius:6px;padding:8px 10px;">'+q.bm25+'</div></div>'
        +'<div><div style="font-size:.72rem;font-weight:700;color:#93c5fd;margin-bottom:5px;text-transform:uppercase;letter-spacing:.04em;">Vectorial — semántica</div>'
        +'<div style="font-size:.76rem;color:rgba(255,255,255,.8);line-height:1.6;background:rgba(37,99,235,.08);border-radius:6px;padding:8px 10px;">'+q.vec+'</div></div>'
        +'</div>'
        +'<div style="background:rgba(255,255,255,.05);border-left:3px solid '+wc+';border-radius:0 6px 6px 0;padding:8px 12px;font-size:.76rem;">'
        +'<strong style="color:'+wc+';">Motor ganador: '+q.winner+'</strong><br>'
        +'<span style="color:rgba(255,255,255,.75);">'+q.why+'</span>'
        +'</div>';
    };
    hibShow(0);
  })();
  