
(function(){
  const AGENTS=[1,2,3,5,8];
  function barColor(p){return p>=.88?'#16a34a':p>=.75?'#d97706':'#dc2626'}
  function render(){
    var r=parseInt(document.getElementById('ag-slider').value)/100;
    document.getElementById('ag-rval').textContent=Math.round(r*100)+'%';
    var html='';
    AGENTS.forEach(function(n){
      var p=Math.pow(r,n),pct=(p*100).toFixed(1);
      html+='<div class="ag-erow"><span class="ag-el">'+n+' agente'+(n>1?'s':'')+'</span>'
        +'<div class="ag-ew"><div class="ag-eb" style="width:'+pct+'%;background:'+barColor(p)+'"></div></div>'
        +'<span class="ag-ev" style="color:'+barColor(p)+'">'+pct+'%</span></div>';
    });
    document.getElementById('ag-bars').innerHTML=html;
    var p8=Math.pow(r,8);
    document.getElementById('ag-formula').textContent=
      '⚠ P = '+Math.round(r*100)+'%⁸ = '+(p8*100).toFixed(1)+'% con 8 agentes encadenados';
  }
  render();
  document.getElementById('ag-slider').addEventListener('input',render);
  window.agToggle=function(id){
    var el=document.getElementById(id);
    if(el) el.style.display=el.style.display==='none'||el.style.display===''?'block':'none';
  };
})();
