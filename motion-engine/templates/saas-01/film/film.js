window.__timelines=window.__timelines||{};
const DUR=__DUR__, BJ=__BJ__, T=__T__, ROWS=__ROWS__, QUERY=__QUERY__, TYPE=__TYPE__, QTYPE=__QTYPE__;
const tl=gsap.timeline({paused:true});
const seen=new Set();
function ft(t,f,to,p){ to=Object.assign({},to); const key=(typeof t==='string')?t:t; if(seen.has(key)) to.immediateRender=false; seen.add(key); return tl.fromTo(t,f,to,p); }
const W=s=>Array.from(document.querySelectorAll(s));
const $=s=>document.querySelector(s);
function bez(x1,y1,x2,y2){ const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
  const X=t=>((ax*t+bx)*t+cx)*t, Y=t=>((ay*t+by)*t+cy)*t, dX=t=>(3*ax*t+2*bx)*t+cx;
  return p=>{ if(p<=0) return 0; if(p>=1) return 1; let t=p; for(let i=0;i<8;i++){ const d=dX(t); if(Math.abs(d)<1e-6) break; t-=(X(t)-p)/d; t=Math.min(1,Math.max(0,t)); } return Y(t); }; }
const GLIDE=bez(0.42,0,0.12,1);      // soft start, very long landing
const LAND=bez(0.16,1,0.3,1);        // principles C2.8 silky landing
const cl=(x)=>x<0?0:x>1?1:x;

// ================= ACT 1 =================
ft('#cam',{scale:1},{scale:1.035,duration:T.TZ,ease:'sine.inOut',transformOrigin:'540px 960px'},0);
ft('#bg',{x:0,y:0},{x:-60,y:-50,duration:DUR,ease:'none'},0);
const G=document.getElementById('rollG');
const C=['k0','k1','k2'].map(id=>{const e=document.getElementById(id); return e.offsetTop+e.offsetHeight/2;});
const Y=C.map(c=>960-c);
ft('#rollD',{y:40},{y:-110,duration:T.k2out+0.4,ease:'none'},0);
ft(G,{y:Y[0]+120},{y:Y[0],duration:1.0,ease:LAND},0);
ft(G,{y:Y[0]},{y:Y[1],duration:1.05,ease:GLIDE},T.k1in-0.25);
ft(G,{y:Y[1]},{y:Y[2],duration:1.05,ease:GLIDE},T.k2in-0.25);
function blockIn(id,t,first){ const ws=W('#'+id+' .w');
  ws.forEach((el,k)=>ft(el,{opacity:first?.55:0,filter:`blur(${first?6:16}px)`,y:first?14:40},{opacity:1,filter:'blur(0px)',y:0,duration:first?.7:.95,ease:LAND},t+k*.07));
  const tile='#'+id+'t';
  ft(tile,{opacity:first?.5:0,filter:`blur(${first?6:16}px)`,y:first?14:40,scale:.9},{opacity:1,filter:'blur(0px)',y:0,scale:1,duration:first?.7:.95,ease:LAND},t+.06);
  ft(tile+'s',{opacity:0},{opacity:1,duration:.9,ease:LAND},t+.12); }
function blockOut(id,t){ ft('#'+id,{opacity:1,filter:'blur(0px)'},{opacity:0,filter:'blur(16px)',duration:.85,ease:'power1.in'},t); }
blockIn('k0',T.k0in,true);
blockOut('k0',T.k0out); blockIn('k1',T.k1in);
const tick=document.querySelector('#k1t .tick'); const TL0=tick.getTotalLength(); tick.style.strokeDasharray=TL0;
ft(tick,{strokeDashoffset:TL0},{strokeDashoffset:0,duration:.5,ease:LAND},T.tick);
blockOut('k1',T.k1out); blockIn('k2',T.k2in);

