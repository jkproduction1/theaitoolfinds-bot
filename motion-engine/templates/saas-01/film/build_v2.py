"""Notion spec ad v2 (Motion Engine saas-01). VO = ElevenLabs "Sarah" (Jan), SFX = Jan-approved ElevenLabs set only.
python3 build_v2.py [--intro]   -> film/v2/index.html (+ v2/sound/plan.json, v2/assets/vo.mp3)
--intro builds only the first INTRO_DUR seconds (beats 1–2) so Jan can see them before the full render.
Beat 1: one line, word slots swap Docs/Tasks/Notes + here/there/somewhere else, icon tile flips in place, windows build in depth.
Beat 2: windows rush together on arcs into ONE card -> container transform into the Notion logo tile -> "Meet [logo] Notion".
Rules: motion-engine/styles/principles.md (no zoom-through, shared axis/container transform, silky landings, no silence).
Logo assets/notion.svg used unchanged (Jan-supplied)."""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
V2 = HERE / "v2"
A = V2 / "assets"
INTRO = "--intro" in sys.argv
INTRO_DUR = 6.0
for f in ["gsap.min.js", "inter-latin-400-normal.woff2", "inter-latin-600-normal.woff2", "inter-latin-800-normal.woff2", "notion.svg"]:
    shutil.copy(HERE / "assets" / f, A / f)
for f in ["hyperframes.json", "meta.json", "package.json"]:
    shutil.copy(HERE / f, V2 / f)

# ---------------------------------------------------------------- VO: add breathing gaps between sentences
LEAD = 0.30
GAPS = {6: 0.50, 8: 0.60, 12: 0.50, 17: 1.30}          # gap AFTER word index (seconds)
vw = json.loads((A / "vo_raw.json").read_text())
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(float)


def quiet_cut(i):
    lo, hi = vw[i]["end"] + 0.02, min(vw[i]["end"] + 0.35, vw[i + 1]["start"] - 0.02)
    best, bt, t = 1e18, (lo + hi) / 2, lo
    while t < hi:
        k = int(t * 44100); e = float((a[k:k + 441] ** 2).mean())
        if e < best: best, bt = e, t + 0.005
        t += 0.005
    return round(bt, 3)


cuts = [quiet_cut(i) for i in sorted(GAPS)]
filt, parts, prev = [f"anullsrc=r=44100:cl=mono,atrim=duration={LEAD}[l0]"], ["[l0]"], 0.0
for k, (i, c) in enumerate(zip(sorted(GAPS), cuts)):
    filt.append(f"[0:a]atrim={prev}:{c},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.01,"
                f"afade=t=out:st={max(0, c - prev - 0.03):.3f}:d=0.03[a{k}];anullsrc=r=44100:cl=mono,atrim=duration={GAPS[i]}[z{k}]")
    parts += [f"[a{k}]", f"[z{k}]"]; prev = c
filt.append(f"[0:a]atrim=start={prev},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.01[al]"); parts.append("[al]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A / "vo_raw.mp3"), "-filter_complex", ";".join(filt) + ";" + "".join(parts) +
                f"concat=n={len(parts)}:v=0:a=1[o]", "-map", "[o]", "-ar", "44100", str(A / "vo.mp3")], check=True)
W = []
shift = LEAD
for j, w in enumerate(vw):
    W.append({"w": w["word"], "s": round(w["start"] + shift, 3), "e": round(w["end"] + shift, 3)})
    if j in GAPS: shift += GAPS[j]
S = [w["s"] for w in W]
DUR_FULL = round(W[-1]["e"] + 1.9, 2)
DUR = INTRO_DUR if INTRO else DUR_FULL

# ---------------------------------------------------------------- times (picture + sound share these)
T = dict(
    docs=S[0], here=S[1], tasks=S[2], there=S[3], notes=S[4], somewhere=S[5], els=S[6],
    meet=S[7], notion=S[8],
)
T["exit"] = round(W[6]["e"] - 0.02, 3)           # line leaves (shared axis up) right after "else"
T["rush"] = round(T["exit"] + 0.06, 3)           # windows rush together
T["merge"] = round(T["meet"] + 0.05, 3)          # card -> logo tile (container transform)
T["dur"] = DUR

