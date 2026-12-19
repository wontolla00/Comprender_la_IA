
  (function(){
    var weeks=[
      {label:"S1",phase:0,title:"Fundamentos del LLM y primera llamada",hours:"2.25h",desc:"Sesión 1: Cap. 0 completo — cómo funciona un LLM, tokenización, temperatura, alucinaciones.<br>Sesión 2: Cap. 1 (primer bloque) — el problema que RAG resuelve y el pipeline básico.<br>Sesión 3: Primera llamada a la API con tu clave. Experimento de temperatura y prompting básico."},
      {label:"S2",phase:0,title:"RAG: fases y chunking",hours:"2.25h",desc:"Sesión 1: Cap. 1.2-1.3 — el pipeline RAG frente a tu ETL y sus fases en detalle.<br>Sesión 2: Cap. 1.4 — el chunking en profundidad.<br>Sesión 3: Ejercicio práctico (Cap. 1.5): pipeline RAG mínimo ejecutable con tus propios documentos."},
      {label:"S3",phase:0,title:"Embeddings y evaluación",hours:"2.25h",desc:"Sesión 1: Cap. 2 — espacio vectorial, similitud coseno, embeddings de código e imágenes.<br>Sesión 2: Cap. 3.1-3.3 — las cuatro dimensiones de calidad y el golden dataset.<br>Sesión 3: Construye la primera versión de tu golden dataset (20-30 pares Q&A; el Mes 2 del plan lo amplía a 30-50) sobre un corpus propio."},
      {label:"S4",phase:0,title:"Métricas y linaje",hours:"2.25h",desc:"Sesión 1: Cap. 3.4-3.7 — métricas de evaluación (RAGAS, Faithfulness, Context Recall), pipeline continuo, calidad del corpus y umbrales.<br>Sesión 2: Cap. 4 — linaje, logging y el AI Act básico (§4.5).<br>Sesión 3: Ejecuta RAGAS sobre tu pipeline. Identifica el punto de fallo principal."},
      {label:"S5",phase:1,title:"Atención, contexto y temperatura",hours:"2.25h",desc:"Sesión 1: Cap. 5.1-5.3 — mecanismo de atención, generación token a token.<br>Sesión 2: Cap. 5.4-5.5 — temperatura, top-p, ventana de contexto.<br>Sesión 3: Experimentos controlados con temperatura y tamaño de contexto en tu RAG."},
      {label:"S6",phase:1,title:"Lost in the middle y fine-tuning",hours:"2.25h",desc:"Sesión 1: Cap. 5.5b — lost in the middle, umbrales y estrategias de ordenación.<br>Sesión 2: Cap. 5.7 — fine-tuning: cuándo tiene sentido, LoRA, QLoRA.<br>Sesión 3: Prueba el ejercicio de fine-tuning con LoRA del Cap. 5.7.7."},
      {label:"S7",phase:1,title:"Búsqueda avanzada",hours:"2.25h",desc:"Sesión 1: Cap. 6.1-6.2 — búsqueda semántica y búsqueda híbrida BM25+vectorial.<br>Sesión 2: Cap. 6.3-6.4 — re-ranking, MMR e índices ANN.<br>Sesión 3: Implementa búsqueda híbrida en tu pipeline. Mide el delta en Recall@5."},
      {label:"S8",phase:1,title:"GraphRAG y diagnóstico RAG",hours:"2.25h",desc:"Sesión 1: Cap. 6.6 — GraphRAG: cuándo y cómo.<br>Sesión 2: Cap. 7.1-7.2 — los cinco puntos de fallo y técnicas de optimización por capa.<br>Sesión 3: Auditoría completa de tu pipeline: identifica los tres mejores puntos de mejora."},
      {label:"S9",phase:1,title:"Prompting y evaluación avanzada",hours:"2.25h",desc:"Sesión 1: Cap. 8.1-8.3 — prompt engineering sistemático, CoT, few-shot.<br>Sesión 2: Cap. 8.4-8.4c — evaluación de prompts, A/B testing, zero-shot.<br>Sesión 3: Crea tu protocolo de evaluación de prompts. A/B test de dos variantes en tu golden dataset."},
      {label:"S10",phase:2,title:"Modelos de razonamiento",hours:"2.25h",desc:"Sesión 1: Cap. 9.1-9.4 — qué son, para qué sirven, cómo cambiar el prompting.<br>Sesión 2: Cap. 9.5-9.6 — selección de modelo y pipeline de entrenamiento.<br>Sesión 3: Experimenta con un modelo de razonamiento actual (ver la guía de selección del Cap. 9.5) en tus casos de uso."},
      {label:"S11",phase:2,title:"Agentes y pipelines agenticos",hours:"2.25h",desc:"Sesión 1: Cap. 10.1-10.3 — qué son los agentes, tool use, multi-step.<br>Sesión 2: Cap. 10.4-10.6 — arquitecturas de agentes, patrón sándwich para agentes y trazabilidad.<br>Sesión 3: Construye un agente simple con tool use que consulte tu corpus RAG."},
      {label:"S12",phase:2,title:"La escalera y coste de agentes",hours:"2.25h",desc:"Sesión 1: Cap. 9.7-9.9 — agentes en pipelines, coste cuasi-cuadrático, La Escalera de la IA.<br>Sesión 2: Cap. 10.7-10.8 — HITL en agentes, frameworks vs. custom.<br>Sesión 3: Evalúa tu agente con los requisitos de trazabilidad del Cap. 10.6. Calcula el coste real con la Calculadora del Apéndice A."},
      {label:"S13",phase:3,title:"Criticidad y arquitectura de producción",hours:"2.25h",desc:"Sesión 1: Cap. 11 — los cuatro niveles de criticidad y requisitos mínimos.<br>Sesión 2: Cap. 12.1-12.3 — el modelo sándwich, implementación completa.<br>Sesión 3: Clasifica tu sistema en el nivel de criticidad correcto. Diseña la arquitectura sándwich específica."},
      {label:"S14",phase:3,title:"Circuit breaker, clasificadores y PII",hours:"2.25h",desc:"Sesión 1: Cap. 12.4-12.5 — circuit breaker y antipatrones del sándwich.<br>Sesión 2: Cap. 12.4b — clasificadores especializados vs. LLMs, domain adaptation.<br>Sesión 3: Implementa un clasificador pre-input básico. Prueba con inputs adversariales."},
      {label:"S15",phase:3,title:"QA, golden dataset y monitorización",hours:"2.25h",desc:"Sesión 1: Cap. 13.1-13.3 — cuatro dimensiones, golden dataset robusto, evaluación automatizada.<br>Sesión 2: Cap. 13.4-13.6 — taxonomía de errores, pruebas adversariales, dashboard.<br>Sesión 3: Construye el pipeline de evaluación continua para tu sistema."},
      {label:"S16",phase:3,title:"Supervisión humana y gobernanza",hours:"2.25h",desc:"Sesión 1: Cap. 14.1-14.3 — los tres paradigmas de supervisión, interfaces que funcionan.<br>Sesión 2: Cap. 14.4-14.5 — escalado automático a revisión humana, infraestructura.<br>Sesión 3: Diseña el protocolo HOTL para tu sistema. Implementa las métricas del dashboard de compliance."},
      {label:"S17",phase:3,title:"MLOps RAG y ciclos de vida",hours:"2.25h",desc:"Sesión 1: Cap. 15.1-15.3 — los tres ciclos de vida y gestión de corpus.<br>Sesión 2: Cap. 15.4-15.6 — CI/CD para RAG, caching y costes (15.4b-c), gestión de índices y herramientas MLOps.<br>Sesión 3: Implementa un pipeline de actualización automatizada para tu corpus."},
      {label:"S18",phase:3,title:"AI Act y regulación",hours:"2.25h",desc:"Sesión 1: Cap. 16.1-16.3 — arquitectura del AI Act, clasificación de riesgo, alto riesgo.<br>Sesión 2: Cap. 16.4-16.7 — GPAI, plan de acción, ecosistema regulatorio global.<br>Sesión 3: Completa la evaluación de riesgo de tu sistema. Identifica las obligaciones concretas que aplican."},
      {label:"S19",phase:4,title:"Roles, mercado y portfolio",hours:"2.25h",desc:"Sesión 1: Cap. 17 — los cuatro roles emergentes, competencias y mercado laboral.<br>Sesión 2: Cap. 19.1-19.3 — proyectos de portfolio con impacto real.<br>Sesión 3: Elige tu proyecto de portfolio principal. Define el problema, el stack y la métrica de éxito."},
      {label:"S20",phase:4,title:"Entrevistas, señal y construcción en público",hours:"2.25h",desc:"Sesión 1: Cap. 19.4 — preguntas de entrevista que más importan y cómo responderlas.<br>Sesión 2: Cap. 19.5 — construir en público: la señal a largo plazo.<br>Sesión 3: Publica la primera versión de tu proyecto. Escribe el primer post técnico describiendo lo que construiste y aprendiste."},
      {label:"S21",phase:4,title:"Profundidad: conservadurismo y riesgos sistémicos",hours:"2.25h",desc:"Sesión 1: Cap. 20.1-20.3 — conservadurismo estadístico, aplanamiento argumentativo y delegación cognitiva.<br>Sesión 2: Cap. 20.4-20.6 — geometría cultural de embeddings, model collapse, respuestas prácticas.<br>Sesión 3: Aplica el protocolo de fricción cognitiva intencional a tu flujo de trabajo habitual con IA."},
      {label:"S22",phase:4,title:"Revisión y proyecto final",hours:"2.25h",desc:"Sesión 1: Revisa los capítulos donde tu autoevaluación fue más baja. Completa el Apéndice B.<br>Sesión 2: Prepara la documentación técnica completa de tu proyecto de portfolio.<br>Sesión 3: Presentación o demo del proyecto. Compártelo públicamente. Solicita feedback técnico."},
      {label:"S23",phase:4,title:"Iterar y profundizar",hours:"2.25h",desc:"Sesión 1: Identifica el módulo o técnica que más impacto tiene en tu proyecto. Profundiza con los papers del Apéndice C.<br>Sesión 2: Mejora tu sistema con una técnica que no habías implementado (ej. re-ranking, GraphRAG, RAFT).<br>Sesión 3: Documenta las mejoras como segundo post técnico o actualización del repositorio."},
      {label:"S24",phase:4,title:"Plan de mantenimiento y crecimiento",hours:"2.25h",desc:"Sesión 1: Diseña el plan de mantenimiento de tu sistema en producción (los tres ciclos del Cap. 15.1).<br>Sesión 2: Define tu próximo objetivo de aprendizaje: ¿especialización en agentes, evaluación, MLOps, regulación?<br>Sesión 3: Cierre del plan de 6 meses. Revisión de lo construido, lo aprendido y el siguiente hito."}
    ];
    var phaseColors=["rgba(37,99,235,.7)","rgba(124,58,237,.7)","rgba(220,38,38,.7)","rgba(14,116,144,.7)","rgba(16,185,129,.7)"];
    var phaseNames=["Módulo 1","Módulo 2","Módulo 2-3","Módulo 3","Módulo 4-5"];
    var phaseBorders=["#60a5fa","#a78bfa","#f87171","#22d3ee","#34d399"];
    var cur=0;
    function renderWeeks(){
      var el=document.getElementById('p6m-weeks');
      el.innerHTML='';
      weeks.forEach(function(w,i){
        var btn=document.createElement('div');
        btn.setAttribute('data-wi',i);
        btn.style.cssText='width:32px;height:32px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:.65rem;font-weight:700;cursor:pointer;transition:all .2s;border:2px solid '+(i===cur?phaseBorders[w.phase]:'rgba(255,255,255,.15)')+';background:'+(i===cur?phaseColors[w.phase]:'rgba(255,255,255,.06)')+';color:'+(i===cur?'#fff':'rgba(255,255,255,.5)')+';';
        btn.textContent=w.label;
        btn.onclick=function(){p6mShow(i);};
        el.appendChild(btn);
      });
    }
    window.p6mShow=function(n){
      cur=n; renderWeeks();
      var w=weeks[n];
      var pct=Math.round(((n+1)/weeks.length)*100);
      document.getElementById('p6m-bar').style.width=pct+'%';
      document.getElementById('p6m-panel').innerHTML=
        '<div style="display:flex;align-items:center;gap:10px;margin-bottom:12px;">'
        +'<div style="background:'+phaseColors[w.phase]+';border:2px solid '+phaseBorders[w.phase]+';border-radius:8px;padding:6px 12px;font-size:.72rem;font-weight:700;">'+phaseNames[w.phase]+'</div>'
        +'<div style="font-size:.72rem;color:rgba(255,255,255,.5);">'+w.hours+' esta semana</div>'
        +'<div style="margin-left:auto;font-size:.72rem;color:rgba(255,255,255,.4);">'+pct+'% completado</div>'
        +'</div>'
        +'<div style="font-weight:700;font-size:.92rem;margin-bottom:10px;color:'+phaseBorders[w.phase]+';">'+w.label+' — '+w.title+'</div>'
        +'<div style="font-size:.78rem;color:rgba(255,255,255,.82);line-height:1.8;">'+w.desc+'</div>';
    };
    window.p6mNext=function(){if(cur<weeks.length-1)p6mShow(cur+1);};
    window.p6mPrev=function(){if(cur>0)p6mShow(cur-1);};
    renderWeeks(); p6mShow(0);
  })();
  