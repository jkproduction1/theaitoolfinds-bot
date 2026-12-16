"""Notion spec ad (Motion Engine saas-01) — first 5.0 s: Launch day → Docs/Tasks/Notes → burst → Still searching → zoom-through → Meet Notion.
Writes index.html for HyperFrames (window.__timelines['main']). Logo assets/notion.svg used unchanged (Jan-supplied)."""
import json
from pathlib import Path

HERE = Path(__file__).parent
DUR = 5.0

IC = {
    "doc": '<svg class="ic" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/></svg>',
    "task": '<svg class="ic" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="4"/><path class="tick" d="M8.5 12.5l2.5 2.5 4.5-5"/></svg>',
    "note": '<svg class="ic" viewBox="0 0 24 24"><path d="M5 4h14v11l-5 5H5z"/><path d="M14 20v-5h5M9 9h6"/></svg>',
    "cal": '<svg class="ic" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/></svg>',
    "search": '<svg class="ic" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg>',
    "clock": '<svg class="ic" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
}


def words(txt, pid):
    return "".join(f'<span class="w" id="{pid}w{i}">{w}</span>' for i, w in enumerate(txt.split()))


def tile(kind, pid, note=False):
    cls = "tl note" if note else "tl"
    return (f'<span class="slot"><span class="tsh" id="{pid}sh"></span>'
            f'<span class="{cls}" id="{pid}t">{IC[kind]}</span></span>')


PH = [
    ("p0", f'<div class="line">{words("Launch day.", "p0")}</div>'),
    ("p1", f'<div class="line"><span class="w" id="p1w0">Docs</span>{tile("doc", "p1")}<span class="w" id="p1w1">here.</span></div>'),
    ("p2", f'<div class="line"><span class="w" id="p2w0">Tasks</span>{tile("task", "p2")}<span class="w" id="p2w1">there.</span></div>'),
    ("p3", f'<div class="line"><span class="w" id="p3w0">Notes</span>{tile("note", "p3", True)}</div>'
           f'<div class="line">{words("somewhere else.", "p3x")}</div>'),
    ("p4", f'<div class="line">{words("Still searching.", "p4")}</div>'),
]

# burst elements: (id, kind, left, top, w, h, rot, depth, label)  depth: far | mid | near
B = [
    ("b0", "win", 300, 640, 230, 170, -8, "far", ""),
    ("b1", "win", 600, 700, 220, 160, 9, "far", ""),
    ("b2", "tab", 330, 1180, 0, 0, 6, "far", ("cal", "Q3 planning")),
    ("b3", "tab", 640, 1150, 0, 0, -7, "far", ("search", "Where's the deck?")),
    ("b4", "brief", 250, 800, 580, 330, -2, "hero", ""),
    ("b5", "tasks", 640, 330, 380, 300, 12, "mid", ""),
    ("b6", "sticky", 70, 1270, 300, 280, -14, "mid", ""),
    ("b7", "tab", 90, 520, 0, 0, -9, "mid", ("note", "Meeting notes")),
    ("b8", "tab", 610, 1330, 0, 0, 7, "mid", ("task", "Sprint 14")),
    ("b9", "win", -160, 120, 520, 380, -16, "near", ""),
    ("b10", "win", 760, 1520, 520, 420, 14, "near", ""),
    ("b11", "tab", 700, 60, 0, 0, 10, "nearT", ("doc", "Wiki — old")),
    ("b12", "win", -260, 880, 420, 560, -22, "near", ""),
    ("b13", "tab", 820, 860, 0, 0, 18, "nearT", ("note", "Notes")),
]


