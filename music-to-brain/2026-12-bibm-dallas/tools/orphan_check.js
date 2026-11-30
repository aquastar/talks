// Orphan check: any title or text block whose last line holds a single word. Fix by rewriting or widening.
// usage: NODE_PATH=$(npm root -g) node tools/orphan_check.js [slide numbers comma separated]
const {chromium}=require('playwright');const path=require('path');
const RV='/tmp/claude-0/rv/node_modules/reveal.js/';
(async()=>{const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:660}});
await p.route('**/*',r=>{const u=r.request().url();if(u.includes('cdnjs.cloudflare.com/ajax/libs/reveal.js')){let f=u.split('/5.1.0/')[1].replace('.min.','.');if(f==='reveal.css')f='dist/reveal.css';else if(f==='reveal.js')f='dist/reveal.js';else if(f.startsWith('theme/'))f='dist/'+f;return r.fulfill({path:RV+f});}if(u.startsWith('file://'))return r.continue();return r.abort();});
await p.goto('file://'+path.resolve(__dirname,'..','index.html'));await p.waitForFunction(()=>window.Reveal&&Reveal.isReady());
const n=await p.evaluate(()=>Reveal.getHorizontalSlides().length);let total=0;
for(let h=0;h<n;h++){if(only&&!only.includes(h+1))continue;
 await p.evaluate(h=>{Reveal.slide(h,0);let i=0;while(Reveal.nextFragment()&&i<20)i++;},h);await p.waitForTimeout(700);
 const hits=await p.evaluate(()=>{const sec=Reveal.getCurrentSlide(),out=[];
  const els=[...sec.querySelectorAll('h1,h2,p,li,figcaption,.key,.tldr,div.side')].filter(e=>!e.closest('aside')&&!e.closest('.ref')&&e.getBoundingClientRect().height>0);
  for(const e of els){if(els.some(o=>o!==e&&e.contains(o)&&/^(P|LI|H2)$/.test(o.tagName)))continue;
   const words=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let t;
   while(t=w.nextNode()){if(t.parentElement.closest('svg,button,.status'))continue;const re=/\S+/g;let m;while(m=re.exec(t.data)){const r=document.createRange();r.setStart(t,m.index);r.setEnd(t,m.index+m[0].length);const b=r.getClientRects()[0];if(b)words.push({w:m[0],top:Math.round(b.top)})}}
   if(words.length<3||(e.tagName==='FIGCAPTION'&&e.querySelector('span')))continue;const lines=[];for(const x of words){const L=lines.find(l=>Math.abs(l.top-x.top)<6);if(L)L.n.push(x.w);else lines.push({top:x.top,n:[x.w]})}
   lines.sort((a,b)=>a.top-b.top);if(lines.length>1&&lines[lines.length-1].n.length===1)out.push(e.tagName+': "'+e.textContent.trim().replace(/\s+/g,' ').slice(0,70)+'" ends with "'+lines[lines.length-1].n[0]+'"')}
  return out});
 if(hits.length){total+=hits.length;console.log('slide '+(h+1));hits.forEach(x=>console.log('   '+x));}}
console.log('orphans',total);await b.close();})();
