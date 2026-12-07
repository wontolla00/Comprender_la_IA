
  (function(){
    var bgs = ['rgba(234,88,12,.8)','rgba(8,145,178,.7)','rgba(124,58,237,.7)','rgba(5,150,105,.7)','rgba(190,24,93,.75)'];
    window.chk2Show = function(n) {
      for (var i = 0; i < bgs.length; i++) {
        var d = document.getElementById('chk2-doc-'+i);
        var inf = document.getElementById('chk2-info-'+i);
        var btn = document.getElementById('chk2-btn-'+i);
        if (d) d.style.display = i === n ? '' : 'none';
        if (inf) inf.style.display = i === n ? '' : 'none';
        if (btn) {
          btn.style.background = i === n ? bgs[n] : 'rgba(255,255,255,.1)';
          btn.style.color = i === n ? '#fff' : 'rgba(255,255,255,.8)';
        }
      }
    };
  })();
  