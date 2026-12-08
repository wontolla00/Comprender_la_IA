
  (function(){
    var chunks=[
      {t:"Art.17 RGPD: plazo de acceso 1 mes",rel:0.92,grp:0},
      {t:"Solicitudes de acceso: respuesta en 30 días",rel:0.88,grp:0},
      {t:"Derecho de acceso a datos: 1 mes ampliable",rel:0.85,grp:0},
      {t:"Art.17: derechos del interesado, acceso y rectificación",rel:0.79,grp:0},
      {t:"Protección de datos: principios básicos del RGPD",rel:0.72,grp:1},
      {t:"Multas RGPD: hasta 4% del volumen de negocio anual",rel:0.65,grp:2},
      {t:"Delegado de Protección de Datos: cuándo es obligatorio",rel:0.58,grp:2},
      {t:"Transferencias internacionales: cláusulas contractuales tipo",rel:0.45,grp:3}
    ];
    function sim(a,b){return a.grp===b.grp?0.85:0.15;}
    function mmr(lam){
      var sel=[],remaining=chunks.slice();
      for(var k=0;k<4;k++){
        var best=-1,bestScore=-Infinity;
        for(var i=0;i<remaining.length;i++){
          var r=remaining[i];
          var maxSim=sel.length===0?0:Math.max.apply(null,sel.map(function(s){return sim(r,s);}));
          var score=lam*r.rel-(1-lam)*maxSim;
          if(score>bestScore){bestScore=score;best=i;}
        }
        sel.push(remaining[best]);remaining.splice(best,1);
      }
      return sel;
    }
    function render(){
      var lam=parseFloat(document.getElementById("mmr-slider").value)/10;
      document.getElementById("mmr-val").textContent=lam.toFixed(1);
      var note=lam>=0.9?"Relevancia pura — posible redundancia":lam>=0.6?"Equilibrio recomendado":lam>=0.3?"Diversidad alta":"Diversidad máxima — ignora relevancia";
      document.getElementById("mmr-note").textContent=note;
      var sel=mmr(lam);
      var selSet=new Set(sel.map(function(c){return c.t;}));
      var grid=document.getElementById("mmr-grid");
      grid.innerHTML="";
      chunks.forEach(function(c){
        var d=document.createElement("div");
        d.className="mm-chip"+(selSet.has(c.t)?" mm-sel":"");
        d.innerHTML='<div>'+c.t+'</div><div class="mm-rel" style="color:'+(selSet.has(c.t)?"#6366f1":"#4b5563")+'">rel: '+c.rel.toFixed(2)+(selSet.has(c.t)?" ✓":"")+'</div>';
        grid.appendChild(d);
      });
      var res="Top-4 seleccionados con λ="+lam.toFixed(1)+": ";
      res+=sel.map(function(c,i){return(i+1)+". "+c.t.substring(0,30)+"…"}).join(" | ");
      document.getElementById("mmr-result").textContent=res;
    }
    window.mmrUpdate=render;render();
  })();
  