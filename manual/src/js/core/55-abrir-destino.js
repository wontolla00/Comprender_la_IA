
(function(){
  function abrirDestino(){
    var h = location.hash;
    if (!h || h.length < 2) return;
    var el = document.getElementById(decodeURIComponent(h.slice(1)));
    if (!el || !el.closest) return;
    var d = el.closest('details'), alguno = false;
    while (d) { d.open = true; alguno = true; d = d.parentElement && d.parentElement.closest('details'); }
    if (alguno) setTimeout(function(){ el.scrollIntoView(); }, 0);
  }
  window.addEventListener('hashchange', abrirDestino);
  if (document.readyState !== 'loading') abrirDestino();
  else document.addEventListener('DOMContentLoaded', abrirDestino);
})();
