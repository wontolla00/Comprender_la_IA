
  (function(){
    // U-curve profiles: [inicio, 25%, 50% (nadir), 75%, final]
    // Values 0-100 representing relative retention
    var profiles = {
      // [window_size][task] = [pos0, pos1, pos2, pos3, pos4, pos5, pos6, pos7] (8 buckets)
      "4|rag":    [95, 85, 60, 40, 35, 45, 72, 92],
      "4|resumen":[88, 80, 72, 68, 65, 70, 78, 86],
      "4|razon":  [90, 82, 65, 52, 50, 58, 75, 89],
      "16|rag":   [97, 80, 48, 28, 22, 30, 58, 94],
      "16|resumen":[85, 75, 65, 58, 55, 60, 72, 83],
      "16|razon": [92, 78, 55, 38, 32, 40, 65, 90],
      "64|rag":   [98, 72, 35, 15, 10, 12, 38, 96],
      "64|resumen":[82, 70, 58, 48, 44, 50, 65, 80],
      "64|razon": [94, 74, 42, 22, 18, 24, 48, 93],
      "128|rag":  [98, 65, 25, 8,  5,  7,  25, 97],
      "128|resumen":[80, 65, 52, 42, 38, 44, 58, 78],
      "128|razon": [95, 70, 35, 15, 12, 16, 38, 94]
    };
    var taskLabels = {
      rag: "recuperación de hecho específico",
      resumen: "síntesis del contexto completo",
      razon: "razonamiento sobre el contexto"
    };
    var infos = {
      "4|rag": "En ventanas pequeñas (4K), el efecto lost-in-the-middle es moderado pero presente. El nadir (posición central) puede perder hasta un 60% de retención respecto al inicio. <strong>Estrategia:</strong> ordena los fragmentos más relevantes al inicio y al final del contexto. Para 4K, el riesgo es manejable con esta ordenación.",
      "4|resumen": "En tareas de resumen con 4K, el modelo tiene más incentivo a integrar todo el contexto — la curva U es más suave. La degradación central es menor (~20% respecto al inicio). El fenómeno existe pero es menos crítico.",
      "4|razon": "El razonamiento con cadena de pensamiento mejora la atención distribuida, pero la posición central sigue siendo menos atendida. Con 4K es manejable; el CoT compensa parcialmente el efecto.",
      "16|rag": "Con 16K tokens el fenómeno se acentúa. El nadir central puede caer a un 22-28% de la retención del inicio. En un corpus de 50 documentos de 300 tokens, los documentos en posición 15-35 corren riesgo real de ser ignorados. <strong>Estrategia:</strong> fragmentos críticos siempre en las primeras o últimas posiciones. Re-ranking previo obligatorio.",
      "16|resumen": "Para síntesis, 16K sigue siendo manejable con modelos modernos. La curva es más suave. Aun así, el centro tiene ~55-58% de retención — hay pérdida real de matices en documentos centrales.",
      "16|razon": "Razonamiento en 16K: el CoT ayuda pero no elimina el problema. El centro baja al 32-38%. Si el hecho clave para el razonamiento está en la posición central, el modelo puede saltárselo aunque esté presente.",
      "64|rag": "64K tokens es el umbral de riesgo alto. El nadir puede caer al 10% de retención — prácticamente invisible para el modelo. Un corpus de 200 fragmentos donde los fragmentos 50-150 son virtualmente ignorados es un sistema RAG defectuoso por diseño. <strong>Estrategia:</strong> re-ranking estricto (top-5-10 únicamente), fragmentos duplicados al inicio y final para información crítica.",
      "64|resumen": "Incluso para síntesis, 64K muestra degradación central significativa (44%). Los modelos entrenados específicamente para contextos largos (Gemini 1.5 Pro, Claude 3) mitigan parcialmente este efecto, pero no lo eliminan.",
      "64|razon": "Razonamiento en 64K: el nadir llega al 18%. El CoT ayuda en modelos de razonamiento (o1, R1) pero la mejora es parcial. Para tareas críticas, considera dividir en sub-tareas más pequeñas en lugar de un único contexto largo.",
      "128|rag": "⚠️ 128K con RAG: el nadir puede caer al 5% — el fragmento correcto puede estar presente y ser ignorado con 95% de probabilidad si cae en la posición central. NO usar RAG con 128K y muchos fragmentos. Usa 128K solo para documentos únicos donde el contexto completo es necesario (ej. análisis de contratos largos).",
      "128|resumen": "Síntesis en 128K: los modelos más avanzados mantienen ~38-42% en el centro, pero el 60% de degradación en información central es real. Para síntesis de documentos muy largos, considera un enfoque map-reduce: resumir secciones independientemente y luego sintetizar los resúmenes.",
      "128|razon": "Razonamiento en 128K: usar solo con modelos explícitamente entrenados para contextos largos y solo cuando el razonamiento multi-paso sobre el documento completo es imprescindible. El nadir del 12% implica que la mayoría de los hechos centrales son ignorados en el razonamiento."
    };
    function getColor(v) {
      if (v >= 70) return '#34d399';
      if (v >= 45) return '#fbbf24';
      return '#f87171';
    }
    window.litmUpdate = function() {
      var winEl = document.querySelector('input[name=litm-win]:checked');
      var taskEl = document.querySelector('input[name=litm-task]:checked');
      if (!winEl || !taskEl) return;
      var win = winEl.value, task = taskEl.value;
      var key = win + '|' + task;
      var prof = profiles[key] || profiles['16|rag'];
      var bars = document.getElementById('litm-bars');
      bars.innerHTML = '';
      var maxH = 88;
      var labels = ['0-12%','12-25%','25-37%','37-50%','50-62%','62-75%','75-87%','87-100%'];
      prof.forEach(function(v, i) {
        var h = Math.max(6, Math.round((v / 100) * maxH));
        var col = getColor(v);
        var div = document.createElement('div');
        div.style.cssText = 'flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;';
        div.innerHTML = '<div style="font-size:.6rem;color:rgba(255,255,255,.5);">' + v + '%</div>'
          + '<div style="width:100%;height:' + h + 'px;background:' + col + ';border-radius:3px 3px 0 0;transition:height .4s,background .3s;" title="Posición ' + labels[i] + ': ' + v + '% retención"></div>'
          + '<div style="font-size:.55rem;color:rgba(255,255,255,.3);text-align:center;white-space:nowrap;">' + (i === 0 ? '▶' : i === 7 ? '◀' : '') + '</div>';
        bars.appendChild(div);
      });
      var nadir = Math.min.apply(null, prof);
      var nadirPos = prof.indexOf(nadir);
      var posLabel = labels[nadirPos];
      var infoHtml = (infos[key] || '') + '<div style="margin-top:10px;background:rgba(220,38,38,.12);border:1px solid rgba(220,38,38,.3);border-radius:6px;padding:8px 11px;font-size:.74rem;">'
        + '<strong style="color:#f87171;">Punto de mayor riesgo:</strong> posición ' + posLabel + ' — retención de solo <strong style="color:#f87171;">' + nadir + '%</strong>. '
        + 'Tarea: ' + taskLabels[task] + ' en contexto de ' + win + 'K tokens.'
        + '</div>';
      document.getElementById('litm-info').innerHTML = infoHtml;
    };
    litmUpdate();
  })();
  