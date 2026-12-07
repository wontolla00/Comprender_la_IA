
  (function(){
    window.critShow=function(n){
      document.querySelectorAll('.crit-content').forEach(function(el){el.style.display='none';});
      var s=document.getElementById('crit-lv'+n); if(s)s.style.display='block';
      var bgs=['rgba(37,99,235,.7)','rgba(251,191,36,.6)','rgba(219,39,119,.6)','rgba(220,38,38,.7)'];
      var bds=['#3b82f6','#fbbf24','#f9a8d4','#f87171'];
      document.querySelectorAll('.crit-card').forEach(function(c){
        var lv=parseInt(c.getAttribute('data-lv'));
        c.style.background=lv===n?bgs[n]:'rgba(255,255,255,.08)';
        c.style.border=lv===n?'2px solid '+bds[n]:'2px solid rgba(255,255,255,.2)';
        c.style.transform=lv===n?'scale(1.05)':'scale(1)';
      });
    };
    critShow(0);
  })();
  