# ---------------------------------------------------------------- windows behind the line (depth field)
# id, kind, x, y (centre, px), z0 -> z1 (depth px), rotY, rotX, label, t_in
WIN = [
    ("w0", "card", 250, 420, -1100, -300, 18, -8, "Launch brief — v7 (final).doc", 0.0),
    ("w1", "tab", 820, 560, -1200, -320, -20, 6, "Meeting notes", 0.05),
    ("w2", "list", 840, 1460, -1000, -220, -16, -10, "Tasks", 0.18),
    ("w3", "sticky", 210, 1420, -900, -180, 20, 8, "where's the deck??", 0.3),
    ("w4", "tab", 300, 250, -1300, -380, 12, 10, "Q3 planning", 0.42),
    ("w5", "card", 900, 300, -1200, -260, -24, -6, "Roadmap (old)", 0.55),
    ("w6", "tabD", 180, 760, -1000, -150, 26, 4, "Notes v3", 0.68),
    ("w7", "card", 870, 1100, -1100, -180, -22, 8, "Wiki — draft", 0.8),
    ("w8", "tab", 540, 1650, -1300, -300, 4, -14, "Sprint 14", 0.92),
    ("w9", "list", 140, 1080, -1000, -90, 28, -4, "To-do", 1.05),
    ("w10", "tabD", 860, 820, -900, -70, -26, 6, "Slack export", 1.18),
    ("w11", "sticky", 820, 1750, -800, -50, -18, -10, "ask Sam re pricing", 1.3),
    ("w12", "card", 220, 1800, -760, -10, 22, -12, "Docs / final / final2", 1.45),
    ("w13", "tab", 760, 170, -760, 0, -14, 14, "Where's the brief?", 1.6),
    ("w14", "card", 130, 380, -600, 60, 30, 6, "Notes", 1.8),
    ("w15", "list", 980, 1420, -600, 80, -30, -6, "Launch checklist", 2.0),
    ("f0", "cardF", -40, 1250, -300, 330, 26, -6, "Docs — copy", 1.2),
    ("f1", "cardF", 1120, 620, -300, 360, -28, 8, "Tasks (2)", 2.0),
    ("f2", "cardF", 980, 1880, -300, 300, -18, -12, "Notes", 2.8),
]

IC = {
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "task": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    "note": '<path d="M5 4h14v11l-5 5H5z"/><path d="M14 20v-5h5M9 9h6"/>',
}


def win_html(wi):
    i, kind, x, y, z0, z1, ry, rx, lab, tin = wi
    if kind in ("card", "cardF"):
        cls = "wn card fg" if kind == "cardF" else "wn card"
        inner = (f'<div class="bar"><i></i><i></i><i></i><b>{lab}</b></div><div class="ln" style="width:82%"></div>'
                 '<div class="ln"></div><div class="ln" style="width:58%"></div>')
        return f'<div class="{cls}" id="{i}" style="width:460px;height:300px">{inner}</div>'
    if kind == "list":
        rows = "".join(f'<div class="cb"><span></span><em style="width:{w}%"></em></div>' for w in (70, 55, 80))
        return f'<div class="wn card" id="{i}" style="width:380px;height:290px"><div class="bar"><i></i><i></i><i></i><b>{lab}</b></div>{rows}</div>'
    if kind == "sticky":
        return f'<div class="wn sticky" id="{i}" style="width:300px;height:280px"><div class="stx">{lab}</div></div>'
    dark = " dark" if kind == "tabD" else ""
    return f'<div class="wn tab{dark}" id="{i}"><svg viewBox="0 0 24 24" class="ic">{IC["doc"]}</svg>{lab}</div>'


