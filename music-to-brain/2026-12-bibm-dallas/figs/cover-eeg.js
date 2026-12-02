// Cover: real EEG of listeners hearing "Home on the Range" (OpenNeuro ds005876, averaged),
// scalp map over time, the melody as a piano roll with a playhead, and the FCz trace.
(function(){
  var host=document.getElementById('covereeg'); if(!host) return;
  var cv=host.querySelector('canvas'), ctx=cv.getContext('2d'), D=null;
  var W=620,H=600, CX=310, CY=200, R=168;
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
    for(var c2=0;c2<D._P.length;c2++){ var x=CX+D._P[c2][0]*R, y=CY+D._P[c2][1]*R; if(c2===fcz) continue; ctx.fillStyle='rgba(31,30,27,.35)'; ctx.beginPath(); ctx.arc(x,y,2.2,0,7); ctx.fill(); }
    var fx=CX+D._P[fcz][0]*R, fy=CY+D._P[fcz][1]*R, pulse=0.5+0.5*Math.sin(ts/260);
    ctx.strokeStyle='rgba(31,30,27,'+(0.25+0.35*pulse)+')'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(fx,fy,11+3*pulse,0,7); ctx.stroke();
    ctx.fillStyle='#fff'; ctx.beginPath(); ctx.arc(fx,fy,6.5,0,7); ctx.fill(); ctx.strokeStyle='#1F1E1B'; ctx.lineWidth=2.5; ctx.stroke();
    ctx.fillStyle='#1F1E1B'; ctx.beginPath(); ctx.arc(fx,fy,2.6,0,7); ctx.fill();
    ctx.font='700 15px "Fira Sans",sans-serif'; ctx.lineWidth=4; ctx.strokeStyle='rgba(255,255,255,.9)'; ctx.strokeText('FCz',fx+16,fy-10); ctx.fillStyle='#1F1E1B'; ctx.fillText('FCz',fx+16,fy-10);
    // time axis
    var X0=24, X1=W-24, tx=function(s){return X0+(s-D.t0)/(D.dur-D.t0)*(X1-X0);};
    // melody as a real staff
    var LB=468, SP=9, ytop=LB-4*SP;
    ctx.strokeStyle='rgba(31,30,27,.55)'; ctx.lineWidth=1;
    for(var l=0;l<5;l++){ ctx.beginPath(); ctx.moveTo(X0,LB-l*SP); ctx.lineTo(X1,LB-l*SP); ctx.stroke(); }
    ctx.font='54px FreeSerif, "Apple Symbols", "Noto Music", serif'; ctx.fillStyle='#1F1E1B'; ctx.fillText('𝄞',X0-2,LB+9);
    var LET=[0,0,1,1,2,3,3,4,4,5,5,6], SHP=[0,1,0,1,0,0,1,0,1,0,1,0];
    D.notes.forEach(function(n){ if(n[1]<D.t0) return;
      var m=n[2], oct=Math.floor(m/12)-1, st=oct*7+LET[m%12]-(4*7+2), y=LB-st*SP/2, x=tx(Math.max(n[0],D.t0))+30*(1-(tx(n[0])-X0)/(X1-X0)), past=t>=n[0], now=t>=n[0]&&t<n[1], hot=n[3]>1.0;
      x=X0+40+(Math.max(n[0],D.t0)-D.t0)/(D.dur-D.t0)*(X1-X0-48);
      var col=now?'#F76902':(hot?'rgba(247,105,2,'+(past?0.95:0.55)+')':'rgba(31,30,27,'+(past?0.9:0.45)+')');
      ctx.strokeStyle='rgba(31,30,27,.55)'; ctx.lineWidth=1;
      for(var lg=-2;lg>=st;lg-=2){ var yl=LB-lg*SP/2; ctx.beginPath(); ctx.moveTo(x-8,yl); ctx.lineTo(x+8,yl); ctx.stroke(); }
      for(var lu=10;lu<=st;lu+=2){ var yu=LB-lu*SP/2; ctx.beginPath(); ctx.moveTo(x-8,yu); ctx.lineTo(x+8,yu); ctx.stroke(); }
      if(now){ ctx.fillStyle='rgba(247,105,2,.22)'; ctx.beginPath(); ctx.arc(x,y,11,0,7); ctx.fill(); }
      ctx.fillStyle=col; ctx.save(); ctx.translate(x,y); ctx.rotate(-0.35); ctx.beginPath(); ctx.ellipse(0,0,5.2,3.8,0,0,7); ctx.fill(); ctx.restore();
      ctx.strokeStyle=col; ctx.lineWidth=1.3; ctx.beginPath(); if(st<4){ ctx.moveTo(x+4.6,y-1); ctx.lineTo(x+4.6,y-26); } else { ctx.moveTo(x-4.6,y+1); ctx.lineTo(x-4.6,y+26); } ctx.stroke();
      if(SHP[m%12]){ ctx.font='13px FreeSerif, serif'; ctx.fillText('♯',x-15,y+4); }
    });
    ctx.font='12px et-book,Georgia,serif'; ctx.fillStyle='#B9B4AA'; ctx.fillText('the melody, orange = a note MusicGen found surprising',X0,ytop-30);
    // FCz trace
    var E0=556, ch=D.eeg[fcz]; ctx.beginPath();
    for(var s=0;s<=k;s+=1){ var tt=D.t0+s/D.fs, x=X0+40+(tt-D.t0)/(D.dur-D.t0)*(X1-X0-48), y=E0-ch[s]/D.vlim*16; s?ctx.lineTo(x,y):ctx.moveTo(x,y); }
    ctx.strokeStyle='#2F5F8A'; ctx.lineWidth=1.8; ctx.stroke();
    ctx.font='12px et-book,Georgia,serif'; ctx.fillStyle='#B9B4AA'; ctx.fillText('EEG at FCz',X0,E0-30);
    // playhead
    var px=X0+40+(t-D.t0)/(D.dur-D.t0)*(X1-X0-48); ctx.strokeStyle='rgba(31,30,27,.55)'; ctx.lineWidth=1.2; ctx.beginPath(); ctx.moveTo(px,ytop-22); ctx.lineTo(px,E0+24); ctx.stroke();
  }
  function check(){ var on=!!host.closest('section.present'); if(on&&!running){running=true;t0=null;requestAnimationFrame(frame);} if(!on) running=false; }
  if(window.Reveal){ Reveal.on('ready',check); Reveal.on('slidechanged',check); }
  setTimeout(check,300);
})();