def belem(b):
    i, kind, l, t, w, h, r, d, lab = b
    st = f"left:{l}px;top:{t}px;" + (f"width:{w}px;height:{h}px;" if w else "")
    if kind == "win":
        inner = '<div class="bar"><i></i><i></i><i></i></div><div class="ln"></div><div class="ln" style="width:60%"></div>'
        return f'<div class="be win card {d}" id="{i}" style="{st}" data-r="{r}">{inner}</div>'
    if kind == "tab":
        ic, txt = lab
        badge = '<div class="badge"><span id="cnt">3</span></div>' if i == "b7" else ""
        return f'<div class="be tab {d}" id="{i}" style="{st}" data-r="{r}">{IC[ic]}{txt}{badge}</div>'
    if kind == "brief":
        inner = ('<div class="bar"><i></i><i></i><i></i><b>Launch brief — v7 (final).doc</b></div>'
                 '<div class="bt">Launch brief</div><div class="ln" style="width:85%"></div><div class="ln"></div><div class="ln" style="width:62%"></div>')
        return f'<div class="be win card mid" id="{i}" style="{st}" data-r="{r}">{inner}</div>'
    if kind == "tasks":
        inner = ('<div class="bar"><i></i><i></i><i></i><b>Tasks</b></div><div class="cbox"><span class="c"></span>Update roadmap</div>'
                 '<div class="cbox"><span class="c"></span>Fix onboarding</div>')
        return f'<div class="be win card {d}" id="{i}" style="{st}" data-r="{r}">{inner}</div>'
    if kind == "sticky":
        inner = '<div class="stx">call w/ Sam<br>→ pricing?<br>→ where did we<br>&nbsp;&nbsp;&nbsp;save the deck??</div>'
        return f'<div class="be sticky {d}" id="{i}" style="{st}" data-r="{r}">{inner}</div>'


