
  (function(){
    var qdVals=[100,500,1000,5000,10000,50000,100000,500000,1000000];
    var tokVals=[500,1000,2000,4000,8000,16000,32000,64000];
    var outVals=[100,250,500,1000,2000,4000];
    var mdlIn={frontier:2,mid:0.10,razon:10,local:0.8}; var mdlOut={frontier:10,mid:0.50,razon:50,local:0.8};
    var mdlLabel={frontier:'Equilibrio ($2 in / $10 out por Mtok)',mid:'Volumen ($0.10 / $0.50)',razon:'Máxima capacidad ($10 / $50)',local:'Self-hosted (~$0.8/Mtok estimado)'};
    var arcMult={rag:1,agente:8,ft:0.7,ctx:1};
    var arcLabel={rag:'RAG estándar (1×)',agente:'Agente 5 pasos (~8× por contexto acumulado)',ft:'Fine-tuned (~0.7× contexto reducido)',ctx:'Contexto largo (factor tok aplicado directamente)'};
    function fmt(n){
      if(n<1)return'$'+n.toFixed(3);
      if(n<10)return'$'+n.toFixed(2);
      if(n<1000)return'$'+Math.round(n);
      if(n<100000)return'$'+(n/1000).toFixed(1)+'K';
      return'$'+(n/1000000).toFixed(2)+'M';
    }
    window.calcUpdate=function(){
      var qdIdx=parseInt(document.getElementById('qd-slider').value);
      var tokIdx=parseInt(document.getElementById('tok-slider').value);
      var outIdx=parseInt(document.getElementById('out-slider').value);
      var qd=qdVals[qdIdx]; var tok=tokVals[tokIdx]; var out=outVals[outIdx];
      document.getElementById('qd-val').textContent=qd.toLocaleString('es-ES');
      document.getElementById('tok-val').textContent=tok.toLocaleString('es-ES');
      document.getElementById('out-val').textContent=out.toLocaleString('es-ES');
      var mdlEl=document.querySelector('input[name=mdl]:checked');
      var arcEl=document.querySelector('input[name=arc]:checked');
      if(!mdlEl||!arcEl)return;
      var mdl=mdlEl.value; var arc=arcEl.value;
      var pIn=mdlIn[mdl]; var pOut=mdlOut[mdl];
      var mult=arcMult[arc];
      var inTok=tok*mult; var outTokEff=out;
      var costPerQ=(inTok*pIn/1e6)+(outTokEff*pOut/1e6);
      var dia=costPerQ*qd;
      var mes=dia*30; var anio=dia*365;
      document.getElementById('c-dia').textContent=fmt(dia);
      document.getElementById('c-mes').textContent=fmt(mes);
      document.getElementById('c-anio').textContent=fmt(anio);
      var desglose='<strong>Desglose por consulta:</strong> ';
      desglose+=inTok.toLocaleString('es-ES')+' tok entrada × $'+pIn.toFixed(2)+'/Mtok = $'+(inTok*pIn/1e6).toFixed(5);
      desglose+=' | '+outTokEff.toLocaleString('es-ES')+' tok salida × $'+pOut.toFixed(2)+'/Mtok = $'+(outTokEff*pOut/1e6).toFixed(5);
      desglose+=' → <strong>$'+costPerQ.toFixed(5)+' / consulta</strong>';
      desglose+='<br><span style="color:rgba(255,255,255,.5);">Modelo: '+mdlLabel[mdl]+' | Arquitectura: '+arcLabel[arc]+'</span>';
      document.getElementById('calc-desglose').innerHTML=desglose;
      var avisos=[];
      if(arc==='agente')avisos.push('⚠ Los agentes acumulan historial en cada paso — el coste real puede ser 3-15× mayor dependiendo del número de iteraciones y su longitud.');
      if(mdl==='local')avisos.push('⚠ Self-hosted: el coste (~$0.8/Mtok) es una estimación del autor, no verificada, que asume GPU en cloud. Varía significativamente según hardware, utilización y región.');
      if(tok>16000)avisos.push('⚠ Con contexto largo, verifica el fenómeno lost-in-the-middle: la calidad puede degradarse en los fragmentos centrales (→ Cap. 5.5b).');
      if(mes>5000)avisos.push('💡 A este volumen considera: caché de prompts (la lectura de caché cuesta una fracción del input: ~10 % o menos en los precios de lista de Anthropic y OpenAI consultados en 10/2026), batching (−50 % en Anthropic y Google), y modelo más económico para clasificación previa.');
      document.getElementById('calc-aviso').innerHTML=avisos.join('<br>');
    };
    calcUpdate();
  })();
  