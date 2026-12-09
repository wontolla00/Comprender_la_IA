
  (function(){
    var metrics=[
      {id:"rg-f",vid:"rv-f",lbl:"Faithfulness",thr:1.0},
      {id:"rg-a",vid:"rv-a",lbl:"Answer Relevance",thr:0.75},
      {id:"rg-c",vid:"rv-c",lbl:"Context Recall",thr:0.80},
      {id:"rg-p",vid:"rv-p",lbl:"Context Precision",thr:0.70}
    ];
    var colors=["#6366f1","#10b981","#f59e0b","#8b5cf6"];
    function getColor(v,thr){return v>=thr?"#10b981":v>=thr*0.75?"#f59e0b":"#ef4444";}
    function render(){
      var vals=metrics.map(function(m){return parseFloat(document.getElementById(m.id).value)/100;});
      var bars=document.getElementById("rgs-bars");
      bars.innerHTML="";
      metrics.forEach(function(m,i){
        var v=vals[i];
        var color=getColor(v,m.thr);
        document.getElementById(m.vid).textContent=v.toFixed(2);
        document.getElementById(m.vid).style.color=color;
        var row=document.createElement("div");row.className="rg-bar-row";
        var bg=document.createElement("div");bg.className="rg-bar-bg";
        var fill=document.createElement("div");fill.className="rg-bar-fill";
        fill.style.width=(v*100)+"%";fill.style.background=colors[i];
        bg.appendChild(fill);
        var lbl=document.createElement("span");lbl.style.cssText="font-size:9px;color:#64748b;width:130px;flex-shrink:0";lbl.textContent=m.lbl;
        row.appendChild(lbl);row.appendChild(bg);
        var vs=document.createElement("span");vs.style.cssText="font-size:9px;color:"+color+";width:30px;text-align:right";vs.textContent=v.toFixed(2);
        row.appendChild(vs);bars.appendChild(row);
      });
      var f=vals[0],a=vals[1],c=vals[2],p=vals[3];
      var diag=document.getElementById("rgs-diag");
      var msg,color,border;
      if(f<0.75){
        msg="<strong>🔴 Posible alucinación</strong>Faithfulness bajo ("+f.toFixed(2)+"): hay afirmaciones de la respuesta sin soporte en el contexto recuperado. Las causas posibles son varias (el modelo completa con su memoria, el prompt, contexto insuficiente o con ruido, o el propio evaluador): revisa casos concretos antes de decidir dónde está el problema, y comprueba si el prompt instruye al modelo a citar fuentes.";
        color="#2e100a";border="#ef4444";
      } else if(c<0.65){
        msg="<strong>🔴 Retrieval incompleto</strong>Context Recall bajo ("+c.toFixed(2)+"): el sistema no está recuperando los fragmentos relevantes. Es probable que el problema esté en la recuperación (embedding, chunking, cobertura), no en el LLM. Revisa: tamaño de chunk, modelo de embedding, umbral de similitud, y cobertura del corpus.";
        color="#2e100a";border="#ef4444";
      } else if(p<0.55){
        msg="<strong>🟡 Ruido en el contexto</strong>Context Precision bajo ("+p.toFixed(2)+"): se recuperan fragmentos irrelevantes que contaminan el contexto. Añade re-ranking (CrossEncoder) o ajusta el umbral de similitud para filtrar ruido antes de pasar al LLM.";
        color="#3d2c06";border="#f59e0b";
      } else if(a<0.65){
        msg="<strong>🟡 Respuesta no contesta la pregunta</strong>Answer Relevance bajo ("+a.toFixed(2)+"): el modelo entiende el contexto pero no responde lo que se pregunta. Revisa el prompt del sistema y considera descomponer preguntas complejas (step-back prompting).";
        color="#3d2c06";border="#f59e0b";
      } else if(f<1){
        msg="<strong>🟡 Afirmaciones sin respaldo</strong>Faithfulness "+f.toFixed(2)+": alguna afirmación de la respuesta no está respaldada por el contexto. En respuestas cortas ya cuenta como fallo; en largas, calibra el umbral con tu golden dataset.";
        color="#3d2c06";border="#f59e0b";
      } else {
        msg="<strong>✅ Sistema saludable</strong>Todas las métricas dentro de umbrales. Faithfulness "+f.toFixed(2)+" · Context Recall "+c.toFixed(2)+" · Precision "+p.toFixed(2)+" · Relevance "+a.toFixed(2)+". Monitoriza en producción con muestras semanales.";
        color="#0a2e28";border="#10b981";
      }
      diag.innerHTML=msg;diag.style.background=color;diag.style.borderLeftColor=border;diag.style.color="#d1d5db";
    }
    window.rgsUpdate=render;render();
  })();
  