CSS = r"""
@font-face{font-family:Inter;font-weight:400;src:url(assets/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(assets/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(assets/inter-latin-800-normal.woff2)}
:root{--paper:#F7F6F3;--ink:#191919;--acc:#EB5A3C}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--paper);font-family:Inter,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--paper)}
.L{position:absolute;inset:0}
#bg{position:absolute;left:-200px;top:-200px;width:1480px;height:2320px;
 background:radial-gradient(42% 26% at 50% 47%,#FFFFFF 0%,rgba(255,255,255,0) 75%),radial-gradient(40% 25% at 18% 82%,#EFEDE8 0%,rgba(239,237,232,0) 70%),var(--paper)}
.noise{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
.ic{stroke:var(--ink);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
/* phrases */
.ph{position:absolute;left:0;right:0;top:960px;transform-origin:540px 0}
.ph .in{position:absolute;left:0;right:0;top:0;transform:translateY(-50%)}
.line{display:flex;justify-content:center;align-items:center;gap:22px;font-size:120px;font-weight:600;letter-spacing:-.035em;line-height:1.08}
.w{display:inline-block;will-change:transform,filter}
.slot{position:relative;width:116px;height:116px;flex:none}
.tl{position:absolute;inset:0;border-radius:32px;background:#fff;display:flex;align-items:center;justify-content:center;
 box-shadow:0 0 0 1px rgba(25,25,25,.07),0 3px 8px rgba(25,25,25,.07)}
.tl.note{background:#FBF3D6}
.tl svg{width:70px;height:70px}
.tsh{position:absolute;left:8px;top:40px;width:112px;height:100px;border-radius:40px;background:rgba(25,25,25,.22);filter:blur(26px)}
#p4 .line{font-size:120px}
#glow{position:absolute;left:90px;top:700px;width:900px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.96),rgba(255,255,255,.75) 55%,rgba(255,255,255,0));opacity:0}
/* burst */
.be{position:absolute;will-change:transform,filter,opacity}
.card{background:#fff;border-radius:22px;box-shadow:0 0 0 1px rgba(25,25,25,.06),0 2px 6px rgba(25,25,25,.06),0 30px 60px -18px rgba(25,25,25,.24)}
.win .bar{height:46px;display:flex;align-items:center;gap:9px;padding:0 20px;border-bottom:1px solid rgba(25,25,25,.07)}
.win .bar i{width:12px;height:12px;border-radius:50%;background:#E3E1DC}
.win .bar b{margin-left:12px;font-weight:600;font-size:22px;color:#8A8884;white-space:nowrap}
.ln{height:14px;border-radius:7px;background:#ECEAE5;margin:16px 26px 0}
.bt{padding:22px 26px 0;font-weight:600;font-size:36px}
.tab{height:64px;padding:0 26px;border-radius:32px;background:#fff;display:flex;align-items:center;gap:14px;font-size:24px;font-weight:600;color:#6d6b67;white-space:nowrap;
 box-shadow:0 0 0 1px rgba(25,25,25,.06),0 18px 34px -14px rgba(25,25,25,.3)}
.tab svg{width:28px;height:28px}
.tab.nearT{height:120px;padding:0 48px;font-size:44px;color:#3c3b38}.tab.nearT svg{width:46px;height:46px}
.badge{position:absolute;right:-14px;top:-14px;min-width:42px;height:42px;padding:0 10px;border-radius:21px;background:var(--acc);color:#fff;font-weight:600;font-size:21px;display:flex;align-items:center;justify-content:center}
.cbox{display:flex;align-items:center;gap:16px;padding:14px 26px;font-size:24px;color:#555}
.cbox span.c{width:28px;height:28px;border-radius:8px;border:2px solid #C9C6C0}
.sticky{background:#FBF6E4;border-radius:6px;box-shadow:0 0 0 1px rgba(25,25,25,.05),0 26px 44px -18px rgba(25,25,25,.3)}
.stx{padding:30px 28px;font-size:24px;line-height:1.45;color:#4b473f}
/* clock chip (HUD) */
#clock{position:absolute;left:76px;top:116px;height:84px;padding:0 30px 0 22px;border-radius:42px;background:#fff;display:flex;align-items:center;gap:14px;
 font-size:38px;font-weight:600;letter-spacing:-.02em;box-shadow:0 0 0 1px rgba(25,25,25,.06),0 2px 6px rgba(25,25,25,.06),0 22px 40px -16px rgba(25,25,25,.28);z-index:30}
#clock svg{width:40px;height:40px}
#clock .ic{stroke:currentColor}
#clock .day{color:#8A8884}
.dg{display:inline-block;height:46px;overflow:hidden;vertical-align:middle;position:relative}
.dg .col{display:flex;flex-direction:column}
.dg .col span{height:46px;line-height:46px;display:block;text-align:center}
#clock.red{color:var(--acc)}
/* zoom + lockup */
#flash{position:absolute;left:-300px;top:160px;width:1680px;height:1600px;border-radius:50%;background:radial-gradient(closest-side,#fff,rgba(255,255,255,.85) 45%,rgba(255,255,255,0));opacity:0;z-index:20}
#lock{position:absolute;left:0;right:0;top:960px;height:0;display:flex;justify-content:center;align-items:center;z-index:25}
#lockin{display:flex;align-items:center;gap:30px;transform:translate(-6px,-50%)}
.lt{font-size:116px;font-weight:600;letter-spacing:-.045em;line-height:1;display:block}
#meet{color:rgba(25,25,25,.62)}
#nlogo{flex:none;width:136px;height:136px;border-radius:34px;background:#fff;display:flex;align-items:center;justify-content:center;
 box-shadow:0 0 0 1px rgba(25,25,25,.06),0 3px 8px rgba(25,25,25,.07),0 34px 64px -20px rgba(25,25,25,.34)}
#nlogo img{width:98px;height:98px}
#notion span{display:inline-block}
.pt{position:absolute;border-radius:50%;background:var(--ink)}
"""


def digit_col(cid, seq):
    return f'<span class="dg"><span class="col" id="{cid}">' + "".join(f"<span>{s}</span>" for s in seq) + "</span></span>"


# clock 9:00 -> 11:40 : hour tens [' ','1'], hour ones 9,0,1 ; min tens 0..4 ; min ones 0
clock = ('<div id="clock">' + IC["clock"] + '<span class="day">Mon</span>'
         '<span>' + digit_col("ht", [" ", "1"]) + digit_col("ho", ["9", "0", "1"]) + ':'
         + digit_col("mt", ["0", "1", "2", "3", "4"]) + digit_col("mo", ["0"]) + "</span></div>")

