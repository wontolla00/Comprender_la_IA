
  (function(){
    window.falloShow=function(n){
      document.querySelectorAll('.fallo-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('fallo-f'+n); if(s)s.style.display='block';
      var bgs=['rgba(220,38,38,.8)','rgba(249,115,22,.6)','rgba(124,58,237,.6)','rgba(14,116,144,.7)','rgba(16,185,129,.6)'];
      var bds=['#f87171','#fb923c','#a78bfa','#22d3ee','#34d399'];
      document.querySelectorAll('.fallo-node').forEach(function(nd){
        var f=parseInt(nd.getAttribute('data-f'));
        nd.style.background=f===n?bgs[n]:'rgba(255,255,255,.08)';
        nd.style.border=f===n?'2px solid '+bds[n]:'2px solid rgba(255,255,255,.2)';
        nd.style.transform=f===n?'scale(1.06)':'scale(1)';
      });
    };
    falloShow(0);
  })();
  