CSS = r"""
@font-face{font-family:Inter;font-weight:400;src:url(assets/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(assets/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(assets/inter-latin-800-normal.woff2)}
:root{--paper:#F7F6F3;--ink:#191919;--acc:#EB5A3C}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--paper);font-family:Inter,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--paper)}
.L{position:absolute;inset:0}
#bg{position:absolute;left:-240px;top:-240px;width:1560px;height:2400px;
 background:radial-gradient(40% 24% at 50% 48%,#FFFFFF 0%,rgba(255,255,255,0) 78%),radial-gradient(38% 22% at 15% 85%,#EEEBE5 0%,rgba(238,235,229,0) 70%),radial-gradient(34% 20% at 88% 12%,#EFEDE8 0%,rgba(239,237,232,0) 70%),var(--paper)}
.noise{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
#world{position:absolute;inset:0;perspective:1500px;perspective-origin:540px 960px}
.wn{position:absolute;left:0;top:0;will-change:transform,filter,opacity;backface-visibility:hidden}
.card{background:#fff;border-radius:26px;box-shadow:0 0 0 1px rgba(25,25,25,.10),0 4px 10px rgba(25,25,25,.14),0 46px 90px -24px rgba(25,25,25,.62)}
.fg{filter:blur(11px)}
.bar{height:56px;display:flex;align-items:center;gap:9px;padding:0 22px;border-bottom:1px solid rgba(25,25,25,.07)}
.bar i{width:13px;height:13px;border-radius:50%;background:#DCD9D3}
.bar b{margin-left:12px;font-weight:600;font-size:28px;color:#3d3b38;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ln{height:16px;border-radius:8px;background:#D9D5CD;margin:22px 28px 0}
.cb{display:flex;align-items:center;gap:16px;padding:20px 26px 0}
.cb span{width:30px;height:30px;border-radius:8px;border:2px solid #C9C6BF;flex:none}
.cb em{display:block;height:14px;border-radius:7px;background:#E7E4DE}
.sticky{background:#F8EDC4;border-radius:8px;box-shadow:0 0 0 1px rgba(25,25,25,.05),0 34px 60px -20px rgba(25,25,25,.40)}
.stx{padding:34px 30px;font-size:34px;line-height:1.35;color:#3f3b33;font-weight:500}
.tab{height:84px;padding:0 34px;border-radius:42px;background:#fff;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:600;color:#55534f;white-space:nowrap;
 box-shadow:0 0 0 1px rgba(25,25,25,.08),0 26px 46px -16px rgba(25,25,25,.40)}
.tab.dark{background:#191919;color:#F7F6F3}.tab .ic{width:34px;height:34px}
.ic{stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
/* the line */
#halo{position:absolute;left:-20px;top:440px;width:1120px;height:1000px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(247,246,243,.96),rgba(247,246,243,.80) 52%,rgba(247,246,243,0));z-index:5}
#line{position:absolute;left:0;right:0;top:960px;z-index:6}
.row{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:40px;height:220px}
#r1{top:-300px}#r2{top:-70px}#r3{top:130px}
.slot{position:relative;height:220px;overflow:visible}
.wd{position:absolute;left:0;top:0;height:220px;line-height:220px;font-size:206px;font-weight:600;letter-spacing:-.045em;white-space:nowrap;will-change:transform,filter,opacity}
#r2 .wd,#r3 .wd{font-size:164px;color:#191919}
.tilew{position:relative;width:214px;height:214px;flex:none;perspective:700px}
.tsh{position:absolute;left:16px;top:74px;width:182px;height:164px;border-radius:66px;background:rgba(25,25,25,.22);filter:blur(32px)}
.tile{position:absolute;inset:0;border-radius:56px;background:#fff;box-shadow:0 0 0 1.5px rgba(25,25,25,.07),0 4px 10px rgba(25,25,25,.07)}
.tic{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;backface-visibility:hidden}
.tic svg{width:124px;height:124px}
/* merge + lockup */
#merge{position:absolute;left:0;top:0;background:#fff;border-radius:40px;opacity:0;z-index:8;
 box-shadow:0 0 0 1px rgba(25,25,25,.06),0 3px 8px rgba(25,25,25,.07),0 34px 64px -20px rgba(25,25,25,.34)}
#merge{overflow:hidden}#sweep{position:absolute;top:-20%;left:0;width:45%;height:140%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.95) 50%,rgba(255,255,255,0));transform:translateX(-160%) rotate(12deg);z-index:2}
.chip{position:absolute;border-radius:12px;background:#fff;box-shadow:0 0 0 1px rgba(25,25,25,.08),0 18px 30px -12px rgba(25,25,25,.45);opacity:0;z-index:7}
#merge img{position:absolute;left:50%;top:50%;width:70%;height:70%;transform:translate(-50%,-50%);opacity:0}
#lock{position:absolute;left:0;right:0;top:960px;height:0;display:flex;justify-content:center;align-items:center;z-index:9}
#lockin{display:flex;align-items:center;gap:26px;transform:translateY(-50%)}
.lt{font-size:116px;font-weight:600;letter-spacing:-.045em;line-height:1;display:block}
#meet{color:rgba(25,25,25,.62)}
#tph{width:146px;height:146px;flex:none}
#notion span{display:inline-block}
"""

