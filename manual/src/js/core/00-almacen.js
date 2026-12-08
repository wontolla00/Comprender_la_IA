
/* F4 · Persistencia local. Todo bajo el prefijo "manual." de localStorage; si no está disponible
   (modo privado, file:// restringido) cada operación degrada en silencio y el manual funciona igual. */
(function(){
  var P = 'manual.', ok = false;
  try { var t = P + '__prueba'; window.localStorage.setItem(t, '1'); window.localStorage.removeItem(t); ok = true; } catch (e) {}
  function get(clave, def){
    if (!ok) return def;
    try { var v = window.localStorage.getItem(P + clave); return v === null ? def : JSON.parse(v); } catch (e) { return def; }
  }
  function set(clave, valor){
    if (!ok) return false;
    try { window.localStorage.setItem(P + clave, JSON.stringify(valor)); return true; } catch (e) { return false; }
  }
  function borrarTodo(){
    if (!ok) return;
    try {
      var claves = [];
      for (var i = 0; i < window.localStorage.length; i++) { var k = window.localStorage.key(i); if (k && k.indexOf(P) === 0) claves.push(k); }
      claves.forEach(function(k){ window.localStorage.removeItem(k); });
    } catch (e) {}
  }
  window.ManualAlmacen = { disponible: ok, get: get, set: set, borrarTodo: borrarTodo };
  // tema: se aplica antes de pintar el contenido para evitar el parpadeo
  if (get('tema', 'claro') === 'oscuro') document.body.classList.add('dark');
})();
