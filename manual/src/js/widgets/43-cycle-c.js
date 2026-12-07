
  (function(){
    var curC=0;
    window.cycleShow=function(n){
      document.querySelectorAll('.cycle-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('cycle-c'+n); if(s)s.style.display='block';
      document.querySelectorAll('.cycle-tab').forEach(function(t){
        var c=parseInt(t.getAttribute('data-c'));
        t.style.background=c===n?'rgba(14,116,144,.9)':'rgba(255,255,255,.12)';
        t.style.color=c===n?'#fff':'rgba(255,255,255,.8)';
      });
      document.querySelectorAll('.cycle-node').forEach(function(nd){
        var c=parseInt(nd.getAttribute('data-c'));
        nd.style.background=c===n?'rgba(14,116,144,.8)':'rgba(255,255,255,.08)';
        nd.style.border=c===n?'2px solid #22d3ee':'2px solid rgba(255,255,255,.2)';
        nd.style.transform=c===n?'scale(1.04)':'scale(1)';
      });
      curC=n;
    };
    cycleShow(0);
  })();
  