# ---------------------------------------------------------------- markup
field = "".join(win_html(wi) for wi in WIN)
icon = lambda k: f'<svg viewBox="0 0 24 24" class="ic">{IC[k]}</svg>'
line = ('<div id="line">'
        '<div class="row" id="r1"><span class="slot" id="s1"><span class="wd" id="n0">Docs</span><span class="wd" id="n1">Tasks</span><span class="wd" id="n2">Notes</span></span>'
        '<span class="tilew" id="tw"><span class="tsh" id="tsh"></span><span class="tile" id="tile">'
        f'<span class="tic" id="i0">{icon("doc")}</span><span class="tic" id="i1">{icon("task")}</span><span class="tic" id="i2">{icon("note")}</span></span></span></div>'
        '<div class="row" id="r2"><span class="slot" id="s2"><span class="wd" id="a0">here.</span><span class="wd" id="a1">there.</span><span class="wd" id="a2">somewhere</span></span></div>'
        '<div class="row" id="r3"><span class="slot" id="s3"><span class="wd" id="a3">else.</span></span></div>'
        '</div>')
lock = ('<div id="lock"><div id="lockin"><span class="lt" id="meet">Meet</span><span id="tph"></span>'
        '<span class="lt" id="notion">' + "".join(f"<span>{c}</span>" for c in "Notion") + '</span></div></div>'
        '<div id="merge"><img src="assets/notion.svg" alt=""><div id="sweep"></div></div>' + ''.join(f'<div class="chip" id="c{k}"></div>' for k in range(7)))
body = (f'<div class="clip L" data-start="0" data-duration="{DUR}" data-track-index="1">'
        '<div id="bg"></div><div id="cam" class="L"><div id="world">' + field + '</div>'
        '<div id="halo"></div>' + line + lock + '</div><div class="noise"></div></div>')