const TB=T.TB;
ft('#k2',{opacity:1,filter:'blur(0px)',scale:1},{opacity:0,filter:'blur(14px)',scale:.86,duration:.45,ease:'power2.in'},T.k2out);
const order=BJ.map(b=>[b,Math.hypot(b[1]-540,b[2]-960)]).sort((a,b)=>a[1]-b[1]).map(x=>x[0]);
order.forEach((b,k)=>{ const [id,cx,cy,r,d]=b; const near=d.startsWith('near');
  const blur = d==='far'?6:(near?15:(d==='hero'?0:2)); const op = d==='far'?.6:1;
  const t0=TB+k*.03;
  ft('#'+id,{x:(540-cx)*.92,y:(960-cy)*.92,rotation:r*.15,scale:.2,opacity:0,filter:'blur(16px)'},
           {x:(cx-540)*.05,y:(cy-960)*.05,rotation:r,scale:1,opacity:op,filter:`blur(${blur}px)`,duration:1.0,ease:LAND},t0);
  const f = d==='far'?.03:(near?.14:.07);
  ft('#'+id,{x:(cx-540)*.05,y:(cy-960)*.05},{x:(cx-540)*(.05+f),y:(cy-960)*(.05+f),duration:T.TZ+0.4-t0-1.0,ease:'none'},t0+1.0);
});
const cnt=document.getElementById('cnt'), CN={v:0}, SEQ=[3,5,8,12,15,19,23,27];
ft(CN,{v:0},{v:SEQ.length-1,duration:.8,ease:'power2.inOut',onUpdate:()=>{cnt.textContent=SEQ[Math.round(CN.v)];}},TB+0.25);

