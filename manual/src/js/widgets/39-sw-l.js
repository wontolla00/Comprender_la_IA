
  (function(){
    window.swShow=function(n){
      document.querySelectorAll('.sw-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('sw-l'+n); if(s)s.style.display='block';
      document.querySelectorAll('.sw-layer').forEach(function(l){
        var c=parseInt(l.getAttribute('data-l'));
        l.style.transform=c===n?'scale(1.02)':'scale(1)';
        l.style.boxShadow=c===n?'0 0 16px rgba(255,255,255,.15)':'none';
      });
    };
    swShow(0);
  })();
  