JS = r"""
window.__timelines=window.__timelines||{};
const T=__T__, WIN=__WIN__, DUR=T.dur;
const tl=gsap.timeline({paused:true});
const $=s=>document.querySelector(s);
function bez(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 const X=t=>((ax*t+bx)*t+cx)*t,Y=t=>((ay*t+by)*t+cy)*t,dX=t=>(3*ax*t+2*bx)*t+cx;
 return p=>{if(p<=0)return 0;if(p>=1)return 1;let t=p;for(let i=0;i<8;i++){const d=dX(t);if(Math.abs(d)<1e-6)break;t-=(X(t)-p)/d;t=Math.min(1,Math.max(0,t));}return Y(t);};}
const LAND=bez(0.16,1,0.3,1), GLIDE=bez(0.42,0,0.12,1), OUT=bez(0.5,0,0.9,0.4), ARCX=bez(0.55,0,0.25,1), ARCY=bez(0.3,0,0.15,1);
const set=(t,v,p)=>tl.set(t,v,p);
const dop=z=>Math.max(.8,Math.min(1,1-(-z-200)/3000));
function ft(t,f,to,p){to=Object.assign({immediateRender:false},to);return tl.fromTo(t,f,to,p);}

// ---- camera breath + background drift (never still)
ft('#cam',{scale:1},{scale:1.05,duration:T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},0);
ft('#cam',{scale:1.05},{scale:0.99,duration:T.notion-T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},T.rush);
ft('#cam',{scale:0.99},{scale:1.05,duration:Math.max(.5,DUR-T.notion),ease:'sine.out',transformOrigin:'540px 960px'},T.notion);
ft('#bg',{x:0,y:0},{x:-70,y:-60,duration:DUR,ease:'none'},0);

// ---- depth field: each window travels toward camera, slow 3D drift, depth blur; pressure builds
WIN.forEach((w,k)=>{const [id,kind,x,y,z0,z1,ry,rx,lab,tin]=w; const el=document.getElementById(id);
  const bw=el.offsetWidth,bh=el.offsetHeight; const px=x-bw/2, py=y-bh/2;
  const life=T.rush-tin;
  set(el,{x:px,y:py,z:z0,rotationY:ry,rotationX:rx,opacity:0},0);
  // fade in from fog
  ft(el,{opacity:0},{opacity:dop(z0),duration:.9,ease:'power1.out'},tin);
  ft(el,{opacity:dop(z0)},{opacity:dop(z1),duration:life,ease:'none'},tin+.9);
  // travel toward camera (accelerating pressure), drift outward + rotate a bit
  const dx=(x-540)*0.10, dy=(y-960)*0.08;
  ft(el,{z:z0,x:px,y:py,rotationY:ry,rotationX:rx},
        {z:z1,x:px+dx,y:py+dy,rotationY:ry*0.7,rotationX:rx*0.7,duration:life,ease:'power1.in'},tin);
  // RUSH: arc into the logo tile position (container transform target), staggered by distance
});

// ---- the line: word slots (shared axis, vertical)
const NW=['#n0','#n1','#n2'], AW=['#a0','#a1','#a2'];
function wsize(sel){const e=$(sel);return e.offsetWidth;}
const nwid=NW.map(wsize), awid=AW.map(wsize);
set('#s1',{width:nwid[0]},0); set('#s2',{width:awid[0]},0); set('#s3',{width:wsize('#a3')},0);
[...NW,...AW,'#a3'].forEach(s=>set(s,{opacity:0},0));
function wordIn(sel,t,first){ft(sel,{y:first?70:130,opacity:0,filter:'blur(18px)'},{y:0,opacity:1,filter:'blur(0px)',duration:.78,ease:LAND},t);}
function wordOut(sel,t){ft(sel,{y:0,opacity:1,filter:'blur(0px)'},{y:-190,opacity:0,filter:'blur(18px)',duration:.28,ease:OUT},t);}
// first: Docs + tile arrive from depth together (frame 0 already moving)
wordIn('#n0',0.0,true);
ft('#tw',{z:-400,y:60,opacity:0,filter:'blur(14px)'},{z:0,y:0,opacity:1,filter:'blur(0px)',duration:.95,ease:LAND},0.05);
ft('#tsh',{opacity:0},{opacity:1,duration:.9,ease:LAND},0.15);
set('#i1',{rotationX:-90,opacity:0},0); set('#i2',{rotationX:-90,opacity:0},0);
wordIn('#a0',T.here-0.12);
// swaps on the spoken word (old leaves up, new rises from below, slot width reflows, tile flips)
function swapNoun(k,t){ wordOut(NW[k-1],t-0.24); wordIn(NW[k],t+0.02);
  ft('#s1',{width:nwid[k-1]},{width:nwid[k],duration:.6,ease:LAND},t-0.1);
  ft('#i'+(k-1),{rotationX:0,opacity:1},{rotationX:90,opacity:0,duration:.28,ease:'power2.in'},t-0.12);
  ft('#i'+k,{rotationX:-90,opacity:0},{rotationX:0,opacity:1,duration:.55,ease:LAND},t+0.1);
  ft('#tile',{y:0,scale:1},{y:-14,scale:1.02,duration:.16,ease:'power2.out'},t-0.12);
  ft('#tile',{y:-14,scale:1.02},{y:0,scale:1,duration:.55,ease:LAND},t+0.04);
}
function swapAdv(k,t){ wordOut(AW[k-1],t-0.24); wordIn(AW[k],t+0.02);
  ft('#s2',{width:awid[k-1]},{width:awid[k],duration:.6,ease:LAND},t-0.1); }
swapNoun(1,T.tasks); swapAdv(1,T.there);
swapNoun(2,T.notes); ft('#tile',{backgroundColor:'#FFFFFF'},{backgroundColor:'#FBF3D6',duration:.5,ease:LAND},T.notes);
swapAdv(2,T.somewhere); wordIn('#a3',T.els-0.08);
// line leaves on the shared axis (up) + blur, as the windows rush in
ft('#line',{y:0,opacity:1,filter:'blur(0px)'},{y:-160,opacity:0,filter:'blur(18px)',duration:.5,ease:OUT},T.exit);
ft('#halo',{opacity:1},{opacity:0,duration:.6,ease:'power1.in'},T.exit);

// ---- RUSH -> ONE card -> logo tile (container transform), "Meet [logo] Notion"
const ph=$('#tph').getBoundingClientRect(); const TX=ph.left+ph.width/2, TY=ph.top+ph.height/2;
set('#lockin',{opacity:1},0); set('#meet',{opacity:0},0); document.querySelectorAll('#notion span').forEach(s=>set(s,{opacity:0},0));
const order=WIN.map(w=>[w,Math.hypot(w[2]-540,w[3]-960)]).sort((a,b)=>a[1]-b[1]);
order.forEach(([w,d],k)=>{const [id,kind,x,y,z0,z1,ry,rx]=w; const el=document.getElementById(id); const bw=el.offsetWidth,bh=el.offsetHeight;
  const t0=T.rush+k*0.018;
  const sx=x-bw/2+(x-540)*0.10, sy=y-bh/2+(y-960)*0.08;
  ft(el,{x:sx},{x:TX-bw/2,duration:.62,ease:ARCX},t0);
  ft(el,{y:sy},{y:TY-bh/2,duration:.62,ease:ARCY},t0);
  ft(el,{z:z1,rotationY:ry*0.7,rotationX:rx*0.7,scale:1},{z:0,rotationY:0,rotationX:0,scale:.32,duration:.62,ease:ARCX},t0);
  ft(el,{opacity:dop(z1)},{opacity:0,duration:.16,ease:'power1.in'},t0+.5);
});
// the merged card grows where everything lands, then tightens into the logo tile
const M=$('#merge');
set(M,{left:TX-170,top:TY-150,width:340,height:300,borderRadius:34,opacity:0,scale:.6},0);
ft(M,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.32,ease:LAND},T.rush+0.36);
ft(M,{left:TX-170,top:TY-150,width:340,height:300,borderRadius:34},{left:TX-73,top:TY-73,width:146,height:146,borderRadius:38,duration:.55,ease:LAND},T.merge-0.08);
ft('#merge img',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:LAND},T.merge);
ft('#meet',{x:-50,opacity:0,filter:'blur(14px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.75,ease:LAND},T.meet-0.1);
document.querySelectorAll('#notion span').forEach((s,i)=>ft(s,{x:34,opacity:0,filter:'blur(12px)'},{x:0,opacity:1,filter:'blur(0px)',duration:.7,ease:LAND},T.notion-0.06+i*0.045));
// end energy: light sweep across the tile, drifting chips with parallax
ft('#sweep',{xPercent:-160},{xPercent:260,duration:.9,ease:'power2.inOut'},T.notion+0.35);
const CH=[[150,520,46,.6],[930,600,34,.9],[210,1380,40,.75],[880,1320,56,.5],[520,330,28,1],[640,1600,36,.8],[90,960,30,1.1]];
CH.forEach(([x,y,s,sp],k)=>{ft('#c'+k,{x:x,y:y,width:s,height:s,opacity:0,scale:.6},{opacity:.85,scale:1,duration:.6,ease:LAND},T.merge+0.1+k*0.05);
  ft('#c'+k,{x:x,y:y,rotation:0},{x:x+(x-540)*0.12*sp,y:y-60*sp,rotation:(k%2?8:-8)*sp,duration:Math.max(.5,DUR-T.merge),ease:'none'},T.merge+0.1);});
// breathe
ft('#lockin',{scale:1},{scale:1.03,duration:Math.max(.5,DUR-T.notion),ease:'sine.inOut'},T.notion);
ft(M,{y:0},{y:-6,duration:Math.max(.5,DUR-T.notion),ease:'sine.inOut'},T.notion+0.2);

tl.to({},{duration:0.001},DUR-0.001);
window.__timelines['main']=tl; tl.seek(0);
"""
JS = JS.replace("__T__", json.dumps(T)).replace("__WIN__", json.dumps(WIN))
doc = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
       f'<style>{CSS}</style></head><body>\n'
       f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">\n'
       + body + f'\n</div><script>{JS}</script></body></html>')
