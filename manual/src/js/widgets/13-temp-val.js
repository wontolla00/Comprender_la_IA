
  (function(){
    var tokens=["el","la","un","una","es","son","en","de","y","que","con","para","por","los","las","se","del","al","su","más"];
    var baseProbs=[0.28,0.18,0.12,0.09,0.07,0.05,0.05,0.04,0.04,0.03,0.02,0.02,0.02,0.01,0.01,0.01,0.01,0.01,0.01,0.01];
    var descs={
      "0":"Temperatura 0 — Determinista. El modelo siempre elige el token más probable. Sin variación entre ejecuciones. Útil para: extracción de datos, código, tareas donde la respuesta correcta es única. Riesgo: puede quedar atrapado en bucles repetitivos.",
      "0.3":"Temperatura 0.3 — Conservadora. Muy poca aleatoriedad. Respuestas predecibles y consistentes. Recomendado para: clasificación, extracción, preguntas factuales.",
      "0.7":"Temperatura 0.7 — Equilibrada. Balance entre coherencia y variedad. El valor por defecto de la mayoría de los modelos. Recomendado para: asistentes conversacionales, resúmenes, análisis.",
      "1.0":"Temperatura 1.0 — Fiel a la distribución original. Sin escalar. El modelo muestrea directamente de la distribución aprendida. Todos los tokens mantienen su peso relativo aprendido.",
      "1.5":"Temperatura 1.5 — Creativa. Alta variedad, más sorpresas. Ocasionalmente incoherente. Útil para: brainstorming, generación creativa donde la originalidad importa más que la corrección.",
      "2.0":"Temperatura 2.0 — Caótica. La distribución se aplana tanto que tokens improbables tienen casi la misma oportunidad que los probables. Raramente útil en producción."
    };
    var sampDescs=["<strong>Greedy:</strong> siempre se selecciona el token con mayor probabilidad. Sin aleatoriedad. Equivalente a temperatura=0. Determinista pero puede producir texto repetitivo o circular.","<strong>Top-k:</strong> se consideran solo los k tokens más probables (típicamente k=40-50). Los tokens fuera del top-k se descartan completamente. Limita los outliers extremos pero el umbral es fijo independientemente de la distribución.","<strong>Top-p / Nucleus sampling:</strong> se selecciona el conjunto mínimo de tokens cuya probabilidad acumulada supera p (típicamente p=0.9-0.95). Adaptativo: en distribuciones concentradas elige pocos tokens; en distribuciones planas, más. Preferido en la mayoría de sistemas en producción."];
    function softmax(logits, temp){
      if(temp===0) temp=0.001;
      var scaled=logits.map(function(l){return l/temp;});
      var maxL=Math.max.apply(null,scaled);
      var exp=scaled.map(function(s){return Math.exp(s-maxL);});
      var sum=exp.reduce(function(a,b){return a+b;},0);
      return exp.map(function(e){return e/sum;});
    }
    function logits_from_probs(probs){
      return probs.map(function(p){return Math.log(p+1e-10);});
    }
    var logits=logits_from_probs(baseProbs);
    var colors=["#a78bfa","#818cf8","#60a5fa","#34d399","#fbbf24","#f87171","#fb923c","#c084fc","#4ade80","#38bdf8","#a78bfa","#818cf8","#60a5fa","#34d399","#fbbf24","#f87171","#fb923c","#c084fc","#4ade80","#38bdf8"];
    window.tempUpdate=function(val){
      var temp=val/10;
      document.getElementById('temp-val').textContent=temp.toFixed(1);
      var probs=softmax(logits,temp);
      var maxP=Math.max.apply(null,probs);
      var bars=document.getElementById('temp-bars');
      bars.innerHTML='';
      for(var i=0;i<Math.min(12,tokens.length);i++){
        var h=Math.round((probs[i]/maxP)*88)+4;
        bars.innerHTML+='<div style="display:flex;flex-direction:column;align-items:center;flex:1;min-width:0;"><div style="width:100%;height:'+h+'px;background:'+colors[i]+';border-radius:3px 3px 0 0;transition:height .3s;"></div><div style="font-size:.58rem;color:rgba(255,255,255,.6);margin-top:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%;text-align:center;">'+tokens[i]+'</div></div>';
      }
      var tKey=temp<=0.1?"0":temp<=0.4?"0.3":temp<=0.85?"0.7":temp<=1.1?"1.0":temp<=1.7?"1.5":"2.0";
      document.getElementById('temp-desc').textContent=descs[tKey]||descs["0.7"];
    };
    window.sampShow=function(n){
      document.querySelectorAll('.samp-card').forEach(function(c){
        var s=parseInt(c.getAttribute('data-s'));
        c.style.background=s===n?'rgba(167,139,250,.3)':'rgba(255,255,255,.07)';
        c.style.border=s===n?'1px solid #a78bfa':'1px solid rgba(255,255,255,.2)';
      });
      document.getElementById('samp-desc').innerHTML=sampDescs[n];
    };
    tempUpdate(7);
    sampShow(2);
  })();
  