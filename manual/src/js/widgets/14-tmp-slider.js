
  (function(){
    var toks=["perro","gato","pájaro","ratón","pez","otro"];
    var logits=[2.8,2.3,1.5,0.9,0.4,-0.2];
    var colors=["#6366f1","#f59e0b","#10b981","#ef4444","#8b5cf6","#6b7280"];
    function softmax(l,t){
      if(t<0.01)t=0.01;
      var scaled=l.map(function(x){return x/t});
      var m=Math.max.apply(null,scaled);
      var exps=scaled.map(function(x){return Math.exp(x-m)});
      var s=exps.reduce(function(a,b){return a+b},0);
      return exps.map(function(x){return x/s});
    }
    function render(){
      var t=parseFloat(document.getElementById("tmp-slider").value)/10;
      document.getElementById("tmp-val").textContent=t.toFixed(1);
      var probs=softmax(logits,t);
      var bars=document.getElementById("tmp-bars");
      bars.innerHTML="";
      probs.forEach(function(p,i){
        var w=document.createElement("div");w.className="tm-bar-wrap";
        var b=document.createElement("div");b.className="tm-bar";
        b.style.height=(p*80+2)+"px";b.style.background=colors[i];b.style.opacity=t<0.3?0.5+p:0.7+p*0.3;
        var tk=document.createElement("div");tk.className="tm-tok";tk.textContent=toks[i];
        var pc=document.createElement("div");pc.className="tm-pct";pc.textContent=(p*100).toFixed(0)+"%";
        w.appendChild(b);w.appendChild(tk);w.appendChild(pc);bars.appendChild(w);
      });
      var m=document.getElementById("tmp-mode");
      var mode=t<0.25?"Casi determinista — el modelo elige casi siempre «"+toks[0]+"». Temperatura 0 no elimina alucinaciones: las vuelve consistentes.":
               t<0.6?"Equilibrio — fiable con algo de variedad. Recomendado para asistentes y resúmenes.":
               t<1.0?"Alta creatividad — útil para brainstorming. Más riesgo de alucinaciones.":
               "Comportamiento errático — solo para experimentación. Incoherencias frecuentes.";
      m.textContent=mode;
      m.style.background=t<0.25?"#1e2433":t<0.6?"#0a2e28":t<1.0?"#3d2c06":"#2e100a";
      m.style.color=t<0.25?"#9ca3af":t<0.6?"#2ec4a0":t<1.0?"#e8a825":"#e85c45";
    }
    window.tmpUpdate=render;render();
  })();
  