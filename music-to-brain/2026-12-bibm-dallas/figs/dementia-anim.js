// Opening: Alzheimer damage spreads across a dotted brain, the region holding long known music stays lit.
(function(){
  var host=document.getElementById('dembrain'); if(!host) return;
  var cv=host.querySelector('canvas'), ctx=cv.getContext('2d'), sec=host.closest('section');
  var W=760,H=520, BX=40,BY=20,BS=0.72, dots=[], ready=false;
  var ORG=null, MUS=null, img=new Image();
  img.onload=function(){
    var w=Math.round(945*BS), h=Math.round(666*BS), oc=document.createElement('canvas'); oc.width=w; oc.height=h;
    var o=oc.getContext('2d'); o.drawImage(img,0,0,w,h); var d=o.getImageData(0,0,w,h).data, pk=[];
    for(var y=0;y<h;y+=2) for(var x=0;x<w;x+=2){ var i=(y*w+x)*4, r=d[i],g=d[i+1],b=d[i+2],a=d[i+3]; if(a<40) continue;
      var dark=(r+g+b)/3<150, peach=r>235&&g>195&&g<225&&b<200;
      if(peach) pk.push([BX+x,BY+y]);
      if(dark&&Math.random()<0.5) dots.push({x:BX+x+(Math.random()-.5),y:BY+y+(Math.random()-.5),s:1.1});
      else if(!dark&&Math.random()<0.035) dots.push({x:BX+x,y:BY+y,s:1.0}); }
    // disease starts low in the temporal lobe, music memory sits near the top, toward the front
    var sx=0,sy=0; pk.forEach(function(p){sx+=p[0];sy+=p[1];}); ORG={x:sx/pk.length-30,y:sy/pk.length+30};
    MUS={x:BX+w*0.44,y:BY+h*0.13,r:52};
    dots.forEach(function(p){ var dx=p.x-ORG.x, dy=p.y-ORG.y; p.d=Math.sqrt(dx*dx+dy*dy)+Math.random()*40; var mx=p.x-MUS.x, my=p.y-MUS.y; p.m=Math.sqrt(mx*mx+my*my)<MUS.r; });
    ready=true;
  };
  img.src=host.dataset.brain;
  var running=false, start=null, phase=0;
  function frac(){ return sec.querySelectorAll('.fragment.visible.demstep').length; }
  function frame(ts){
    if(!running) return; requestAnimationFrame(frame);
    var dpr=Math.min(2,window.devicePixelRatio||1)*1.25; if(cv.width!==Math.round(host.clientWidth*dpr)){cv.width=Math.round(host.clientWidth*dpr); cv.height=Math.round(host.clientWidth*dpr*H/W);}
    var sc=cv.width/W; ctx.setTransform(sc,0,0,sc,0,0); ctx.clearRect(0,0,W,H); if(!ready) return;
    var f=frac(); if(f>=1&&start===null) start=ts; if(f<1) start=null;
    var R=start===null?-1:(ts-start)/1000*95, pul=0.5+0.5*Math.sin(ts/380);
    for(var i=0;i<dots.length;i++){ var p=dots[i], lost=R>p.d, edge=R>p.d-40&&!lost;
      var col, a, sz=p.s;
      if(p.m){ col=[247,105,2]; a=0.55+0.45*(f>=1?pul:0.4); sz=p.s+ (f>=1?0.9*pul:0.3); }
      else if(lost){ col=[178,173,164]; a=0.5; }
      else if(edge){ col=[120,110,100]; a=0.9; sz=p.s+0.6; }
      else { col=[96,92,84]; a=0.75; }
      ctx.fillStyle='rgba('+col.join(',')+','+a+')'; ctx.beginPath(); ctx.arc(p.x,p.y,sz,0,7); ctx.fill(); }
    if(f>=2){ ctx.strokeStyle='rgba(247,105,2,.85)'; ctx.lineWidth=2; ctx.beginPath(); ctx.arc(MUS.x,MUS.y,MUS.r+10+4*pul,0,7); ctx.stroke();
      ctx.font='600 20px et-book,Georgia,serif'; ctx.fillStyle='#C45200'; ctx.fillText('long known music',MUS.x+MUS.r+22,MUS.y-6);
      ctx.font='15px et-book,Georgia,serif'; ctx.fillStyle='#5F5D50'; ctx.fillText('on the inner surface, shown here roughly',MUS.x+MUS.r+22,MUS.y+16); }
  }
  function check(){ var on=sec.classList.contains('present'); if(on&&!running){running=true;requestAnimationFrame(frame);} if(!on){running=false;start=null;} }
  if(window.Reveal){ Reveal.on('ready',check); Reveal.on('slidechanged',check); }
  setTimeout(check,300);
})();