(V2 / "index.html").write_text(doc)

# ---------------------------------------------------------------- SOUND PLAN (approved samples only)
# [t, sample, gain_dB, semitones, pan]
E = []
def ev(t, s, g, st=0.0, pan=0.0):
    if t < DUR: E.append([round(t, 3), s, g, st, pan])
ev(0.0, "whoosh_soft_a", -14, -3, 0)                         # first arrival from depth
ev(0.05, "pop_soft_1", -16, -2, 0)                            # tile lands
ev(T["here"] - 0.1, "word_flick", -17, 0, 0.1)
for k, (t, st) in enumerate([(T["tasks"], 2), (T["notes"], -1)]):
    ev(t - 0.14, "word_flick", -15, st, -0.1)
    ev(t + 0.1, "pop_soft_2" if k == 0 else "pop_soft_1", -15, st, 0)   # icon flip
for t, st in [(T["there"], 1), (T["somewhere"], -2), (T["els"], 0)]:
    ev(t - 0.12, "word_flick", -17, st, 0.12)
for w in WIN:                                                  # windows surfacing from the fog: very soft, varied
    if w[0] in ("w2", "w6", "w9", "w11", "w13", "w15"):
        ev(w[9] + 0.15, "pop_soft_2", -28, -5 + (int(w[0][1:]) % 5), (w[2] - 540) / 700)
