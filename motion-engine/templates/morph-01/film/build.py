"""Airbnb · Morph · App #1 — film (unofficial spec ad). Look = approved stills v5b + end card v5e (frames/build_stills_v5.py).
python3 build.py [--intro]   -> index.html (+ assets/vo.mp3, sound/plan.json)
VO: Sarah (ElevenLabs), "Search in your own words. Find a place people love. Reserve. You're going."
Facts (news.airbnb.com 2026 fall update / 2023 winter release): search in your own words; Guest Favorites. Listing rows = fictional UI.
Logo: Jan-supplied airbnb_logo.png; end card uses airbnb_symbol.png = exact pixel crop of the Belo (unchanged).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
A = HERE / "assets"
INTRO = "--intro" in sys.argv
INTRO_DUR = 5.0
C = "#FF5A5F"
BG = "#0B0A0C"

# ------------------------------------------------------------ VO: lead + breathing gaps for the visual beats
LEAD = 0.30
GAPS = {4: 1.20, 9: 0.45, 10: 0.70}          # after "words" (typing + match cut), after "love", after "Reserve" (streak)
vw = json.loads((A / "vo_raw.json").read_text())
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout
au = np.frombuffer(raw, np.int16).astype(float)


def quiet_cut(i):
    lo, hi = vw[i]["end"] + 0.01, min(vw[i]["end"] + 0.3, vw[i + 1]["start"] - 0.01)
    best, bt, t = 1e18, (lo + hi) / 2, lo
    while t < hi:
        k = int(t * 44100); e = float((au[k:k + 441] ** 2).mean())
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
W, shift = [], LEAD
for j, w in enumerate(vw):
    W.append({"w": w["word"], "s": round(w["start"] + shift, 3), "e": round(w["end"] + shift, 3)})
    if j in GAPS: shift += GAPS[j]
S = {w["w"].lower().strip(".,"): w["s"] for w in W}
DUR = INTRO_DUR if INTRO else round(W[-1]["e"] + 1.75, 2)

# ------------------------------------------------------------ beat times (anchored to words)
Q = "cabin by a lake, 4 friends, June"
T = {}
T["rise"] = 0.0                                   # pill rises from the glow (mostly landed by ~0.45)
T["tap"] = 0.40                                   # tap as soon as it's there
T["type0"] = 0.50                                 # typing starts early in the wide shot (Jan)
T["cutIn"] = round(S["words"] + 0.13, 3)          # match cut during "words": "cabin by a lake, 4" already typed
T["type1"] = round(T["cutIn"] + 0.92, 3)          # close-up continues ", 4 friends, June"
T["cutOut"] = round(T["type1"] + 0.14, 3)
T["morph"] = round(S["find"] - 0.54, 3)           # pill -> panel: the main move LANDS on "Find"
T["rows"] = round(T["morph"] + 0.30, 3)           # rows already arriving inside the morph (never an empty box)
T["love"] = round(S["love"] - 0.02, 3)            # Lakeside lights up on "love"
T["toBtn"] = round(S["reserve"] - 0.48, 3)        # panel -> Reserve button (container transform) lands on "Reserve"
T["press"] = round(S["reserve"] + 0.16, 3)        # press (anticipation) + glow surge
T["launch"] = round(T["press"] + 0.16, 3)         # light streak launches up-right
T["enter"] = round(S["you're"] - 0.55, 3)         # streak re-enters from the left, writes the line
T["you"] = S["you're"]; T["going"] = S["going"]
T["curl"] = round(W[-1]["e"] + 0.12, 3)           # streak curls into the centre and condenses
T["tile"] = round(T["curl"] + 0.30, 3)            # liquid-glass tile emerges with the Belo
T["sweep"] = round(T["tile"] + 0.62, 3)
T["disc"] = round(T["tile"] + 0.5, 3)
rng = np.random.default_rng(7)
d = rng.uniform(0.7, 1.35, len(Q)); d[[i for i, ch in enumerate(Q) if ch == " "]] *= 1.5
k18 = len("cabin by a lake, 4")                   # chars typed before the cut, rest in the close-up
d1, d2 = d[:k18], d[k18:]
c1 = T["type0"] + np.cumsum(d1 / d1.sum() * (T["cutIn"] - 0.06 - T["type0"]))
c2 = T["cutIn"] + 0.08 + np.cumsum(d2 / d2.sum() * (T["type1"] - T["cutIn"] - 0.08))
CHAR_T = [round(float(x), 3) for x in np.concatenate([c1, c2])]

# ------------------------------------------------------------ sound plan (approved samples only)
EV = [[0.02, "whoosh_soft_a", -12, -2, 0.0],
      [T["tap"], "click_soft", -8, 0, 0.1],
      [T["type0"], "typing_soft", 2, 0, 0.0, round(T["type1"] - T["type0"] + 0.05, 2)],
      [T["cutIn"] - 0.12, "whoosh_soft_a", -12, 3, 0.15],
      [T["cutOut"] - 0.05, "whoosh_soft_a", -13, -3, -0.15],
      [T["morph"] + 0.1, "whoosh_soft_a", -16, 1, 0.0],
      [S["find"] - 0.02, "snap_soft", -11, -2, 0.0]]
for i in range(3):
    EV.append([T["rows"] + i * 0.09, ["pop_soft_1", "pop_soft_2", "pop_soft_1"][i], -16 - 3 * i, [0, 2, 4][i], [-.2, 0, .2][i]])
EV += [[T["love"], "ping_done", -12, 0, 0.0], [T["love"] + 0.14, "pop_soft_2", -14, 3, 0.25], [T["love"] + 0.04, "word_flick", -20, 0, 0.0],
       [T["toBtn"] + 0.05, "whoosh_soft_a", -15, -1, 0.0], [S["reserve"] - 0.02, "snap_soft", -12, 1, 0.0],
       [T["press"], "click_soft", -7, -2, 0.0], [T["launch"], "whoosh_soft_a", -9, 4, 0.35], [T["launch"] + 0.02, "ping_done", -16, 5, 0.3],
       [T["enter"], "whoosh_soft_a", -13, 2, -0.4], [T["you"] - 0.01, "word_flick", -16, 2, -0.1], [T["going"] - 0.01, "word_flick", -15, 4, 0.1],
       [T["curl"], "whoosh_soft_a", -12, -3, 0.0], [T["tile"] + 0.22, "snap_soft", -9, -3, 0.0], [T["tile"] + 0.26, "pop_soft_1", -14, -4, 0.0],
       [T["sweep"], "word_flick", -18, 5, 0.2], [T["sweep"] + 0.05, "ping_done", -17, 7, 0.0]]
(HERE / "sound").mkdir(exist_ok=True)
(HERE / "sound/plan.json").write_text(json.dumps({"dur": DUR, "music": "t4", "music_start": 24.0, "vo": "vo.mp3", "T": T, "words": W, "events": EV,
                                                  "sfx_dir": str(HERE.parents[2] / "sound/library")}, indent=1))

# ------------------------------------------------------------ markup
SEARCH = '<svg viewBox="0 0 24 24" width="100%" height="100%"><circle cx="10.5" cy="10.5" r="6.6" fill="none" stroke="rgba(255,255,255,.92)" stroke-width="1.7"/><path d="M15.4 15.4L20.5 20.5" stroke="rgba(255,255,255,.92)" stroke-width="1.7" stroke-linecap="round"/></svg>'
SPARK = f'<svg viewBox="0 0 24 24" width="30" height="30"><path fill="{C}" d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/></svg>'
rows = [("Lakeside cabin", "Jun 12–15", "$240", True), ("A-frame in the pines", "Jun 12–15", "$210", False), ("Beach house", "Jun 13–16", "$265", False)]
RH = "".join(f'''<div class="row{' hot' if h else ''}" id="row{i}"><div class="hotg"></div><div class="rl"><div class="rt">{n}</div><div class="rm">{m}</div>{f'<div class="tag" id="tag">{SPARK}<span>Guest favorite</span></div>' if h else ''}</div>
<div class="pr"><span class="pv">{p}</span><span class="pn">/ night</span></div></div>''' for i, (n, m, p, h) in enumerate(rows))
GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>')
PA = "M540 990 C 680 900, 820 760, 1180 360"
PB = "M-80 1210 C 200 1290, 420 1180, 380 1080 C 340 980, 220 1030, 250 1100 C 290 1190, 600 1150, 1000 1000"
PC = "M1000 1000 C 1110 930, 1010 760, 830 800 C 680 835, 610 950, 540 960"
BODY = f'''<div id="stage">
<div id="aur"><div class="blob" id="b1"></div><div class="blob" id="b2"></div><div class="blob" id="b3"></div><div class="rib" id="r1"></div><div class="rib r2" id="r2"></div></div>
<div id="wide">
 <div id="under"></div>
 <div id="hero" class="glass"><div class="rim" id="rim"></div>
  <div id="qline"><div id="qi">{SEARCH}</div><div id="qt"><span id="ph">Where to?</span><span id="typed"></span><span id="caret"></span></div></div>
  <div id="rows">{RH}</div><div id="btnfill"></div><div id="btnlbl">Reserve</div></div>
 <div id="tap"></div><div id="tapw"></div>
</div>
<div id="xcu"><div class="xband"></div><div class="xedge t"></div><div class="xedge b"></div>
 <div class="xin"><span class="xs blur" id="xb"></span><span class="xs sharp" id="xs"></span><span class="xcar"></span></div></div>
<svg id="streaks" width="1080" height="1920" viewBox="0 0 1080 1920">
 <defs><filter id="sgw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
 <linearGradient id="sgA" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{C}" stop-opacity=".2"/><stop offset="1" stop-color="#FFE3D6"/></linearGradient></defs>
 <g id="sA"><path class="sk gl" pathLength="1" d="{PA}"/><path class="sk co" pathLength="1" d="{PA}"/></g>
 <g id="sB"><path class="sk gl" pathLength="1" d="{PB}"/><path class="sk co" pathLength="1" d="{PB}"/></g>
 <g id="sC"><path class="sk gl" pathLength="1" d="{PC}"/><path class="sk co" pathLength="1" d="{PC}"/></g></svg>
<div id="going"><span id="gy">You’re&nbsp;</span><span id="gg">going.</span></div>
<div id="calm"></div><div id="core"></div>
<div id="tilew"><div class="lgu"></div><div class="lg" id="lg"><div class="lgsheen"></div><div id="sweep"></div><img id="sym" src="assets/airbnb_symbol.png" alt=""></div></div>
<div id="disc">Unofficial spec ad · not affiliated with Airbnb</div>
<div class="vig"></div>{GRAIN}</div>'''

CSS = f"""
@font-face{{font-family:Geist;font-weight:300;src:url(assets/geist-latin-300-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:400;src:url(assets/geist-latin-400-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:500;src:url(assets/geist-latin-500-normal.woff2)}}
@font-face{{font-family:'Instrument Serif';src:url(assets/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:'Instrument Serif';font-style:italic;src:url(assets/instrument-serif-latin-400-italic.woff2)}}
html,body{{margin:0;background:{BG};width:1080px;height:1920px;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Geist,sans-serif;color:#fff;background:{BG}}}
#stage{{position:absolute;inset:0;overflow:hidden;background:radial-gradient(120% 70% at 50% 60%,#140A12 0%,{BG} 60%);transform-origin:50% 50%}}
#aur{{position:absolute;inset:-200px;transform-origin:50% 55%}}
.blob{{position:absolute;border-radius:50%;mix-blend-mode:screen}}
#b1{{left:220px;top:820px;width:1040px;height:760px;background:radial-gradient(closest-side,rgba(255,90,95,.95),rgba(255,90,95,0));filter:blur(90px)}}
#b2{{left:40px;top:1080px;width:900px;height:520px;background:radial-gradient(closest-side,rgba(150,20,95,.95),rgba(150,20,95,0));filter:blur(110px)}}
#b3{{left:780px;top:640px;width:700px;height:620px;background:radial-gradient(closest-side,rgba(255,110,140,.42),rgba(255,110,140,0));filter:blur(120px)}}
.rib{{position:absolute;width:1120px;height:150px;border-radius:50%;background:linear-gradient(90deg,rgba(255,90,95,0),rgba(255,120,110,.55),rgba(255,90,95,0));filter:blur(38px);mix-blend-mode:screen}}
#r1{{left:180px;top:940px}} .rib.r2{{width:900px;height:110px;background:linear-gradient(90deg,rgba(150,30,90,0),rgba(190,50,110,.5),rgba(150,30,90,0))}} #r2{{left:360px;top:1140px}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(110% 80% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)}}
#wide{{position:absolute;inset:0;transform-origin:540px 980px}}
#under{{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.85),rgba(255,90,95,0));filter:blur(46px)}}
.glass{{position:absolute;overflow:hidden;background:linear-gradient(180deg,rgba(28,19,26,.92),rgba(18,13,18,.9));backdrop-filter:blur(40px) saturate(120%);-webkit-backdrop-filter:blur(40px) saturate(120%);
 box-shadow:inset 0 0 0 1px rgba(255,190,185,.30),inset 0 1.5px 0 rgba(255,255,255,.2),inset 0 -2px 0 rgba(0,0,0,.55),inset 0 -50px 90px -50px rgba(255,90,95,.16),0 0 50px rgba(255,90,95,.24),0 40px 90px -30px rgba(0,0,0,.85)}}
.rim{{position:absolute;left:12%;right:12%;top:0;height:1.5px;background:linear-gradient(90deg,rgba(255,90,95,0),rgba(255,140,140,.75),rgba(255,90,95,0));z-index:2}}
#qline{{position:absolute;display:flex;align-items:center;white-space:nowrap;transform-origin:0 50%}}
#qi{{width:54px;height:54px;flex:none}}
#qt{{position:relative;margin-left:30px;font-size:74px;font-weight:400;letter-spacing:-.02em;line-height:1}}
#ph{{position:absolute;left:0;top:0;color:rgba(255,255,255,.86)}}
#typed{{color:#fff;font-size:46px;letter-spacing:-.015em;vertical-align:6px}}
#caret{{display:inline-block;width:4px;height:52px;margin-left:5px;vertical-align:-4px;background:{C};border-radius:3px;box-shadow:0 0 14px {C}}}
#rows{{position:absolute;left:0;right:0;top:0}}
.row{{position:relative;margin:0 28px;height:190px;border-radius:40px;display:flex;align-items:center;justify-content:space-between;padding:0 38px;box-sizing:border-box;opacity:0}}
.row.hot{{height:240px}}
#row0{{margin-top:128px}}
.row+.row{{margin-top:22px;box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}}
.hotg{{position:absolute;inset:0;border-radius:40px;opacity:0;background:linear-gradient(90deg,rgba(255,90,95,.16),rgba(255,90,95,.05));box-shadow:inset 0 0 0 1.5px rgba(255,120,115,.7),0 0 60px rgba(255,90,95,.35)}}
.rl{{position:relative;min-width:0}} .rt{{white-space:nowrap;font-size:48px;font-weight:500;letter-spacing:-.03em}} .rm{{white-space:nowrap;font-size:34px;color:rgba(255,255,255,.8);margin-top:10px}}
.tag{{position:relative;margin-top:16px;width:fit-content;display:flex;align-items:center;gap:8px;padding:12px 22px;border-radius:34px;font-size:36px;font-weight:500;
 background:rgba(20,8,12,.85);box-shadow:inset 0 0 0 1.5px rgba(255,150,140,.8);color:#fff;opacity:0;transform-origin:0 50%}}
.pr{{position:relative;display:flex;align-items:baseline;gap:8px;white-space:nowrap;flex:none}} .pv{{font-size:50px;font-weight:300;letter-spacing:-.04em}} .pn{{font-size:28px;color:rgba(255,255,255,.7)}}
.row.hot .pv{{font-size:88px;text-shadow:0 0 30px rgba(255,90,95,.35)}}
#tap,#tapw{{position:absolute;border-radius:50%;opacity:0}}
#tap{{left:812px;top:930px;width:96px;height:96px;background:radial-gradient(circle,rgba(255,255,255,.55),rgba(255,255,255,.18) 60%,rgba(255,255,255,0) 72%);box-shadow:0 0 0 2px rgba(255,255,255,.7),0 0 30px rgba(255,140,140,.6)}}
#tapw{{left:780px;top:898px;width:160px;height:160px;box-shadow:0 0 0 2px rgba(255,190,185,.45)}}
#xcu{{position:absolute;inset:0;opacity:0;transform-origin:760px 960px}}
.xband{{position:absolute;left:-40px;right:-40px;top:660px;height:600px;background:linear-gradient(180deg,rgba(28,19,26,.80),rgba(18,13,18,.75));backdrop-filter:blur(30px)}}
.xedge{{position:absolute;left:-40px;right:-40px;height:3px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,200,195,.6) 30%,rgba(255,255,255,.2));filter:blur(.6px)}}
.xedge.t{{top:660px;box-shadow:0 -30px 60px rgba(255,90,95,.25)}} .xedge.b{{top:1257px}}
.xin{{position:absolute;right:280px;top:660px;height:600px;display:flex;align-items:center;white-space:nowrap;font-size:230px;font-weight:400;letter-spacing:-.045em}}
.xs{{white-space:pre}}
.xs.blur{{position:absolute;right:34px;filter:blur(9px);opacity:.8;-webkit-mask-image:linear-gradient(90deg,#000 0,#000 55%,transparent 75%);mask-image:linear-gradient(90deg,#000 0,#000 55%,transparent 75%)}}
.xs.sharp{{-webkit-mask-image:linear-gradient(90deg,transparent 0,transparent 30%,#000 58%);mask-image:linear-gradient(90deg,transparent 0,transparent 30%,#000 58%);text-shadow:0 0 40px rgba(255,140,130,.25)}}
.xcar{{display:inline-block;width:10px;height:230px;margin-left:18px;background:{C};border-radius:5px;box-shadow:0 0 30px {C},0 0 70px rgba(255,90,95,.7)}}
#btnfill{{position:absolute;inset:0;opacity:0;background:radial-gradient(120% 140% at 50% 0%,#FF8A86,{C} 55%,#D93A46);z-index:3}}
#btnlbl{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:500;letter-spacing:-.02em;opacity:0;z-index:4}}
#streaks{{position:absolute;left:0;top:0;mix-blend-mode:screen;overflow:visible}}
.sk{{fill:none;stroke-linecap:round;stroke-dasharray:0 1;stroke-dashoffset:0}}
.sk.gl{{stroke:{C};stroke-width:42;filter:url(#sgw);opacity:.9}} .sk.co{{stroke:url(#sgA);stroke-width:6}}
#sB .sk.co,#sC .sk.co{{stroke:#FFD9CF}}
#going{{position:absolute;left:0;right:0;top:880px;text-align:center;font-family:'Instrument Serif',serif;font-size:176px;letter-spacing:-.02em;line-height:1;white-space:nowrap;
 color:#FFF4EF;text-shadow:0 0 26px rgba(255,90,95,.9),0 0 80px rgba(255,90,95,.55)}}
#gg{{font-style:italic}}
#gy,#gg{{display:inline-block;clip-path:inset(0 100% 0 0)}}
#calm{{position:absolute;inset:0;opacity:0;background:radial-gradient(70% 45% at 50% 50%,rgba(11,10,12,0) 30%,rgba(11,10,12,.55) 100%)}}
#core{{position:absolute;left:480px;top:900px;width:120px;height:120px;border-radius:50%;opacity:0;background:radial-gradient(circle,#FFF3EC 0,rgba(255,150,140,.9) 30%,rgba(255,90,95,0) 70%);filter:blur(4px)}}
#tilew{{position:absolute;left:410px;top:830px;width:260px;height:260px;opacity:0}}
.lgu{{position:absolute;left:-80px;top:50px;width:420px;height:300px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.7),rgba(255,90,95,0));filter:blur(40px)}}
.lg{{position:absolute;inset:0;border-radius:70px;overflow:hidden;display:flex;align-items:center;justify-content:center;
 background:linear-gradient(145deg,rgba(30,18,26,.70),rgba(10,6,9,.86) 55%,rgba(3,2,3,.93));backdrop-filter:blur(16px) saturate(160%);-webkit-backdrop-filter:blur(16px) saturate(160%);
 box-shadow:inset 3px 3px 1px -1px rgba(255,255,255,1),inset 7px 9px 14px -6px rgba(255,255,255,.45),inset 0 0 0 1px rgba(255,255,255,.55),
  inset -6px -8px 14px -2px rgba(0,0,0,.85),inset -2px -2px 1px -1px rgba(255,170,165,.35),0 34px 60px -18px rgba(0,0,0,.75),0 0 70px rgba(255,90,95,.30)}}
.lgsheen{{position:absolute;left:-20%;top:-40%;width:140%;height:76%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.20),rgba(255,255,255,.04) 70%,rgba(255,255,255,0))}}
#sweep{{position:absolute;top:-40%;left:-60%;width:40%;height:180%;transform:rotate(22deg);background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.28),rgba(255,255,255,0));opacity:0}}
#sym{{position:relative;width:132px;height:auto;filter:drop-shadow(0 0 12px rgba(255,90,95,.8)) drop-shadow(0 0 28px rgba(255,90,95,.45)) brightness(1.08)}}
#disc{{position:absolute;left:0;right:0;top:1700px;text-align:center;font-size:24px;color:rgba(255,255,255,.42);opacity:0}}
"""

# hero geometries: pill (S1) and panel (S3)
PILL = dict(left=81, top=880, width=918, height=196, br=98)
PANEL = dict(left=140, top=530, width=800, height=860, br=64)
BTN = dict(left=280, top=910, width=520, height=160, br=80)
JS = r"""
const T=__T__, CH=__CH__, Q=__Q__, DUR=__DUR__, PILL=__PILL__, PANEL=__PANEL__, BTN=__BTN__;
const tl=gsap.timeline({paused:true});
const NI={immediateRender:false}; const F2=(s,f,t,at)=>tl.fromTo(s,f,Object.assign({},t,NI),at);
// typing without callbacks (seek suppresses onUpdate): one span per char, shown via tl.set(display) at its time
['typed','xb','xs'].forEach(id=>{ const el=document.getElementById(id); el.innerHTML=Q.split('').map((c,i)=>`<span class="c${i}" style="display:none">${c===' '?'&nbsp;':c}</span>`).join(''); });
CH.forEach((ct,i)=>{ tl.set(`.c${i}`,{display:'inline'},ct); F2(`.c${i}`,{opacity:0},{opacity:1,duration:.08,ease:'power1.out'},ct); });
tl.set('.c0',{display:'none'},0);
// ---- aurora: continuous slow drift/breath (never still)
const drift=(id,dx,dy,ds,dur)=>{ for(let k=0;k<Math.ceil(DUR/dur)+1;k++){ const s=k%2?-1:1; const a=k?-s:0; F2(id,{x:a*dx,y:a*dy,scale:1+a*ds},{x:s*dx,y:s*dy,scale:1+s*ds,duration:k?dur:dur*.5,ease:k?'sine.inOut':'sine.out'},k?dur*.5+(k-1)*dur:0); } };
drift('#b1',60,-40,.06,3.4); drift('#b2',-80,30,.08,4.1); drift('#b3',70,50,.07,3.7); drift('#r1',90,-20,.05,2.9); drift('#r2',-70,25,.05,3.3);
F2('#aur',{rotation:-6},{rotation:6,duration:DUR,ease:'sine.inOut'},0);
F2('#stage',{scale:1.0},{scale:1.025,duration:DUR,ease:'sine.inOut'},0);
// ---- hero = pill geometry, rises out of the glow
tl.set('#hero',{left:PILL.left,top:PILL.top,width:PILL.width,height:PILL.height,borderRadius:PILL.br},0);
tl.set('#qline',{left:58,top:PILL.height/2,yPercent:-50,scale:1},0);
tl.set('#under',{left:PILL.left+PILL.width*.12,top:PILL.top+PILL.height*.55,width:PILL.width*.76,height:PILL.height*.6},0);
F2('#hero',{y:140,opacity:0,scale:.94,filter:'blur(10px)'},{y:0,opacity:1,scale:1,filter:'blur(0px)',duration:1.05,ease:'expo.out'},T.rise);
F2('#under',{opacity:0,y:140},{opacity:1,y:0,duration:1.2,ease:'expo.out'},T.rise);
F2('#hero',{y:0},{y:-8,duration:1.0,ease:'sine.inOut',yoyo:true,repeat:1},T.rise+1.05);
// ---- tap + typing
F2('#tap',{opacity:0,scale:.5},{opacity:1,scale:.86,duration:.12,ease:'power2.out'},T.tap-.06);
F2('#tap',{opacity:1,scale:.86},{opacity:0,scale:1.1,duration:.35,ease:'power2.in'},T.tap+.08);
F2('#tapw',{opacity:.7,scale:.6},{opacity:0,scale:1.3,duration:.5,ease:'expo.out'},T.tap);
F2('#ph',{opacity:1,x:0,filter:'blur(0px)'},{opacity:0,x:-24,filter:'blur(8px)',duration:.18,ease:'power2.in'},T.type0-.12);
for(let k=0;k<Math.ceil(DUR/.53);k++){ tl.set(['#caret','.xcar'],{opacity:1},k*.53); tl.set(['#caret','.xcar'],{opacity:.15},k*.53+.36); }
tl.set('#caret',{opacity:0},0);
// ---- match cut: push in (accelerating) -> extreme close-up continues the push (decelerating) -> back out
F2('#wide',{scale:1,filter:'blur(0px)'},{scale:1.32,filter:'blur(3px)',duration:.32,ease:'power3.in'},T.cutIn-.32);
tl.set('#wide',{opacity:0},T.cutIn); tl.set('#xcu',{opacity:1},T.cutIn);
F2('#xcu',{scale:.86,filter:'blur(6px)'},{scale:1,filter:'blur(0px)',duration:.75,ease:'expo.out'},T.cutIn);
F2('#xcu',{x:0},{x:-30,duration:T.cutOut-T.cutIn,ease:'sine.inOut'},T.cutIn);
F2('#xcu',{scale:1,filter:'blur(0px)'},{scale:.9,filter:'blur(5px)',duration:.2,ease:'power3.in'},T.cutOut-.2);
tl.set('#xcu',{opacity:0},T.cutOut); tl.set('#wide',{opacity:1},T.cutOut);
F2('#wide',{scale:1.22,filter:'blur(4px)'},{scale:1,filter:'blur(0px)',duration:.7,ease:'expo.out'},T.cutOut);
// ---- container transform pill -> panel (size first, radius +40 ms, query line moves to header)
const M=T.morph, MD=.6;
F2('#hero',{left:PILL.left,top:PILL.top,width:PILL.width,height:PILL.height},{left:PANEL.left,top:PANEL.top,width:PANEL.width,height:PANEL.height,duration:MD,ease:'expo.inOut'},M);
F2('#hero',{borderRadius:PILL.br},{borderRadius:PANEL.br,duration:MD,ease:'expo.inOut'},M+.04);
F2('#under',{left:PILL.left+PILL.width*.12,top:PILL.top+PILL.height*.55,width:PILL.width*.76,height:PILL.height*.6},
            {left:PANEL.left+PANEL.width*.12,top:PANEL.top+PANEL.height*.55,width:PANEL.width*.76,height:PANEL.height*.6,duration:MD+.08,ease:'expo.inOut'},M+.02);
F2('#qline',{left:58,top:PILL.height/2,scale:1},{left:48,top:70,scale:34/46,duration:MD,ease:'expo.inOut'},M);
F2('#qline',{opacity:1},{opacity:.82,duration:MD,ease:'none'},M);
// rows stagger in from the hero direction (down from the query line)
['#row0','#row1','#row2'].forEach((r,i)=>{ F2(r,{opacity:0,y:-36,filter:'blur(10px)'},{opacity:i<2?1:.45,y:0,filter:'blur(0px)',duration:.75,ease:'expo.out'},T.rows+i*.09); });
// "love": Lakeside lights up + Guest favorite tag
F2('#row0 .hotg',{opacity:0},{opacity:1,duration:.45,ease:'power2.out'},T.love);
F2('#tag',{opacity:0,scale:.7,filter:'blur(6px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:.45,ease:'back.out(1.5)'},T.love+.12);
F2('#row0 .pv',{scale:1},{scale:1.04,duration:.5,ease:'sine.inOut',yoyo:true,repeat:1},T.love);
F2('#rows',{y:0},{y:-10,duration:1.2,ease:'sine.inOut'},T.rows+.8);
tl.set(['#sA','#sB','#sC'],{opacity:0},0); tl.set('#sA',{opacity:1},T.launch); tl.set('#sA',{opacity:0},T.launch+.62);
tl.set('#sB',{opacity:1},T.enter); tl.set('#sB',{opacity:0},T.going+.64); tl.set('#sC',{opacity:1},T.curl); tl.set('#sC',{opacity:0},T.curl+.5);
// ---- panel -> Reserve button (container transform lands on "Reserve")
const B=T.toBtn, BD=.48;
F2(['#rows','#qline'],{opacity:1,filter:'blur(0px)'},{opacity:0,filter:'blur(8px)',duration:.2,ease:'power2.in'},B-.06);
F2('#hero',{left:PANEL.left,top:PANEL.top,width:PANEL.width,height:PANEL.height},{left:BTN.left,top:BTN.top,width:BTN.width,height:BTN.height,duration:BD,ease:'expo.inOut'},B);
F2('#hero',{borderRadius:PANEL.br},{borderRadius:BTN.br,duration:BD,ease:'expo.inOut'},B+.04);
F2('#under',{left:PANEL.left+PANEL.width*.12,top:PANEL.top+PANEL.height*.55,width:PANEL.width*.76,height:PANEL.height*.6},
            {left:BTN.left+BTN.width*.12,top:BTN.top+BTN.height*.55,width:BTN.width*.76,height:BTN.height*.6,duration:BD+.06,ease:'expo.inOut'},B+.02);
F2('#btnfill',{opacity:0},{opacity:1,duration:BD*.8,ease:'power2.inOut'},B+.1);
F2('#btnlbl',{opacity:0,y:16,filter:'blur(8px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.4,ease:'expo.out'},B+BD-.12);
// press: anticipation + glow surge, tap ring
tl.set('#tap',{left:BTN.left+BTN.width*.62-48,top:BTN.top+BTN.height*.62-48},T.press-.2); tl.set('#tapw',{left:BTN.left+BTN.width*.62-80,top:BTN.top+BTN.height*.62-80},T.press-.2);
F2('#tap',{opacity:0,scale:.5},{opacity:1,scale:.86,duration:.1,ease:'power2.out'},T.press-.05);
F2('#tap',{opacity:1,scale:.86},{opacity:0,scale:1.1,duration:.3,ease:'power2.in'},T.press+.08);
F2('#tapw',{opacity:.7,scale:.6},{opacity:0,scale:1.4,duration:.5,ease:'expo.out'},T.press);
F2('#hero',{scale:1},{scale:.955,duration:.1,ease:'power2.out'},T.press-.02);
F2('#hero',{scale:.955},{scale:1.03,duration:.35,ease:'back.out(2)'},T.press+.09);
F2('#hero',{boxShadow:'0 0 50px rgba(255,90,95,.24)'},{boxShadow:'0 0 160px rgba(255,90,95,.95)',duration:.25,ease:'power2.out'},T.press+.05);
F2('#under',{opacity:1,scale:1},{opacity:1,scale:1.6,duration:.35,ease:'power2.out'},T.press+.05);
// streak A launches up-right from the button; the button dissolves into light
F2('#sA .sk',{strokeDasharray:'0 1',strokeDashoffset:0},{strokeDasharray:'.35 1',strokeDashoffset:-.7,duration:.55,ease:'power3.in'},T.launch);
F2('#sA .sk',{opacity:1},{opacity:0,duration:.12},T.launch+.5);
F2('#hero',{scale:1.03,opacity:1,filter:'blur(0px)'},{scale:.6,opacity:0,filter:'blur(14px)',duration:.4,ease:'power3.in'},T.launch+.06);
F2('#under',{opacity:1},{opacity:0,duration:.5,ease:'power2.in'},T.launch+.1);
// streak B re-enters from the left and writes "You're going."
F2('#sB .sk',{strokeDasharray:'.22 1',strokeDashoffset:.22},{strokeDasharray:'.22 1',strokeDashoffset:-1,duration:T.going+.62-T.enter,ease:'power2.inOut'},T.enter);
F2('#gy',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.3,ease:'power2.out'},T.you-.06);
F2('#gg',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.52,ease:'power2.out'},T.going-.05);
F2('#going',{filter:'blur(6px)',opacity:.7},{filter:'blur(0px)',opacity:1,duration:.5,ease:'power2.out'},T.you-.06);
F2('#going',{scale:1},{scale:1.03,duration:T.curl-T.you,ease:'sine.inOut'},T.you);
// curl: text lifts away, streak C curls into the centre and condenses
F2('#going',{opacity:1,y:0,filter:'blur(0px)'},{opacity:0,y:-60,filter:'blur(12px)',duration:.35,ease:'power2.in'},T.curl);
F2('#sC .sk',{strokeDasharray:'.3 1',strokeDashoffset:.3},{strokeDasharray:'.3 1',strokeDashoffset:-.72,duration:.42,ease:'power2.inOut'},T.curl);
F2('#sC .sk',{opacity:1},{opacity:0,duration:.1},T.curl+.4);
F2('#core',{opacity:0,scale:.3},{opacity:1,scale:2.4,duration:.25,ease:'power2.out'},T.curl+.3);
F2('#core',{opacity:1,scale:2.4},{opacity:0,scale:.4,duration:.35,ease:'power3.in'},T.curl+.55);
F2('#calm',{opacity:0},{opacity:1,duration:.8,ease:'power2.inOut'},T.curl);
F2('#aur',{y:0},{y:120,duration:1.2,ease:'power2.inOut'},T.curl);
// liquid-glass tile emerges with the Belo
F2('#tilew',{opacity:0,scale:.55,filter:'blur(16px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:.75,ease:'back.out(1.25)'},T.tile);
F2('#sym',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:'expo.out'},T.tile+.18);
F2('#sweep',{x:0,opacity:0},{x:560,opacity:1,duration:.55,ease:'power2.inOut'},T.sweep);
F2('#sweep',{opacity:1},{opacity:0,duration:.15},T.sweep+.45);
F2('#tilew',{y:0},{y:-10,duration:Math.max(.6,DUR-T.tile-.75),ease:'sine.inOut'},T.tile+.75);
F2('#disc',{opacity:0},{opacity:1,duration:.4,ease:'power2.out'},T.disc);
tl.to({},{duration:0.001},DUR-0.001);
window.__timelines=window.__timelines||{}; window.__timelines['main']=tl; tl.seek(0);
"""
JS = (JS.replace("__T__", json.dumps(T)).replace("__CH__", json.dumps(CHAR_T)).replace("__Q__", json.dumps(Q)).replace("__DUR__", str(DUR))
      .replace("__PILL__", json.dumps(PILL)).replace("__PANEL__", json.dumps(PANEL)).replace("__BTN__", json.dumps(BTN)))
html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="position:absolute;inset:0">{BODY}</div>'
        f'</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok dur", DUR, "T", T)
print("words", [(w["w"], w["s"]) for w in W])
