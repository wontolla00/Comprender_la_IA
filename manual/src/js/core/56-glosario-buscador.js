
(function(){
  function nrm(s){return (s||"").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");}
  function filtro(inputId, obtener, contadorId, palabra){
    var inp = document.getElementById(inputId);
    if (!inp) return;
    var items = obtener();
    var cont = document.getElementById(contadorId);
    var cache = items.map(function(el){ return nrm(el.textContent); });
    function aplicar(){
      var q = nrm(inp.value.trim());
      var vis = 0;
      for (var k = 0; k < items.length; k++){
        var ok = !q || cache[k].indexOf(q) !== -1;
        items[k].style.display = ok ? "" : "none";
        if (ok) vis++;
      }
      if (cont) cont.textContent = q ? (vis + " de " + items.length + " resultados") : "";
    }
    inp.addEventListener("input", aplicar);
    inp.addEventListener("search", aplicar);
  }
  function arrancar(){
    filtro("toc-filtro", function(){
      return Array.prototype.slice.call(document.querySelectorAll(".toc-item"));
    }, "toc-filtro-n");
    filtro("glos-buscador", function(){
      var glos = document.getElementById("glosario");
      var todos = Array.prototype.slice.call(document.querySelectorAll(".gterm"));
      if (!glos) return todos;
      return todos.filter(function(t){
        return glos.compareDocumentPosition(t) & Node.DOCUMENT_POSITION_FOLLOWING;
      });
    }, "glos-buscador-n");
    filtro("eq-buscador", function(){
      var t = document.getElementById("tabla-equiv-main");
      return t ? Array.prototype.slice.call(t.querySelectorAll("tbody tr")) : [];
    }, "eq-buscador-n");
  }
  if (document.readyState !== "loading") arrancar();
  else document.addEventListener("DOMContentLoaded", arrancar);
})();
