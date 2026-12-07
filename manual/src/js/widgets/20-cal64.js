
(function(){
  var root=document.getElementById('cal64'); if(!root) return;
  var P=[['float32',32],['float16',16],['int8',8],['4 bits',4],['2 bits',2],['1 bit (binario)',1]];
  function $(id){return document.getElementById(id);}
  function num(id){return Number($(id).value);}
  function fmt(b){var g=b/1e9;if(g>=1000)return (g/1000).toLocaleString('es-ES',{maximumFractionDigits:2})+' TB';return g.toLocaleString('es-ES',{maximumFractionDigits:g<10?2:1})+' GB';}
  function calc(){
    var doc=num('cal64Doc'),cpd=num('cal64Cpd'),d=num('cal64Dim'),o=num('cal64Ovh'),r=num('cal64Rep'),ram=num('cal64Ram');
    var err=$('cal64Err'),body=$('cal64Body');body.textContent='';
    if(!(doc>0&&cpd>0&&d>0&&o>=1&&r>=1&&ram>0)){err.textContent='Revisa los datos: todo debe ser positivo; la sobrecarga y las réplicas, al menos 1.';$('cal64Der').textContent='';return;}
    err.textContent='';
    var n=Math.round(doc)*Math.round(cpd),f=o*Math.round(r);
    $('cal64Der').textContent=n.toLocaleString('es-ES')+' chunks × '+d+' dimensiones. Sobrecarga y réplicas: ×'+f.toLocaleString('es-ES',{maximumFractionDigits:2})+'.';
    var tot=P.map(function(p){var bpv=Math.ceil(d*p[1]/8);return {n:p[0],bpv:bpv,t:n*bpv*f};});
    var base=tot[0].t,mx=base;
    tot.forEach(function(x){
      var tr=document.createElement('tr');
      function td(t,c){var e=document.createElement('td');e.textContent=t;if(c)e.className=c;tr.appendChild(e);return e;}
      td(x.n);td(x.bpv.toLocaleString('es-ES'),'n');td(fmt(x.t),'n');td('÷ '+(base/x.t).toLocaleString('es-ES',{maximumFractionDigits:1}),'n');
      var fits=x.t/1e9<=ram;var c=td(fits?'Sí':'No',fits?'si':'no');
      var b=document.createElement('td');var bar=document.createElement('div');bar.className='bar';bar.style.width=Math.max(1,x.t/mx*100)+'%';b.appendChild(bar);tr.appendChild(b);
      body.appendChild(tr);
    });
  }
  ['cal64Doc','cal64Cpd','cal64Dim','cal64Ovh','cal64Rep','cal64Ram'].forEach(function(id){$(id).addEventListener('input',calc);$(id).addEventListener('change',calc);});
  $('cal64P1').addEventListener('click',function(){$('cal64Doc').value=500000;$('cal64Cpd').value=20;$('cal64Dim').value='768';$('cal64Ovh').value=1;$('cal64Rep').value=1;calc();});
  $('cal64P2').addEventListener('click',function(){$('cal64Doc').value=10000000;$('cal64Cpd').value=20;$('cal64Dim').value='1024';$('cal64Ovh').value=1;$('cal64Rep').value=1;calc();});
  calc();
})();
