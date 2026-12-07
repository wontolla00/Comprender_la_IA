
  (function(){
    window.grShow=function(n){
      document.querySelectorAll('.gr-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('gr-g'+n); if(s)s.style.display='block';
      document.querySelectorAll('.gr-tab').forEach(function(t){
        var g=parseInt(t.getAttribute('data-g'));
        t.style.background=g===n?'rgba(16,185,129,.8)':'rgba(255,255,255,.1)';
        t.style.color=g===n?'#fff':'rgba(255,255,255,.8)';
      });
    };
    grShow(0);
  })();
  