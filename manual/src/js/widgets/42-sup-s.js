
  (function(){
    window.supShow=function(n){
      document.querySelectorAll('.sup-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('sup-s'+n); if(s)s.style.display='block';
      document.querySelectorAll('.sup-tab').forEach(function(t){
        var c=parseInt(t.getAttribute('data-s'));
        var colors=['rgba(220,38,38,.8)','rgba(251,191,36,.7)','rgba(16,185,129,.7)'];
        t.style.background=c===n?colors[n]:'rgba(255,255,255,.1)';
        t.style.color=c===n?'#fff':'rgba(255,255,255,.8)';
      });
    };
    supShow(0);
  })();
  