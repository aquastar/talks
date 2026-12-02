// Cover animation: notes flow along a staff into the hearing part of a dotted brain,
// each arrival sends a glowing wave across the cortex, and EEG lines stream out.
(function(){
  var host=document.getElementById('coverart'); if(!host) return;
  var cv=host.querySelector('canvas'), ctx=cv.getContext('2d');
  var W=760,H=470, DPR=Math.min(2,window.devicePixelRatio||1)*1.25;
  var OR=[247,105,2], BL=[47,95,138], INK=[31,30,27];
  // brain placement in the 760x470 frame
  var BX=225,BY=58,BS=0.42, A={x:BX+120, y:BY+190}; // auditory point, temporal lobe
  var dots=[], ready=false, img=new Image();
  img.onload=function(){
    var w=Math.round(945*BS), h=Math.round(666*BS), oc=document.createElement('canvas'); oc.width=w; oc.height=h;
    var o=oc.getContext('2d'); o.drawImage(img,0,0,w,h); var d=o.getImageData(0,0,w,h).data;
    for(var y=0;y<h;y+=2) for(var x=0;x<w;x+=2){
      var i=(y*w+x)*4, r=d[i],g=d[i+1],b=d[i+2],a=d[i+3]; if(a<40) continue;
      var dark=(r+g+b)/3<150, peach=r>235&&g>195&&g<225&&b<200;
      if(dark&&Math.random()<0.55) dots.push({x:BX+x+(Math.random()-.5)*0.8,y:BY+y+(Math.random()-.5)*0.8,k:peach?1:0,e:0,s:0.95});
      else if(!dark&&Math.random()<(peach?0.06:0.012)) dots.push({x:BX+x,y:BY+y,k:peach?1:0,e:0,s:0.9});
    }
    var pk=dots.filter(function(d){return d.k;}); if(pk.length){ var xs=pk.map(function(d){return d.x;}).sort(function(a,b){return a-b;}), lo=xs[Math.floor(xs.length*0.2)];
      var sel=pk.filter(function(d){return d.x<=lo+25;}), sx=0, sy=0; sel.forEach(function(d){sx+=d.x;sy+=d.y;}); A.x=sx/sel.length; A.y=sy/sel.length; }
    ready=true;
  };
  img.src=host.dataset.brain;
  // staff: five curves from the lower left into A
  function staff(k,t,u){ // point at parameter u in [0,1] on line k, time t
    var dy=(k-2)*9*(1-u*0.85);
    var x0=-20,y0=420, x3=A.x-6,y3=A.y+4;
    var x1=120,y1=440, x2=200,y2=A.y+60;
    var m=1-u, x=m*m*m*x0+3*m*m*u*x1+3*m*u*u*x2+u*u*u*x3, y=m*m*m*y0+3*m*m*u*y1+3*m*u*u*y2+u*u*u*y3;
    y+=dy+Math.sin(u*9-t*1.6+k*0.4)*6*(1-u)*(1-u);
    return [x,y];
  }
  var notes=[], waves=[], eeg=[[],[],[],[]], pend=[], last=0, next=0, nIdx=0;
  var EX0=BX+945*BS+14, EY=[120,158,196,234], EL=W-EX0;
  for(var c=0;c<4;c++) for(var i=0;i<EL;i++) eeg[c].push(0);
  var running=false;
  function rgba(c,a){return 'rgba('+c[0]+','+c[1]+','+c[2]+','+a+')';}
  function frame(ts){
    if(!running) return; requestAnimationFrame(frame);
    var t=ts/1000, dt=Math.min(0.05,t-(last||t)); last=t;
    if(cv.width!==Math.round(host.clientWidth*DPR)){cv.width=Math.round(host.clientWidth*DPR); cv.height=Math.round(host.clientWidth*DPR*H/W);}
    var sc=cv.width/W; ctx.setTransform(sc,0,0,sc,0,0); ctx.clearRect(0,0,W,H);
    // spawn notes
    if(t>next){ var sur=(nIdx%7===5); notes.push({u:0,k:[2,1,3,0,2,4,1,3][nIdx%8],sur:sur,g:Math.random()<0.5?'♪':'♫'}); nIdx++; next=t+0.42+Math.random()*0.12; }
    // staff lines
    for(var k=0;k<5;k++){ ctx.beginPath(); for(var j=0;j<=60;j++){var p=staff(k,t,j/60); j?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1]);} ctx.strokeStyle='rgba(150,144,134,.55)'; ctx.lineWidth=1.1; ctx.stroke(); }
    ctx.font='54px FreeSerif, "Apple Symbols", serif'; ctx.fillStyle='rgba(95,93,80,.55)'; var cp=staff(2,t,0.04); ctx.fillText('𝄞',cp[0]-8,cp[1]+20);
    // notes
    for(var n=notes.length-1;n>=0;n--){ var no=notes[n]; no.u+=dt*0.27*(1+no.u*0.6);
      if(no.u>=1){ waves.push({r:0,s:no.sur?1.6:1}); pend.push({t:t+0.16,s:no.sur?1.7:1}); notes.splice(n,1); continue; }
      var p=staff(no.k,t,no.u), a=Math.min(1,no.u*6)*(no.u>0.85?(1-no.u)/0.15:1), col=no.sur?OR:INK;
      for(var q=1;q<=5;q++){var pq=staff(no.k,t,Math.max(0,no.u-q*0.012)); ctx.fillStyle=rgba(no.sur?OR:[120,114,104],a*0.12*(6-q)/5); ctx.beginPath(); ctx.arc(pq[0],pq[1],3.2,0,7); ctx.fill();}
      ctx.font=(26-no.u*8)+'px FreeSerif, serif'; ctx.fillStyle=rgba(col,a); ctx.fillText(no.g,p[0]-6,p[1]+7);
    }
    // waves across the cortex
    for(var w=waves.length-1;w>=0;w--){ waves[w].r+=dt*230; if(waves[w].r>520) waves.splice(w,1); }
    if(ready){
      for(var i2=0;i2<dots.length;i2++){ var d=dots[i2], dx=d.x-A.x, dy=d.y-A.y, dist=Math.sqrt(dx*dx+dy*dy);
        for(var w2=0;w2<waves.length;w2++){ var band=Math.abs(dist-waves[w2].r); if(band<14){ d.e=Math.max(d.e,(1-band/14)*waves[w2].s*Math.max(0.15,1-dist/460)); } }
        d.e*=0.955;
        var base=d.k?[226,160,110]:[110,106,96], e=Math.min(1,d.e);
        var r=base[0]+(OR[0]-base[0])*e, g=base[1]+(OR[1]-base[1])*e, b=base[2]+(OR[2]-base[2])*e;
        ctx.fillStyle='rgba('+(r|0)+','+(g|0)+','+(b|0)+','+(0.55+0.45*e)+')';
        ctx.beginPath(); ctx.arc(d.x,d.y,d.s+e*1.6,0,7); ctx.fill();
      }
    }
    // pulse at the arrival point
    var pul=0; for(var w3=0;w3<waves.length;w3++) pul=Math.max(pul,Math.max(0,1-waves[w3].r/60));
    ctx.fillStyle=rgba(OR,0.25+0.5*pul); ctx.beginPath(); ctx.arc(A.x,A.y,5+6*pul,0,7); ctx.fill();
    // EEG streams out to the right
    var spike=0; for(var pi=pend.length-1;pi>=0;pi--){ var dd=t-pend[pi].t; if(dd>0.14){pend.splice(pi,1);continue;} if(dd>0) spike=Math.max(spike,pend[pi].s*Math.sin(dd/0.14*Math.PI)); }
    var steps=Math.max(1,Math.round(dt*120));
    for(var c2=0;c2<4;c2++){ var gain=[0.8,1.3,0.9,0.5][c2];
      for(var s=0;s<steps;s++){ eeg[c2].unshift(-spike*16*gain+(Math.random()-.5)*5+Math.sin(t*23+c2*2)*2); eeg[c2].pop(); }
      ctx.beginPath(); for(var xi=0;xi<EL;xi+=2){ var yy=EY[c2]+eeg[c2][xi]; xi?ctx.lineTo(EX0+xi,yy):ctx.moveTo(EX0,yy); }
      var grd=ctx.createLinearGradient(EX0,0,W,0); var col2=c2===1?OR:BL; grd.addColorStop(0,rgba(col2,0.95)); grd.addColorStop(1,rgba(col2,0));
      ctx.strokeStyle=grd; ctx.lineWidth=c2===1?2:1.5; ctx.stroke();
    }
    ctx.font='600 12px "Fira Sans", sans-serif'; ctx.fillStyle='rgba(95,93,80,.8)'; ctx.fillText('EEG',EX0+4,EY[3]+34);
  }
  function check(){ var on=!!host.closest('section.present'); if(on&&!running){running=true;last=0;requestAnimationFrame(frame);} if(!on) running=false; }
  if(window.Reveal){ Reveal.on('ready',check); Reveal.on('slidechanged',check); }
  setTimeout(check,300);
})();