phr = "".join(f'<div class="ph" id="{pid}"><div class="in">{inner}</div></div>' for pid, inner in PH)
burst = "".join(belem(b) for b in B)
lockup = ('<div id="lock"><div id="lockin"><span class="lt" id="meet">Meet</span>'
          '<span id="nlogo"><img src="assets/notion.svg" alt=""></span>'
          '<span class="lt" id="notion">' + "".join(f"<span>{c}</span>" for c in "Notion") + "</span></div></div>")
parts = "".join(f'<div class="pt" id="pt{k}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></div>'
                for k, (x, y, s, o) in enumerate([(230, 760, 8, .10), (860, 820, 12, .07), (300, 1180, 10, .08), (790, 1150, 6, .12), (520, 640, 7, .08)]))

body = (f'<div class="clip L" data-start="0" data-duration="{DUR}" data-track-index="1">'
        '<div id="bg"></div>'
        '<div id="cam" class="L"><div id="zg" class="L"><div id="chaos" class="L">' + burst + '</div>'
        '<div id="glow"></div>' + phr + '</div></div>'
        '<div id="ghosts" class="L"></div>'
        '<div id="flash"></div>' + lockup + parts + clock +
        '<div class="noise"></div></div>')

BJ = json.dumps([[b[0], b[2] + (b[4] or 240) / 2, b[3] + (b[5] or 64) / 2, b[6], b[7]] for b in B])