ev(2.6, "whoosh_soft_a", -24, -6, -0.4)                        # pressure
ev(3.4, "whoosh_soft_a", -22, -5, 0.4)
ev(T["rush"] - 0.05, "whoosh_soft_a", -11, -1, 0)             # the rush together
ev(T["rush"] + 0.42, "snap_soft", -13, 0, 0)                  # pieces lock into one card
ev(T["rush"] + 0.52, "snap_soft", -18, 3, 0.2)
ev(T["merge"] + 0.02, "click_soft", -14, -2, 0)               # container transform -> logo tile
ev(T["merge"] + 0.1, "pop_soft_1", -12, 0, 0)
ev(T["meet"] - 0.08, "word_flick", -19, -3, -0.15)
ev(T["notion"] - 0.04, "word_flick", -19, 2, 0.15)
E.sort()
_bt = json.loads((HERE.parents[3] / "video/public/music/beats.json").read_text())["t2"]["beats"]
MUSIC_START = round(min([x for x in _bt if 81 < x < 92], key=lambda x: abs((x - T["meet"]) - 81.1)) - T["meet"], 3)  # a beat lands on "Meet"
plan = {"dur": DUR, "music_start": MUSIC_START, "music": "t2", "vo": "vo.mp3", "T": T, "words": W, "events": E,
        "sfx_dir": str(V2 / "sfx"), "beats": json.loads((HERE.parents[3] / "video/public/music/beats.json").read_text())["t2"]["beats"]}
(V2 / "sound").mkdir(exist_ok=True)
(V2 / "sound" / "plan.json").write_text(json.dumps(plan, indent=0))
print("ok DUR", DUR, "full", DUR_FULL, "events", len(E), "T", T)
