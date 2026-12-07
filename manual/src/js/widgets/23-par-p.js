
  function parShow(n) {
    for(var i=0;i<3;i++){
      var p=document.getElementById('par-p'+i);
      var b=document.getElementById('par-btn-'+i);
      if(p) p.style.display = (i===n)?'block':'none';
      if(b) b.style.background = (i===n)?'rgba(37,99,235,.8)':'rgba(255,255,255,.1)';
      if(b) b.style.color = (i===n)?'#fff':'rgba(255,255,255,.8)';
    }
  }
  