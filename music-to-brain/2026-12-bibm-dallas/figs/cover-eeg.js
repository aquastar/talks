// Cover: real EEG of listeners hearing "Home on the Range" (OpenNeuro ds005876, averaged),
// scalp map over time, the melody as a piano roll with a playhead, and the FCz trace.
(function(){
  var host=document.getElementById('covereeg'); if(!host) return;
  var cv=host.querySelector('canvas'), ctx=cv.getContext('2d'), D=null;
  var W=520,H=600, CX=260, CY=205, R=168;
  var NEG=[47,95,138], MID=[247,244,238], POS=[247,105,2];
  function lerp(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];}
  function cmap(v){ v=Math.max(-1,Math.min(1,v)); return v<0?lerp(MID,NEG,-v):lerp(MID,POS,v); }
  var G=72, grid=null, gw=null, off=document.createElement('canvas'); off.width=G; off.height=G;
  function prep(){
    var P=D.pos.map(function(p){return [p[0]/1.12,-p[1]/1.12];});
    gw=[]; for(var j=0;j<G;j++) for(var i=0;i<G;i++){ var x=(i+.5)/G*2-1, y=(j+.5)/G*2-1; if(x*x+y*y>1){gw.push(null);continue;}
      var ws=[],s=0; for(var c=0;c<P.length;c++){ var dx=x-P[c][0], dy=y-P[c][1], w=1/Math.pow(dx*dx+dy*dy+0.004,1.6); ws.push(w); s+=w; }
      gw.push(ws.map(function(w){return w/s;})); }
    D._P=P;
  }
  D=JSON.parse(document.getElementById('covereegdata').textContent); prep();
  var running=false, t0=null, fcz=5;
  function frame(ts){
    if(!running) return; requestAnimationFrame(frame);
    if(!D) return; if(t0===null) t0=ts;
    var span=D.dur-D.t0-0.2, t=D.t0+((ts-t0)/1000)%span;
    var dpr=Math.min(2,window.devicePixelRatio||1)*1.25; if(cv.width!==Math.round(host.clientWidth*dpr)){cv.width=Math.round(host.clientWidth*dpr); cv.height=Math.round(host.clientWidth*dpr*H/W);}
    var sc=cv.width/W; ctx.setTransform(sc,0,0,sc,0,0); ctx.clearRect(0,0,W,H);
    var k=Math.max(0,Math.min(D.eeg[0].length-1,Math.round((t-D.t0)*D.fs)));
    // smooth over 3 samples
    var vals=D.eeg.map(function(ch){var a=0,n=0;for(var q=-2;q<=2;q++){var x=ch[k+q]; if(x!==undefined){a+=x;n++;}} return a/n/D.vlim;});
    var oc=off.getContext('2d'), img=oc.createImageData(G,G);
    for(var p=0;p<G*G;p++){ var w=gw[p]; if(!w){img.data[p*4+3]=0;continue;} var v=0; for(var c=0;c<w.length;c++) v+=w[c]*vals[c];
      var col=cmap(v*1.7); img.data[p*4]=col[0]; img.data[p*4+1]=col[1]; img.data[p*4+2]=col[2]; img.data[p*4+3]=255; }
    oc.putImageData(img,0,0);
    ctx.save(); ctx.beginPath(); ctx.arc(CX,CY,R,0,7); ctx.clip(); ctx.imageSmoothingEnabled=true; ctx.drawImage(off,CX-R,CY-R,2*R,2*R); ctx.restore();
    // head outline, nose, ears
    ctx.strokeStyle='#1F1E1B'; ctx.lineWidth=2.2; ctx.beginPath(); ctx.arc(CX,CY,R,0,7); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(CX-16,CY-R+2); ctx.lineTo(CX,CY-R-20); ctx.lineTo(CX+16,CY-R+2); ctx.stroke();
    [[-1],[1]].forEach(function(s){ s=s[0]; ctx.beginPath(); ctx.ellipse(CX+s*(R+8),CY+4,10,30,0,0,7); ctx.stroke(); });
    for(var c2=0;c2<D._P.length;c2++){ var x=CX+D._P[c2][0]*R, y=CY+D._P[c2][1]*R; ctx.fillStyle=c2===fcz?'#1F1E1B':'rgba(31,30,27,.35)'; ctx.beginPath(); ctx.arc(x,y,c2===fcz?4:2.2,0,7); ctx.fill(); }
    ctx.font='600 12px "Fira Sans",sans-serif'; ctx.fillStyle='#1F1E1B'; ctx.fillText('FCz',CX+D._P[fcz][0]*R+7,CY+D._P[fcz][1]*R-6);
    // time axis
    var X0=24, X1=W-16, tx=function(s){return X0+(s-D.t0)/(D.dur-D.t0)*(X1-X0);};
    // piano roll
    var Y0=420, Y1=500, pmin=55, pmax=76, py=function(m){return Y1-(m-pmin)/(pmax-pmin)*(Y1-Y0);};
    ctx.fillStyle='rgba(31,30,27,.04)'; ctx.fillRect(X0,Y0-6,X1-X0,Y1-Y0+12);
    D.notes.forEach(function(n){ if(n[1]<D.t0) return; var on=Math.max(n[0],D.t0), x0=tx(on), x1=tx(n[1]), y=py(n[2]); var past=t>=n[0], now=t>=n[0]&&t<n[1];
      var hot=n[3]>1.0; var base=hot?[247,105,2]:[95,93,80];
      ctx.fillStyle='rgba('+base.join(',')+','+(now?1:past?0.7:0.28)+')'; ctx.beginPath(); ctx.roundRect(x0,y-3.5,Math.max(3,x1-x0-1.5),7,3); ctx.fill();
      if(now){ ctx.strokeStyle='rgba(247,105,2,.45)'; ctx.lineWidth=6; ctx.beginPath(); ctx.roundRect(x0-2,y-6,Math.max(3,x1-x0+2),12,5); ctx.stroke(); } });
    ctx.font='12px et-book,Georgia,serif'; ctx.fillStyle='#5F5D50'; ctx.fillText('the melody, orange = a surprising note for MusicGen',X0,Y0-12);
    // FCz trace
    var E0=556, ch=D.eeg[fcz]; ctx.beginPath();
    for(var s=0;s<=k;s+=1){ var tt=D.t0+s/D.fs, x=tx(tt), y=E0-ch[s]/D.vlim*16; s?ctx.lineTo(x,y):ctx.moveTo(x,y); }
    ctx.strokeStyle='#2F5F8A'; ctx.lineWidth=1.8; ctx.stroke();
    ctx.fillStyle='#5F5D50'; ctx.fillText('EEG at FCz',X0,E0-30);
    // playhead
    var px=tx(t); ctx.strokeStyle='rgba(31,30,27,.55)'; ctx.lineWidth=1.2; ctx.beginPath(); ctx.moveTo(px,Y0-8); ctx.lineTo(px,E0+24); ctx.stroke();
  }
  function check(){ var on=!!host.closest('section.present'); if(on&&!running){running=true;t0=null;requestAnimationFrame(frame);} if(!on) running=false; }
  if(window.Reveal){ Reveal.on('ready',check); Reveal.on('slidechanged',check); }
  setTimeout(check,300);
})();