JS = r"""
window.__timelines=window.__timelines||{};
const DUR=__DUR__, BJ=__BJ__;
const tl=gsap.timeline({paused:true});
const NI={immediateRender:false};
const seen=new Set();
function ft(t,f,to,p){ to=Object.assign({},to); if(seen.has(t)) to.immediateRender=false; seen.add(t); return tl.fromTo(t,f,to,p); }

// ---- camera breath + background drift (never still)
ft('#cam',{scale:1},{scale:1.03,duration:3.95,ease:'sine.inOut',transformOrigin:'540px 960px'},0);
ft('#bg',{x:0,y:0},{x:-60,y:-40,duration:DUR,ease:'none'},0);

// ---- phrase engine: words arrive from below/blur (same direction as the push), exit up with a speed ramp
function arrive(ws,t,from){ from=from||{y:170,blur:18};
  ws.forEach((w,k)=>ft(w,{y:from.y,opacity:0,filter:`blur(${from.blur}px)`},{y:0,opacity:1,filter:'blur(0px)',duration:.58,ease:'expo.out'},t+k*.05)); }
function pushOut(pid,t){ // anticipation (down 10px) then accelerate up
  ft('#'+pid+' .in',{y:0},{y:12,duration:.09,ease:'power1.out'},t-0.12);
  ft('#'+pid+' .in',{y:12,filter:'blur(0px)'},{y:-300,filter:'blur(22px)',duration:.2,ease:'power4.in'},t-0.03);
  ft('#'+pid+' .in',{opacity:1},{opacity:0,duration:.13,ease:'power2.in'},t+0.02); }
function breathe(pid,t0,t1){ ft('#'+pid,{scale:.985},{scale:1.0,duration:t1-t0,ease:'sine.out'},t0); }
function tileIn(pid,t,from){ // tile flies into its slot with overshoot; shadow lags 60 ms
  ft('#'+pid+'t',{x:from[0],y:from[1],rotation:from[2],scale:.62,opacity:0,filter:'blur(10px)'},{x:0,y:0,rotation:0,scale:1,opacity:1,filter:'blur(0px)',duration:.55,ease:'back.out(1.7)'},t);
  ft('#'+pid+'sh',{x:from[0]*1.05,y:from[1]*1.05,opacity:0},{x:0,y:0,opacity:1,duration:.6,ease:'back.out(1.3)'},t+0.06); }
const W=s=>Array.from(document.querySelectorAll(s));

// initial: everything hidden except p0, which is already mid-arrival at frame 0
tl.set(['#p1','#p2','#p3','#p4'].map(s=>s+' .w'),{opacity:0},0);
['p1','p2','p3'].forEach(p=>tl.set(['#'+p+'t','#'+p+'sh'],{opacity:0},0));
ft(W('#p0 .w'),{y:30,opacity:.62,filter:'blur(5px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.5,ease:'expo.out',stagger:.07},0);
breathe('p0',0,.85);
// clock chip
ft('#clock',{opacity:0,y:-24,scale:.86,filter:'blur(8px)'},{opacity:1,y:0,scale:1,filter:'blur(0px)',duration:.6,ease:'back.out(1.6)'},0.12);

// handovers
const H=[0.85,1.55,2.25];
pushOut('p0',H[0]); arrive(W('#p1 .w'),H[0]+0.09); tileIn('p1',H[0]+0.2,[260,-300,28]); breathe('p1',H[0],H[1]);
pushOut('p1',H[1]); arrive(W('#p2 .w'),H[1]+0.09); tileIn('p2',H[1]+0.2,[-280,-260,-24]); breathe('p2',H[1],H[2]);
// tick on the task checkbox
const tick=document.querySelector('#p2t .tick'); const L=tick.getTotalLength(); tick.style.strokeDasharray=L;
ft(tick,{strokeDashoffset:L},{strokeDashoffset:0,duration:.3,ease:'power2.out'},H[1]+0.42);
pushOut('p2',H[2]); arrive(W('#p3 .w'),H[2]+0.09); tileIn('p3',H[2]+0.18,[300,-220,-16]); breathe('p3',H[2],3.0);

// ---- burst at 2.98: chaos explodes outward from the centre; the Notes phrase is pushed back in depth
const TB=2.98;
ft('#p3 .in',{scale:1,opacity:1,filter:'blur(0px)'},{scale:.84,opacity:0,filter:'blur(12px)',duration:.26,ease:'power2.in'},TB);
const order=BJ.map(b=>[b,Math.hypot(b[1]-540,b[2]-960)]).sort((a,b)=>a[1]-b[1]).map(x=>x[0]);
order.forEach((b,k)=>{ const [id,cx,cy,r,d]=b; const near=d.startsWith('near');
  const blur = d==='far'?7:(near?16:(d==='hero'?0:2.5)); const op = d==='far'?.55:1;
  ft('#'+id,{x:(540-cx)*.9,y:(960-cy)*.9,rotation:r*.2,scale:.22,opacity:0,filter:'blur(14px)'},
           {x:0,y:0,rotation:r,scale:1,opacity:op,filter:`blur(${blur}px)`,duration:.72,ease:'expo.out'},TB+k*.022);
  // keep drifting outward (never still), parallax by depth
  const f = d==='far'?.03:(near?.12:.06);
  ft('#'+id,{x:0,y:0},{x:(cx-540)*f,y:(cy-960)*f,duration:.95,ease:'none'},TB+k*.022+.72);
});
// badge odometer 3 -> 12 -> 27
const cnt=document.getElementById('cnt'), CN={v:0}, SEQ=[3,5,8,12,15,19,23,27];
ft(CN,{v:0},{v:SEQ.length-1,duration:.55,ease:'power2.in',onUpdate:()=>{cnt.textContent=SEQ[Math.round(CN.v)];}},TB+0.12);
ft('#b7 .badge',{scale:.6},{scale:1,duration:.4,ease:'back.out(2.2)'},TB+0.12);
ft('#b7 .badge',{scale:1},{scale:1.18,duration:.12,ease:'power2.out',yoyo:true,repeat:1},TB+0.62);

// ---- clock rolls 9:00 -> 11:40 and turns red; then "Still searching." alone on a soft glow
const TC=3.12, ROW=46;
ft('#ho',{y:0},{y:-2*ROW,duration:.5,ease:'power3.inOut'},TC);
ft('#ht',{y:0},{y:-ROW,duration:.42,ease:'power3.inOut'},TC+0.06);
ft('#mt',{y:0},{y:-4*ROW,duration:.5,ease:'power3.inOut'},TC+0.04);
tl.call(()=>{},null,TC);
ft('#clock',{color:'#191919'},{color:'#EB5A3C',duration:.2,ease:'none'},TC+0.3);
ft('#clock',{scale:1},{scale:1.08,duration:.14,ease:'power2.out',yoyo:true,repeat:1},TC+0.32);
const T4=3.30;
ft('#chaos',{filter:'blur(0px)'},{filter:'blur(5px)',duration:.4,ease:'power2.out'},T4-0.05);
ft('#glow',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:'expo.out'},T4-0.05);
arrive(W('#p4 .w'),T4,{y:60,blur:14}); breathe('p4',T4,3.95);

// ---- zoom-through (speed ramp): anticipation pull-back, hard accelerate into the centre, bloom, logo arrives growing toward camera
const TZ=3.98;
ft('#zg',{scale:1},{scale:.972,duration:.1,ease:'power1.out',transformOrigin:'540px 960px'},TZ-0.1);
ft('#zg',{scale:.972,filter:'blur(0px)',opacity:1},{scale:5.2,filter:'blur(26px)',opacity:0,duration:.26,ease:'power4.in',transformOrigin:'540px 960px'},TZ);
ft('#flash',{opacity:0,scale:.6},{opacity:.95,scale:1,duration:.16,ease:'power2.in'},TZ+0.08);
ft('#flash',{opacity:.95},{opacity:0,duration:.45,ease:'power2.out'},TZ+0.24);
ft('#clock',{opacity:1},{opacity:.55,duration:.3,ease:'power1.out'},TZ+0.1);
// lockup
const TL=TZ+0.12;
ft('#nlogo',{scale:.16,opacity:0,filter:'blur(10px)',rotation:-10},{scale:1,opacity:1,filter:'blur(0px)',rotation:-2,duration:.62,ease:'expo.out'},TL);
ft('#meet',{x:70,opacity:0,filter:'blur(14px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.55,ease:'expo.out'},TL+0.2);
ft(W('#notion span'),{x:-60,opacity:0,filter:'blur(12px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.5,ease:'expo.out',stagger:.03},TL+0.26);
ft('#lockin',{scale:.985},{scale:1.012,duration:DUR-TL-0.2,ease:'sine.inOut'},TL+0.2);
tl.set('#lock',{opacity:1},0);
ft(W('.pt'),{opacity:0,y:20},{opacity:(i)=>[.10,.07,.08,.12,.08][i],y:-30,duration:DUR-TL,ease:'none'},TL);
tl.set(['#nlogo','#meet','#notion span'],{opacity:0},0);

// ghost copies for a real zoom blur: snapshot the scene AS IT IS at TZ, stack lagged scaled copies
tl.seek(TZ-0.005);
const gh=document.getElementById('ghosts'), src=document.getElementById('zg');
for(let k=1;k<=6;k++){ const c=src.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(e=>e.removeAttribute('id')); gh.appendChild(c);
  ft(c,{scale:.972,opacity:0,filter:'blur(0px)'},{scale:5.2-k*.55,opacity:.16,filter:`blur(${10+k*3}px)`,duration:.24,ease:'power4.in',transformOrigin:'540px 960px'},TZ+k*.012);
  ft(c,{opacity:.16},{opacity:0,duration:.12,ease:'power1.in'},TZ+0.22+k*.01); }
tl.seek(0);
// pad timeline to full duration
tl.to({},{duration:0.001},DUR-0.001);
window.__timelines['main']=tl; tl.seek(0);
"""

JS = JS.replace("__DUR__", str(DUR)).replace("__BJ__", BJ)
doc = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
       f'<style>{CSS}</style></head><body>\n'
       f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">\n'
       + body + f'\n</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(doc)
print("ok", len(doc))
