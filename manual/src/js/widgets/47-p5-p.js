
  (function(){
    var curP=0,totalP=5;
    var bgs=['rgba(220,38,38,.8)','rgba(251,191,36,.6)','rgba(37,99,235,.7)','rgba(16,185,129,.7)','rgba(124,58,237,.7)'];
    var bds=['#f87171','#fbbf24','#60a5fa','#34d399','#c4b5fd'];
    window.p5Show=function(n){
      document.querySelectorAll('.p5-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('p5-p'+n);if(s)s.style.display='block';
      document.querySelectorAll('.p5-node').forEach(function(nd){
        var p=parseInt(nd.getAttribute('data-p'));
        nd.style.background=p===n?bgs[n]:'rgba(255,255,255,.08)';
        nd.style.border=p===n?'2px solid '+bds[n]:'2px solid rgba(255,255,255,.2)';
        nd.style.transform=p===n?'scale(1.06)':'scale(1)';
      });
      curP=n;
    };
    window.p5Next=function(){p5Show((curP+1)%totalP);};
    window.p5Prev=function(){p5Show((curP-1+totalP)%totalP);};
    p5Show(0);
  })();
  