
  (function(){
    var recs={
      "dias|pocos|no":"<strong style='color:#34d399;font-size:1rem;'>✅ Contexto largo</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus pequeño y dinámico: inyecta todos los documentos directamente en el contexto. Sin pipeline de indexación, sin latencia de retrieval. Costo: tokens de entrada elevados por query. Viable hasta ~200 páginas con modelos de ventana grande.</p>",
      "dias|pocos|moderado":"<strong style='color:#34d399;font-size:1rem;'>✅ Contexto largo</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Con corpus pequeño y cambiante, el fine-tuning no es el mejor uso del budget. Contexto largo te da la misma cobertura sin coste de reentrenamiento cada vez que el corpus cambia.</p>",
      "dias|pocos|alto":"<strong style='color:#34d399;font-size:1rem;'>✅ Contexto largo + RAG como respaldo</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Con budget alto pero corpus pequeño y dinámico, el fine-tuning se quedará obsoleto rápido. Invierte el budget en un modelo de embedding de calidad para un RAG robusto, y contexto largo para los documentos más recientes.</p>",
      "dias|cientos|no":"<strong style='color:#60a5fa;font-size:1rem;'>✅ RAG estándar</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus dinámico de tamaño medio, sin budget de entrenamiento. RAG es la elección natural: escala bien, actualización incremental, sin reentrenamiento. Prioriza la calidad del chunking y el modelo de embedding.</p>",
      "dias|cientos|moderado":"<strong style='color:#60a5fa;font-size:1rem;'>✅ RAG estándar + RAFT si la calidad es crítica</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>RAG para las actualizaciones frecuentes + RAFT periódico (mensual/trimestral) sobre el subconjunto estable del corpus. RAFT mejora la calidad de grounding cuando el corpus tiene estructura predecible.</p>",
      "dias|miles|no":"<strong style='color:#60a5fa;font-size:1rem;'>✅ RAG con búsqueda híbrida</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>A esta escala, RAG con BM25+vectorial y re-ranking es el estándar. Considera GraphRAG si las relaciones entre entidades importan más que los fragmentos individuales.</p>",
      "meses|pocos|no":"<strong style='color:#34d399;font-size:1rem;'>✅ Contexto largo o RAG mínimo</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus pequeño y semi-estable. Contexto largo si los documentos caben; RAG simple si no. El cambio mensual no justifica un pipeline de indexación complejo.</p>",
      "meses|cientos|moderado":"<strong style='color:#fbbf24;font-size:1rem;'>✅ RAFT</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus de tamaño medio con cambios mensuales y budget para reentrenamiento periódico. RAFT genera el mejor ratio calidad/coste en inferencia. Reentrenar mensualmente es asumible.</p>",
      "meses|miles|alto":"<strong style='color:#fbbf24;font-size:1rem;'>✅ RAFT + RAG para actualizaciones incrementales</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Arquitectura híbrida: RAFT sobre el corpus estable, RAG para los documentos nuevos entre ciclos de reentrenamiento. Máxima calidad en inferencia + cobertura de novedades.</p>",
      "estable|pocos|no":"<strong style='color:#a78bfa;font-size:1rem;'>✅ Contexto largo o fine-tuning ligero</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus pequeño y estable. Contexto largo es lo más simple. Si la calidad de las respuestas es crítica, SFT con LoRA sobre los documentos clave puede mejorar el comportamiento sin coste elevado.</p>",
      "estable|cientos|moderado":"<strong style='color:#a78bfa;font-size:1rem;'>✅ Fine-tuning (SFT/LoRA) + RAFT</strong><p style='margin:8px 0 0;font-size:.78rem;color:rgba(255,255,255,.8);line-height:1.6;'>Corpus estable de tamaño medio con budget moderado. RAFT entrena el modelo para razonar con los documentos del corpus específico. Menor coste en inferencia que RAG puro y mayor calidad de grounding.</p>",
      "estable|miles|alto":"<strong style='color:#a78bfa;font-size:1rem;'>✅ Fine-tuning completo + RAG de respaldo</strong><p style='margin:8px 0 0;font-size:.78zm;color:rgba(255,255,255,.8);line-height:1.6;'>La combinación más potente para corpus estable y grande con budget. El modelo aprende el dominio profundamente. RAG como respaldo para casos edge que el fine-tuning no cubre completamente.</p>"
    };
    window.arcUpdate=function(){
      var q1=document.querySelector('input[name=q1]:checked');
      var q2=document.querySelector('input[name=q2]:checked');
      var q3=document.querySelector('input[name=q3]:checked');
      if(!q1||!q2||!q3) return;
      var key=q1.value+'|'+q2.value+'|'+q3.value;
      var rec=recs[key];
      var el=document.getElementById('arc-result');
      if(rec){
        el.innerHTML=rec;
      } else {
        el.innerHTML="<div style='color:rgba(255,255,255,.8);font-size:.78rem;line-height:1.6;'><strong style='color:#34d399;'>Combinación con múltiples opciones válidas.</strong><br>RAG estándar es un buen punto de partida para este perfil. Evalúa con tu golden dataset antes de invertir en fine-tuning.</div>";
      }
    };
  })();
  