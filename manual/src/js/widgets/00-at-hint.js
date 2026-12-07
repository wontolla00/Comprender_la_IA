
  (function(){
    var tokens=["El","gato","hambriento","come","su","comida"];
    var weights=[
      [0.05,0.55,0.25,0.08,0.04,0.03],
      [0.12,0.05,0.50,0.20,0.08,0.05],
      [0.08,0.45,0.05,0.25,0.10,0.07],
      [0.06,0.30,0.18,0.05,0.22,0.19],
      [0.10,0.20,0.08,0.15,0.05,0.42],
      [0.05,0.15,0.06,0.25,0.38,0.11]
    ];
    var colors=["#6366f1","#f59e0b","#10b981","#ef4444","#8b5cf6","#06b6d4"];
    var sel=-1,causal=false;
    function wts(k){var r=weights[k].slice();if(!causal)return r;var sum=0,j;for(j=0;j<=k;j++)sum+=r[j];for(j=0;j<r.length;j++)r[j]=j<=k?r[j]/sum:0;return r;}
    function updateHint(idx){var W2=wts(idx);var hint="["+(causal?"causal":"bidireccional")+"] Token «"+tokens[idx]+"» mira principalmente a: ";var sorted=W2.map(function(v,i){return{v:v,i:i}}).filter(function(x){return x.v>0}).sort(function(a,b){return b.v-a.v}).slice(0,3);hint+=sorted.map(function(x){return "«"+tokens[x.i]+"» ("+Math.round(x.v*100)+"%)";}).join(", ");document.getElementById("at-hint").textContent=hint;}
    var c=document.getElementById("at-canvas");
    var ctx=c.getContext("2d");
    function draw(){
      var W=c.offsetWidth; c.width=W; ctx.fillStyle='#f8f9fc'; ctx.fillRect(0,0,W,160);
      var n=tokens.length,pad=W*0.07,tw=(W-pad*2)/n,th=44,cy=100;
      ctx.fillStyle='#f8f9fc';ctx.fillRect(0,0,W,160);
      if(sel>=0){
        var W2=wts(sel);
        for(var i=0;i<n;i++){
          if(i===sel)continue;
          if(causal&&i>sel)continue;
          var x1=pad+sel*tw+tw/2,y1=cy-22;
          var x2=pad+i*tw+tw/2,y2=cy-22;
          var w=W2[i],op=Math.max(0.03,w);
          ctx.save();ctx.globalAlpha=op;
          ctx.strokeStyle=colors[sel];ctx.lineWidth=Math.max(0.5,w*14);
          var mx=(x1+x2)/2,my=cy-80-Math.abs(x1-x2)*0.22;
          ctx.beginPath();ctx.moveTo(x1,y1);ctx.quadraticCurveTo(mx,my,x2,y2);ctx.stroke();
          ctx.restore();
          ctx.save();ctx.globalAlpha=Math.min(1,op*2.5);
          ctx.fillStyle=colors[sel];ctx.font="bold 9px 'Space Mono',monospace";
          ctx.textAlign="center";
          ctx.fillText((w*100).toFixed(0)+"%",mx,my-4);
          ctx.restore();
        }
      }
      for(var i=0;i<n;i++){
        var tx=pad+i*tw,ty=cy-th/2;
        var active=sel===i,hover=false;
        var masked=causal&&sel>=0&&i>sel;ctx.fillStyle=active?colors[i]:(masked?'#f8fafc':'#e2e8f0');
        ctx.strokeStyle=active?colors[i]:'#cbd5e1';ctx.lineWidth=active?2:1;
        ctx.beginPath();ctx.roundRect(tx+4,ty,tw-8,th,6);ctx.fill();ctx.stroke();
        ctx.fillStyle=active?"#fff":(masked?'#cbd5e1':(sel>=0?'#475569':'#1e293b'));
        ctx.font=(active?"bold ":"")+"11px 'Space Mono',monospace";ctx.textAlign="center";
        ctx.fillText(tokens[i],tx+tw/2,ty+th/2+4);
      }
    }
    c.addEventListener("click",function(e){
      var W=c.offsetWidth,n=tokens.length,pad=W*0.07,tw=(W-pad*2)/n;
      var rect=c.getBoundingClientRect(),mx=e.clientX-rect.left;
      var idx=Math.floor((mx-pad)/tw);
      if(idx>=0&&idx<n){
        sel=idx;
        updateHint(idx);
        draw();
      }
    });
    document.getElementById("at-mode").addEventListener("click",function(){causal=!causal;this.textContent=causal?"Modo: causal (decoder) ⇄ bidireccional":"Modo: bidireccional (encoder) ⇄ causal";if(sel>=0)updateHint(sel);draw();});
    window.addEventListener("resize",draw);draw();
  })();
  