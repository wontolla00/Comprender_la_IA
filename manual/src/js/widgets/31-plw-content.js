
  (function(){
    var cur = 0;
    var total = 5;
    window.plwShow = function(n){
      // Hide all content panels
      for(var i=0;i<total;i++){
        var c = document.getElementById('plw-content-'+i);
        if(c) c.style.display = 'none';
      }
      // Show selected
      var sel = document.getElementById('plw-content-'+n);
      if(sel){ sel.style.display = 'block'; }
      // Update tabs
      document.querySelectorAll('.plw-tab').forEach(function(t){
        var p = parseInt(t.getAttribute('data-phase'));
        if(p===n){
          t.style.background='rgba(37,99,235,.9)';
          t.style.color='#fff';
        } else {
          t.style.background='rgba(255,255,255,.12)';
          t.style.color='rgba(255,255,255,.8)';
        }
      });
      // Update flow nodes
      document.querySelectorAll('.plw-node').forEach(function(nd){
        var p = parseInt(nd.getAttribute('data-phase'));
        if(p===n){
          nd.style.background='rgba(37,99,235,.9)';
          nd.style.border='2px solid #3b82f6';
          nd.style.transform='scale(1.06)';
        } else {
          nd.style.background='rgba(255,255,255,.08)';
          nd.style.border='2px solid rgba(255,255,255,.2)';
          nd.style.transform='scale(1)';
        }
      });
      // Update dots
      document.querySelectorAll('.plw-dot').forEach(function(d){
        var p = parseInt(d.getAttribute('data-phase'));
        d.style.background = (p===n) ? '#3b82f6' : 'rgba(255,255,255,.3)';
        d.style.width = (p===n) ? '20px' : '8px';
        d.style.borderRadius = '4px';
      });
      cur = n;
    };
    window.plwNext = function(){ plwShow((cur+1)%total); };
    window.plwPrev = function(){ plwShow((cur-1+total)%total); };
    // Init
    plwShow(0);
  })();
  