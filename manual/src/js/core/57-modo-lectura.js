
/* ═══ v62 · Modo de lectura ══════════════════════════════════════════════
   "núcleo"   → oculta las secciones de profundización (sufijo de letra,
                propuestas del autor, avanzado/referencia) dejando un stub
                con botón para desplegarlas una a una.
   "completo" → todo visible.
   F4: el modo se guarda en manual.modo; sin valor guardado empieza en núcleo,
   que es la lectura por defecto. Los enlaces internos a secciones ocultas las
   despliegan automáticamente.
   ═══════════════════════════════════════════════════════════════════════ */
(function(){
  var MODO = (window.ManualAlmacen && ManualAlmacen.get('modo', 'nucleo') === 'completo') ? 'completo' : 'nucleo';
  var bloques = [];

  function mostrar(b, visible){
    for (var i=0;i<b.nodos.length;i++) b.nodos[i].style.display = visible ? '' : 'none';
    b.stub.style.display = visible ? 'none' : '';
    b.h.style.opacity = visible ? '' : '.62';
    b.abierto = visible;
  }

  function crearBloque(h){
    var nodos = [], n = h.nextElementSibling;
    while (n && !/^H[12]$/.test(n.tagName) && !n.classList.contains('chapter-header') && !n.classList.contains('resultado-final') && !n.classList.contains('quiz-cp')){   // el «Resultado de este capítulo» cierra el bloque: no es profundización (F6)
      nodos.push(n); n = n.nextElementSibling;
    }
    if (!nodos.length) return null;

    var stub = document.createElement('div');
    stub.className = 'stub-profundidad';
    var txt = document.createElement('span');
    txt.textContent = 'Sección de profundización — oculta en modo núcleo.';
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = 'Desplegar';
    stub.appendChild(txt); stub.appendChild(btn);
    h.parentNode.insertBefore(stub, nodos[0]);

    var bloque = { h:h, nodos:nodos, stub:stub, abierto:true };
    btn.addEventListener('click', function(){ mostrar(bloque, true); });
    return bloque;
  }

  function aplicar(){
    var nucleo = (MODO === 'nucleo');
    for (var i=0;i<bloques.length;i++) mostrar(bloques[i], !nucleo);
    var btn = document.getElementById('btn-modo');
    if (btn) btn.textContent = nucleo ? '📖 Núcleo' : '📚 Completo';
    var ban = document.getElementById('banner-modo');
    if (ban) ban.style.display = nucleo ? '' : 'none';
  }

  function abrirSiOculto(){
    var id = location.hash.slice(1);
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    for (var i=0;i<bloques.length;i++){
      var b = bloques[i];
      if (b.abierto) continue;
      var dentro = (b.h === el);
      for (var k=0;!dentro && k<b.nodos.length;k++){
        if (b.nodos[k] === el || (b.nodos[k].contains && b.nodos[k].contains(el))) dentro = true;
      }
      if (dentro) mostrar(b, true);
    }
    setTimeout(function(){ el.scrollIntoView(); }, 30);
  }

  function init(){
    var hs = document.querySelectorAll('h2[data-nivel="profundidad"]');
    for (var i=0;i<hs.length;i++){
      var b = crearBloque(hs[i]);
      if (b) bloques.push(b);
    }
    aplicar();
    var btn = document.getElementById('btn-modo');
    if (btn) btn.addEventListener('click', function(ev){
      ev.preventDefault(); ev.stopPropagation();
      MODO = (MODO === 'nucleo') ? 'completo' : 'nucleo';
      aplicar();
      if (window.ManualAlmacen) ManualAlmacen.set('modo', MODO);
    });
    window.addEventListener('hashchange', abrirSiOculto);
    abrirSiOculto();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