// clock: 9:00 -> 11:40 red -> 14:00 ink -> 17:00 green
const TC=T.TC, ROW=74;
ft('#clock',{opacity:0,y:-20,filter:'blur(8px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.9,ease:LAND},0.1);
ft('#ho',{y:0},{y:-2*ROW,duration:.8,ease:'power3.inOut'},TC);
ft('#ht',{y:0},{y:-ROW,duration:.6,ease:'power3.inOut'},TC+0.15);
ft('#mt',{y:0},{y:-4*ROW,duration:.85,ease:'power3.inOut'},TC+0.05);
ft('#clock',{color:'#191919'},{color:'#EB5A3C',duration:.35,ease:'power1.inOut'},TC+0.6);
ft('#clock',{scale:1},{scale:1.06,duration:.35,ease:'sine.inOut',yoyo:true,repeat:1},TC+0.7);
ft('#ho',{y:-2*ROW},{y:-3*ROW,duration:.5,ease:'power3.inOut'},T.C14);
ft('#mt',{y:-4*ROW},{y:-5*ROW,duration:.5,ease:'power3.inOut'},T.C14+0.05);
ft('#clock',{color:'#EB5A3C'},{color:'#191919',duration:.4,ease:'power1.inOut'},T.C14+0.2);
ft('#ho',{y:-3*ROW},{y:-4*ROW,duration:.45,ease:'power3.inOut'},T.C17);
ft('#clock',{color:'#191919'},{color:'#2E9D6A',duration:.35,ease:'power1.inOut'},T.C17+0.2);
ft('#clock',{scale:1},{scale:1.06,duration:.3,ease:'sine.inOut',yoyo:true,repeat:1},T.C17+0.25);

// "Still searching."
const T4=T.T4;
ft('#chaos',{filter:'blur(0px)'},{filter:'blur(5px)',duration:.6,ease:'power2.out'},T4);
ft('#glow',{opacity:0,scale:.85},{opacity:1,scale:1,duration:.8,ease:LAND},T4);
W('#still .w').forEach((el,k)=>ft(el,{opacity:0,filter:'blur(14px)',y:40},{opacity:1,filter:'blur(0px)',y:0,duration:.9,ease:LAND},T4+.1+k*.08));
ft('#still .in',{scale:.99},{scale:1.02,duration:T.TZ-T4,ease:'sine.inOut'},T4);

// zoom-through
const TZ=T.TZ;
ft('#zg',{scale:1},{scale:.975,duration:.12,ease:'power1.out',transformOrigin:'540px 960px'},TZ-0.12);
ft('#zg',{scale:.975,filter:'blur(0px)',opacity:1},{scale:5.2,filter:'blur(26px)',opacity:0,duration:.28,ease:'power4.in',transformOrigin:'540px 960px'},TZ);
ft('#flash',{opacity:0,scale:.6},{opacity:.95,scale:1,duration:.17,ease:'power2.in'},TZ+0.09);
ft('#flash',{opacity:.95},{opacity:0,duration:.55,ease:'power2.out'},TZ+0.26);
ft('#clock',{opacity:1},{opacity:.55,duration:.4,ease:'power1.out'},TZ+0.1);
const TL=T.TL;
ft('#nlogo',{scale:.16,opacity:0,filter:'blur(10px)',rotation:-10},{scale:1,opacity:1,filter:'blur(0px)',rotation:-2,duration:.8,ease:'expo.out'},TL);
ft('#meet',{x:60,opacity:0,filter:'blur(14px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.85,ease:LAND},TL+0.2);
ft('#notion span',{x:-50,opacity:0,filter:'blur(12px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.8,ease:LAND,stagger:.03},TL+0.26);
ft('#lockin',{scale:.985},{scale:1.012,duration:T.TP-TL-0.15,ease:'sine.inOut'},TL+0.2);

// ================= ACT 2 =================
const TP=T.TP;
ft('#clock',{opacity:.55},{opacity:1,duration:.5,ease:'power1.inOut'},TP);
// lockup -> page header (logo continuity). measure geometry at rest.
const lr=$('#nlogo').getBoundingClientRect();
const hd={x:90+44+29, y:560+59};                       // header logo centre (static CSS: page left 90/top 560, padding 44, img 58)
const dx=hd.x-(lr.left+lr.width/2), dy=hd.y-(lr.top+lr.height/2);
ft('#meet',{x:0,opacity:1,filter:'blur(0px)'},{x:-50,opacity:0,filter:'blur(12px)',duration:.4,ease:'power2.in'},TP);
ft('#notion span',{x:0,opacity:1,filter:'blur(0px)'},{x:30,opacity:0,filter:'blur(12px)',duration:.28,ease:'power2.in',stagger:.012},TP);
ft('#lock',{x:0,y:0},{x:dx,y:dy,duration:.8,ease:GLIDE},TP+0.05);
ft('#nlogo',{scale:1,rotation:-2,boxShadow:'0 0 0 1px rgba(25,25,25,.06),0 3px 8px rgba(25,25,25,.07),0 34px 64px -20px rgba(25,25,25,.34)'},
            {scale:58/112,rotation:0,boxShadow:'0 0 0 0px rgba(25,25,25,0),0 0px 0px rgba(25,25,25,0),0 0px 0px 0px rgba(25,25,25,0)',duration:.8,ease:GLIDE},TP+0.05);
ft('#nlogo',{backgroundColor:'rgba(255,255,255,1)'},{backgroundColor:'rgba(255,255,255,0)',duration:.4,ease:'power1.inOut'},TP+0.45);
ft('#lock',{opacity:1},{opacity:0,duration:.12,ease:'none'},TP+0.86);
ft('#phd img',{opacity:0},{opacity:1,duration:.12,ease:'none'},TP+0.84);
ft('#page',{opacity:0,scale:.9,y:80,filter:'blur(12px)'},{opacity:1,scale:1,y:0,filter:'blur(0px)',duration:.95,ease:LAND},TP+0.08);
ft('#phd .ws,#phd .bc',{opacity:0,x:-20},{opacity:1,x:0,duration:.6,ease:LAND,stagger:.06},TP+0.75);
W('#pc .ptitle:not(.db),#pc .psub').forEach((e,k)=>ft(e,{opacity:0,y:24,filter:'blur(8px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.7,ease:LAND},TP+0.3+k*.06));
// the chaos pieces fly back and snap into the page (same direction they flew out: inward)
const SF=[[-520,-420,-14],[260,-640,12],[520,460,-10]];
T.SN.forEach((t,k)=>{ const [x,y,r]=SF[k];
  ft('#sc'+k,{x:x,y:y,rotation:r,scale:1.3,opacity:0,filter:'blur(14px)'},{x:0,y:0,rotation:0,scale:1,opacity:1,filter:'blur(0px)',duration:.5,ease:'power3.out'},t-0.42);
  ft('#sc'+k,{scale:1},{scale:.975,duration:.07,ease:'power1.out',yoyo:true,repeat:1},t);
});
// glide down the page to the tasks database; camera a touch closer
const dbT=$('#pc .ptitle.db').offsetTop-6;
ft('#pc',{y:0},{y:-dbT,duration:.8,ease:GLIDE},T.GL);
ft('#page',{scale:1},{scale:1.04,duration:T.TW-T.GL,ease:'sine.inOut'},T.GL);
ft('#act2',{scale:1},{scale:1.02,duration:T.TW-TP,ease:'sine.inOut',transformOrigin:'540px 960px'},TP);
// headline
W('#h2 .w').forEach((el,k)=>ft(el,{opacity:0,filter:'blur(14px)',y:40},{opacity:1,filter:'blur(0px)',y:0,duration:.9,ease:LAND},T.H2+k*.07));
const ell=$('#ellp'), EL=ell.getTotalLength(); ell.style.strokeDasharray=EL;
ft(ell,{strokeDashoffset:EL},{strokeDashoffset:0,duration:.55,ease:'power2.inOut'},T.H2+0.62);
W('#h2 .w').forEach((el,k)=>ft(el,{opacity:1,filter:'blur(0px)',y:0},{opacity:0,filter:'blur(12px)',y:-40,duration:.5,ease:'power2.in'},T.H2out+k*.03));
// Agent: deterministic cursor + typing driven by time (robust to seeking)
const rowsEl=[2,3,4].map(i=>document.getElementById('row'+i)), tts=[2,3,4].map(i=>document.getElementById('tt'+i));
const ag=$('#agent');
const pos=k=>{ const r=rowsEl[k]; return {y:r.offsetTop+r.offsetHeight/2-22, x0:r.offsetLeft+tts[k].offsetLeft}; };
function agentAt(t){
  let ak=0; for(let k=0;k<3;k++){ if(t>=T.R[k]-0.2) ak=k; }
  for(let k=0;k<3;k++){ const n=TYPE[k].filter(x=>x<=t).length; tts[k].textContent=ROWS[k].slice(0,n);
    rowsEl[k].classList.toggle('typing', k===ak && t>=T.R[k]-0.2 && t<T.R[k]+T.RD+0.12); }
  const p=pos(ak), caret=k=>{const q=pos(k); return q.x0+tts[k].offsetWidth+4;};
  let x=caret(ak), y=p.y;
  if(ak>0 && t<T.R[ak]){ const u=GLIDE(cl((t-(T.R[ak]-0.2))/0.2)); const pp=pos(ak-1);
    y=pp.y+(p.y-pp.y)*u; x=caret(ak-1)+(caret(ak)-caret(ak-1))*u; }
  ag.style.transform=`translate(${x}px,${y}px)`;
}
const PX={t:0};
ft(PX,{t:T.R[0]-0.45},{t:T.CAS+0.6,duration:T.CAS+0.6-(T.R[0]-0.45),ease:'none',onUpdate:()=>agentAt(PX.t)},T.R[0]-0.45);
ft('#agent',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.45,ease:LAND},T.R[0]-0.3);
ft('#agent',{opacity:1},{opacity:0,duration:.35,ease:'power1.in'},T.CAS+0.25);
[2,3,4].forEach((i,k)=>ft('#ow'+i,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.45,ease:LAND},T.R[k]+T.RD+0.04));
// status cascade
[1,2,3,4].forEach((i,k)=>{ const t=T.CAS+k*0.12;
  ft(`#pl${i} .b`,{yPercent:100},{yPercent:0,duration:.38,ease:LAND},t);
  ft(`#pl${i} .a`,{yPercent:0,opacity:1},{yPercent:-100,opacity:0,duration:.38,ease:LAND},t); });
// search -> answer
ft('#dim',{opacity:0},{opacity:1,duration:.45,ease:'power2.out'},T.SR-0.05);
ft('#srch',{opacity:0,y:-50,scale:.96,filter:'blur(10px)'},{opacity:1,y:0,scale:1,filter:'blur(0px)',duration:.7,ease:LAND},T.SR);
const sq=$('#sq'), QX={t:0};
ft(QX,{t:T.SQ-0.01},{t:T.ANS+0.2,duration:T.ANS+0.21-T.SQ,ease:'none',onUpdate:()=>{ sq.textContent=QUERY.slice(0,QTYPE.filter(x=>x<=QX.t).length); }},T.SQ-0.01);
ft('#srch .car',{opacity:1},{opacity:0,duration:.2,ease:'none'},T.ANS);
ft('#ans',{opacity:0,scaleY:.2,y:-40,filter:'blur(12px)'},{opacity:1,scaleY:1,y:0,filter:'blur(0px)',duration:.6,ease:LAND},T.ANS);
ft('#ans .ain',{opacity:0,y:-24},{opacity:1,y:0,duration:.7,ease:LAND},T.ANS+0.12);

// ================= ACT 3 =================
const TW=T.TW;
ft('#act2',{x:0},{x:-22,duration:.14,ease:'power1.out'},TW-0.24);                     // anticipation
ft('#act2',{x:-22,filter:'blur(0px)'},{x:1350,filter:'blur(22px)',duration:.4,ease:'power4.in'},TW-0.1);
ft('#dark',{x:-1400,filter:'blur(18px)'},{x:0,filter:'blur(0px)',duration:.62,ease:'expo.out'},TW+0.0);           // pushes in right behind the page, same direction, decelerates
ft('#la',{x:-300,opacity:0,filter:'blur(18px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.9,ease:LAND},T.LA);
ft('#launched',{scale:.99},{scale:1.02,duration:T.LAout-T.LA+0.5,ease:'sine.inOut'},T.LA);
ft('#la',{y:0,opacity:1,filter:'blur(0px)'},{y:-130,opacity:0,filter:'blur(14px)',duration:.55,ease:'power2.in'},T.LAout);
// echo
ft('#ec1',{opacity:0,y:70,filter:'blur(16px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.9,ease:LAND},T.EC+0.05);
ft('#ec0',{opacity:0,y:-40,filter:'blur(10px)'},{opacity:.3,y:-170,filter:'blur(2px)',duration:.9,ease:LAND},T.EC+0.27);
ft('#ec2',{opacity:0,y:40,filter:'blur(10px)'},{opacity:.13,y:170,filter:'blur(3px)',duration:.9,ease:LAND},T.EC+0.49);
ft('#echo',{scale:1},{scale:1.03,duration:T.COL-T.EC,ease:'sine.inOut',transformOrigin:'540px 0px'},T.EC);
// collapse into the logo tile
const COL=T.COL;
ft('#ec0',{opacity:.3,y:-170,filter:'blur(2px)'},{opacity:0,y:0,filter:'blur(10px)',duration:.4,ease:'power3.in'},COL);
ft('#ec2',{opacity:.13,y:170,filter:'blur(3px)'},{opacity:0,y:0,filter:'blur(10px)',duration:.4,ease:'power3.in'},COL);
ft('#ec1',{opacity:1,scale:1,filter:'blur(0px)'},{opacity:0,scale:.22,filter:'blur(12px)',duration:.42,ease:'power3.in'},COL+0.02);
ft('#etile',{opacity:0,scale:.2,rotation:-8},{opacity:1,scale:1,rotation:0,duration:.65,ease:LAND},COL+0.24);
ft('#endbg',{clipPath:'circle(0px at 540px 960px)'},{clipPath:'circle(1300px at 540px 960px)',duration:.85,ease:'power3.inOut'},COL+0.15);
ft('#clock',{opacity:1},{opacity:0,y:-20,duration:.4,ease:'power2.in'},COL);
// end lockup: tile slides left, "Notion" arrives, tagline, url
const en=$('#ename'), tw=en.offsetWidth, tot=180+40+tw, L0=540-tot/2;
const tdx=L0-450, ex0=(L0+180+40)-(540-tw/2);
const END=T.END;
ft('#etile',{x:0},{x:tdx,duration:.85,ease:GLIDE},END-0.1);
ft('#ename',{x:ex0+80},{x:ex0,duration:.9,ease:LAND},END);
ft('#ename span',{opacity:0,filter:'blur(12px)'},{opacity:1,filter:'blur(0px)',duration:.7,ease:LAND,stagger:.03},END+0.02);
ft('#tag',{opacity:0,y:30,filter:'blur(12px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.85,ease:LAND},END+0.22);
['#ulp','#ulp2'].forEach((s,k)=>{ const p=$(s), L=p.getTotalLength(); p.style.strokeDasharray=L;
  ft(p,{strokeDashoffset:L},{strokeDashoffset:0,duration:.5,ease:'power2.inOut'},END+0.5+k*.13); });
ft('#url',{opacity:0,y:20},{opacity:1,y:0,duration:.7,ease:LAND},END+0.42);
ft('#lab',{opacity:0},{opacity:1,duration:.8,ease:'power1.inOut'},END+0.6);
ft('#act3',{scale:1},{scale:1.045,duration:DUR-COL,ease:'sine.inOut',transformOrigin:'540px 960px'},COL);
ft('#endbg',{backgroundPosition:'0px 0px'},{backgroundPosition:'0px -60px',duration:DUR-COL,ease:'none'},COL);

tl.set(['#cam','#ghosts'],{display:'none'},TZ+0.5);
// ghost copies (real zoom blur): snapshot the act-1 scene at TZ
tl.seek(TZ-0.005);
const gh=document.getElementById('ghosts'), src=document.getElementById('zg');
for(let k=1;k<=6;k++){ const c=src.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(e=>e.removeAttribute('id')); gh.appendChild(c);
  ft(c,{scale:.975,opacity:0,filter:'blur(0px)'},{scale:5.2-k*.55,opacity:.16,filter:`blur(${10+k*3}px)`,duration:.26,ease:'power4.in',transformOrigin:'540px 960px'},TZ+k*.012);
  ft(c,{opacity:.16},{opacity:0,duration:.14,ease:'power1.in'},TZ+0.24+k*.01); }
tl.seek(0);
tl.to({},{duration:0.001},DUR-0.001);
window.__timelines['main']=tl; tl.seek(0);
