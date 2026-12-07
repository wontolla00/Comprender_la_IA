
  (function(){
    var curR=0; var totalR=6;
    var colors=["rgba(37,99,235,.8)","rgba(249,115,22,.7)","rgba(124,58,237,.7)","rgba(14,116,144,.7)","rgba(16,185,129,.7)","rgba(251,191,36,.6)"];
    var borders=["#60a5fa","#fb923c","#a78bfa","#22d3ee","#34d399","#fbbf24"];
    window.ragShow=function(n){
      document.querySelectorAll('.rag-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('rag-r'+n); if(s)s.style.display='block';
      document.querySelectorAll('.rag-node').forEach(function(nd){
        var r=parseInt(nd.getAttribute('data-r'));
        nd.style.background=r===n?colors[n]:'rgba(255,255,255,.08)';
        nd.style.border=r===n?'2px solid '+borders[n]:'2px solid rgba(255,255,255,.2)';
        nd.style.transform=r===n?'scale(1.06)':'scale(1)';
      });
      document.querySelectorAll('.rag-dot').forEach(function(d){
        var r=parseInt(d.getAttribute('data-r'));
        d.style.background=r===n?borders[n]:'rgba(255,255,255,.3)';
        d.style.width=r===n?'20px':'8px';
      });
      curR=n;
    };
    window.ragNext=function(){ragShow((curR+1)%totalR);};
    window.ragPrev=function(){ragShow((curR-1+totalR)%totalR);};
    ragShow(0);
  })();
  