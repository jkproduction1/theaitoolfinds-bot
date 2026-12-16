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
GAPS = {4: 0.60, 9: 0.75, 10: 0.55}          # after "words" (typing + match cut), after "love", after "Reserve" (press + badge)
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
Q = "cabin by a lake"
T = {}
T["rise"] = 0.0                                   # pill rises from the glow (mostly landed by ~0.45)
T["tap"] = 0.40
T["type0"] = 0.50                                 # wide shot types "cabin by"
T["cutIn"] = round(S["own"] + 0.02, 3)            # match cut into the close-up
T["type1"] = round(T["cutIn"] + 0.55, 3)          # close-up finishes "a lake"
T["cutOut"] = round(T["type1"] + 0.16, 3)
T["morph"] = round(S["find"] - 0.54, 3)           # pill -> panel: main move lands on "Find"
T["rows"] = round(T["morph"] + 0.30, 3)
T["love"] = round(S["love"] - 0.02, 3)            # Lakeside lights up on "love"
T["mph"] = round(S["reserve"] - 0.50, 3)          # 4) container morph row -> pill, lands on "Reserve"
T["cout"] = round(T["mph"] - 0.14, 3)             # 3) row content fades out in place
T["iso"] = round(T["cout"] - 0.10, 3)             # 2) panel + other rows fall away, row lifts
T["rowtap"] = round(T["iso"] - 0.10, 3)           # 1) tap on the lit row
T["press"] = round(S["reserve"] + 0.30, 3)        # press Reserve: anticipation dip + glow
T["badge"] = round(T["press"] + 0.18, 3)          # button -> round check badge (spring)
T["you"] = S["you're"]; T["going"] = S["going"]
T["tile"] = round(W[-1]["e"] + 0.10, 3)           # badge -> liquid-glass tile with the Belo
T["sweep"] = round(T["tile"] + 0.62, 3)
T["disc"] = round(T["tile"] + 0.45, 3)
rng = np.random.default_rng(7)
d = rng.uniform(0.7, 1.35, len(Q)); d[[i for i, ch in enumerate(Q) if ch == " "]] *= 1.5
k1 = len("cabin by")
d1, d2 = d[:k1], d[k1:]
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
       [T["rowtap"], "click_soft", -8, 1, -0.1], [T["iso"], "whoosh_soft_a", -17, -2, 0.0], [T["mph"] + 0.05, "whoosh_soft_a", -19, 2, 0.1],
       [S["reserve"] - 0.02, "snap_soft", -10, 1, 0.0], [S["reserve"] + 0.02, "pop_soft_2", -16, -2, 0.0],
       [T["press"], "click_soft", -7, -2, 0.0], [T["badge"] + 0.02, "whoosh_soft_a", -15, 2, 0.0], [T["badge"] + 0.34, "ping_done", -11, 2, 0.0],
       [T["badge"] + 0.38, "pop_soft_1", -15, 4, 0.0],
       [T["you"] - 0.03, "word_flick", -16, 1, -0.1], [T["going"] - 0.03, "word_flick", -15, 3, 0.1],
       [T["tile"], "whoosh_soft_a", -14, -3, 0.0], [T["tile"] + 0.34, "snap_soft", -9, -3, 0.0], [T["tile"] + 0.38, "pop_soft_1", -14, -4, 0.0],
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
ROWC = (f'<div class="rl"><div class="rt">Lakeside cabin</div><div class="rm">Jun 12–15</div><div class="tag on">{SPARK}<span>Guest favorite</span></div></div>'
        '<div class="pr"><span class="pv">$240</span><span class="pn">/ night</span></div>')
CHECK = '<svg id="chk" viewBox="0 0 100 100"><path pathLength="1" d="M28 53 L44 68 L73 35"/></svg>'
BODY = f'''<div id="stage">
<div id="aur"><div class="blob" id="b1"></div><div class="blob" id="b2"></div><div class="blob" id="b3"></div><div class="rib" id="r1"></div><div class="rib r2" id="r2"></div></div>
<div id="wide">
 <div id="under"></div>
 <div id="hero" class="glass"><div class="rim" id="rim"></div>
  <div id="qline"><div id="qi">{SEARCH}</div><div id="qt"><span id="ph">Where to?</span><span id="typed"></span><span id="caret"></span></div></div>
  <div id="rows">{RH}</div></div>
 <div id="tap"></div><div id="tapw"></div>
</div>
<div id="xcu"><div class="xband"></div><div class="xedge t"></div><div class="xedge b"></div>
 <div class="xin"><span class="xs blur" id="xb"></span><span class="xs sharp" id="xs"></span><span class="xcar"></span></div></div>
<div id="bglow"></div><div id="btn"><div id="bhot"></div><div id="bfill"></div><div id="bc">{ROWC}</div><div id="blbl">Reserve</div>{CHECK}</div>
<div id="going"><span id="gy">You’re</span> <span id="gg">going.</span></div>
<div id="calm"></div>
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
#btn{{position:absolute;overflow:hidden;opacity:0;z-index:5;background:linear-gradient(180deg,rgba(30,20,27,.96),rgba(20,14,19,.95))}}
#bhot{{position:absolute;inset:0;border-radius:inherit;background:linear-gradient(90deg,rgba(255,90,95,.16),rgba(255,90,95,.05));box-shadow:inset 0 0 0 1.5px rgba(255,120,115,.7)}}
#bfill{{position:absolute;inset:0;opacity:0;background:radial-gradient(120% 140% at 50% 0%,#FF8A86,{C} 55%,#D93A46);box-shadow:inset 0 2px 0 rgba(255,255,255,.35),inset 0 -3px 0 rgba(120,10,30,.35)}}
#bc{{position:absolute;left:0;top:0;width:744px;height:240px;display:flex;align-items:center;justify-content:space-between;padding:0 38px;box-sizing:border-box;transform-origin:0 50%}}
#bc .pv{{font-size:88px;text-shadow:0 0 30px rgba(255,90,95,.35)}}
.tag.on{{opacity:1}}
#blbl{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:500;letter-spacing:-.02em;opacity:0;white-space:nowrap}}
#chk{{position:absolute;inset:0;margin:auto;width:130px;height:130px;opacity:0}}
#chk path{{fill:none;stroke:#fff;stroke-width:8;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 8px rgba(255,255,255,.6))}}
#bglow{{position:absolute;border-radius:50%;opacity:0;background:radial-gradient(closest-side,rgba(255,90,95,.9),rgba(255,90,95,0));filter:blur(50px)}}
#going{{position:absolute;left:0;right:0;top:1140px;text-align:center;font-family:'Instrument Serif',serif;font-size:150px;letter-spacing:-.02em;line-height:1.1;white-space:nowrap;
 color:#FFF4EF;text-shadow:0 0 24px rgba(255,90,95,.55),0 0 70px rgba(255,90,95,.3)}}
#gg{{font-style:italic}}
#gy,#gg{{display:inline-block;opacity:0}}
#calm{{position:absolute;inset:0;opacity:0;background:radial-gradient(70% 45% at 50% 50%,rgba(11,10,12,0) 30%,rgba(11,10,12,.55) 100%)}}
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
BTN = dict(left=280, top=900, width=520, height=160, br=80)
ROW = dict(left=168, top=648, width=744, height=240, br=40)
BADGE = dict(left=430, top=850, width=220, height=220, br=110)
TILE = dict(left=410, top=830, width=260, height=260, br=70)
JS = r"""
const T=__T__, CH=__CH__, Q=__Q__, DUR=__DUR__, PILL=__PILL__, PANEL=__PANEL__, BTN=__BTN__, ROW=__ROW__, BADGE=__BADGE__, TILE=__TILE__;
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
F2('#tag',{opacity:0,scale:.7},{opacity:1,scale:1,duration:.45,ease:'back.out(1.5)'},T.love+.08);
F2('#tag',{filter:'blur(6px)'},{filter:'blur(0px)',duration:.3,ease:'power2.out'},T.love+.08);
F2('#row0 .pv',{scale:1},{scale:1.04,duration:.5,ease:'sine.inOut',yoyo:true,repeat:1},T.love);
F2('#rows',{y:0},{y:-10,duration:1.2,ease:'sine.inOut'},T.rows+.8);
// ---- row -> Reserve: clean sequenced container transform (tap, isolate, content out, morph, label in)
const g=(o)=>({left:o.left,top:o.top,width:o.width,height:o.height,borderRadius:o.br});
const gl=(o,k)=>({left:o.left+o.width*.5-o.width*k*.5,top:o.top+o.height*.55-o.height*k*.35,width:o.width*k,height:o.height*k*.7});
const R=T.rowtap, I=T.iso, CO=T.cout, M2=T.mph, MD2=.5;
tl.set('#btn',g(ROW),0);
// 1) tap: swap to the identical free copy, press 0.97, stronger coral rim, tap ring
tl.set('#btn',{opacity:1},R-.02); tl.set('#row0',{opacity:0},R-.02);
tl.set('#tap',{left:ROW.left+ROW.width*.7-48,top:ROW.top+ROW.height*.5-48},R-.2); tl.set('#tapw',{left:ROW.left+ROW.width*.7-80,top:ROW.top+ROW.height*.5-80},R-.2);
F2('#tap',{opacity:0,scale:.5},{opacity:1,scale:.86,duration:.08,ease:'power2.out'},R-.05);
F2('#tap',{opacity:1,scale:.86},{opacity:0,scale:1.1,duration:.22,ease:'power2.in'},R+.04);
F2('#tapw',{opacity:.7,scale:.6},{opacity:0,scale:1.4,duration:.45,ease:'expo.out'},R);
F2('#btn',{scale:1},{scale:.97,duration:.08,ease:'power2.out'},R);
F2('#bhot',{boxShadow:'inset 0 0 0 1.5px rgba(255,120,115,.7)'},{boxShadow:'inset 0 0 0 3px rgba(255,110,105,1)',duration:.12,ease:'power2.out'},R);
// 2) isolate: selected row lifts (sharp, deeper shadow); panel parts fall away from the row outward
F2('#btn',{scale:.97},{scale:1.03,duration:.24,ease:'power2.out'},I);
F2('#btn',{boxShadow:'0 0 0px rgba(255,90,95,0),0 10px 20px -10px rgba(0,0,0,.4)'},{boxShadow:'0 0 60px rgba(255,90,95,.45),0 40px 70px -20px rgba(0,0,0,.9)',duration:.3,ease:'power2.out'},I);
F2('#row1',{y:0,opacity:1},{y:30,opacity:0,duration:.18,ease:'power1.in'},I);
F2('#qline',{y:0,opacity:.82},{y:-24,opacity:0,duration:.18,ease:'power1.in'},I+.02);
F2('#row2',{y:0},{y:40,opacity:0,duration:.18,ease:'power1.in'},I+.05);
F2('#hero',{scale:1,y:0,opacity:1},{scale:.92,y:40,opacity:0,duration:.24,ease:'power1.inOut'},I+.04);
F2('#hero',{filter:'blur(0px)'},{filter:'blur(6px)',duration:.1,ease:'power1.in'},I+.18);
F2('#under',{opacity:1},{opacity:0,duration:.25,ease:'power2.in'},I+.04);
// 3) content out in place, before the shape moves
F2('#bc',{opacity:1,y:0},{opacity:0,y:2,duration:.15,ease:'power1.in'},CO);
// 4) container morph: size/position (spring <=4%), radius +40 ms, fill +80 ms, gentle arc, glow grows
F2('#btn',{left:ROW.left,top:ROW.top,width:ROW.width,height:ROW.height},{left:BTN.left,top:BTN.top,width:BTN.width,height:BTN.height,duration:MD2,ease:'back.out(1.0)'},M2);
F2('#btn',{borderRadius:ROW.br},{borderRadius:BTN.br,duration:MD2,ease:'back.out(1.0)'},M2+.04);
F2('#btn',{scale:1.03},{scale:1,duration:MD2,ease:'power2.out'},M2);
F2('#btn',{x:0},{x:-16,duration:MD2*.5,ease:'sine.inOut',yoyo:true,repeat:1},M2);
F2('#bfill',{opacity:0},{opacity:1,duration:.3,ease:'power2.inOut'},M2+.08);
F2('#bhot',{opacity:1},{opacity:0,duration:.3,ease:'power2.inOut'},M2+.08);
F2('#btn',{boxShadow:'0 0 60px rgba(255,90,95,.45),0 40px 70px -20px rgba(0,0,0,.9)'},{boxShadow:'0 0 80px rgba(255,90,95,.6),0 30px 60px -20px rgba(0,0,0,.8)',duration:MD2,ease:'power2.out'},M2);
F2('#bglow',Object.assign(gl(ROW,1),{opacity:.3}),Object.assign(gl(BTN,1.25),{opacity:.9,duration:MD2,ease:'power3.out'}),I);
// 5) label in once the pill has settled
F2('#blbl',{opacity:0,y:10},{opacity:1,y:0,duration:.15,ease:'power2.out'},M2+.35);
// ---- press Reserve: anticipation dip + glow
tl.set('#tap',{left:BTN.left+BTN.width*.62-48,top:BTN.top+BTN.height*.5-48},T.press-.2); tl.set('#tapw',{left:BTN.left+BTN.width*.62-80,top:BTN.top+BTN.height*.5-80},T.press-.2);
F2('#tap',{opacity:0,scale:.5},{opacity:1,scale:.86,duration:.1,ease:'power2.out'},T.press-.05);
F2('#tap',{opacity:1,scale:.86},{opacity:0,scale:1.1,duration:.3,ease:'power2.in'},T.press+.08);
F2('#tapw',{opacity:.7,scale:.6},{opacity:0,scale:1.4,duration:.5,ease:'expo.out'},T.press);
F2('#btn',{scale:1},{scale:.94,duration:.12,ease:'power2.out'},T.press-.03);
F2('#btn',{scale:.94},{scale:1,duration:.3,ease:'back.out(2.2)'},T.press+.09);
F2('#bglow',{opacity:.9,scale:1},{opacity:1,scale:1.35,duration:.3,ease:'power2.out'},T.press+.04);
// ---- button -> round check badge (bouncy)
const K=T.badge, KD=.6;
F2('#blbl',{opacity:1,scale:1,filter:'blur(0px)'},{opacity:0,scale:.7,filter:'blur(8px)',duration:.16,ease:'power2.in'},K);
F2('#btn',{left:BTN.left,top:BTN.top,width:BTN.width,height:BTN.height,borderRadius:BTN.br},{left:BADGE.left,top:BADGE.top,width:BADGE.width,height:BADGE.height,borderRadius:BADGE.br,duration:KD,ease:'back.out(1.35)'},K);
F2('#bglow',Object.assign(gl(BTN,1.25),{scale:1.35}),Object.assign(gl(BADGE,1.6),{scale:1,duration:KD,ease:'power3.out'}),K);
tl.set('#chk',{opacity:1},K+.24);
F2('#chk path',{strokeDashoffset:1},{strokeDashoffset:0,duration:.32,ease:'power2.inOut'},K+.24);
F2('#chk',{scale:.8},{scale:1,duration:.4,ease:'back.out(2)'},K+.24);
F2('#btn',{scale:1},{scale:1.03,duration:Math.max(.4,(T.tile-K-KD)/2),ease:'sine.inOut',yoyo:true,repeat:1},K+KD);
// ---- "You're going." rises word by word from below, synced to her words
F2('#gy',{opacity:0,y:46,filter:'blur(10px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.5,ease:'expo.out'},T.you-.05);
F2('#gg',{opacity:0,y:46,filter:'blur(10px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.55,ease:'expo.out'},T.going-.05);
F2('#going',{y:0},{y:-8,duration:Math.max(.4,T.tile-T.you),ease:'sine.inOut'},T.you);
F2('#going',{opacity:1,filter:'blur(0px)'},{opacity:0,filter:'blur(10px)',duration:.35,ease:'power2.in'},T.tile-.05);
F2('#calm',{opacity:0},{opacity:1,duration:.8,ease:'power2.inOut'},T.badge);
F2('#aur',{y:0},{y:120,duration:1.4,ease:'power2.inOut'},T.badge);
// ---- badge -> liquid-glass tile with the Belo
F2('#btn',{left:BADGE.left,top:BADGE.top,width:BADGE.width,height:BADGE.height,borderRadius:BADGE.br},{left:TILE.left,top:TILE.top,width:TILE.width,height:TILE.height,borderRadius:TILE.br,duration:.6,ease:'back.out(1.4)'},T.tile);
F2('#chk',{opacity:1,scale:1},{opacity:0,scale:.6,duration:.2,ease:'power2.in'},T.tile);
F2('#btn',{opacity:1},{opacity:0,duration:.3,ease:'power2.inOut'},T.tile+.12);
F2('#bglow',{opacity:1},{opacity:0,duration:.5,ease:'power2.inOut'},T.tile+.1);
// liquid-glass tile emerges with the Belo
F2('#tilew',{opacity:0,scale:.85,filter:'blur(8px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:.6,ease:'back.out(1.4)'},T.tile+.06);
F2('#sym',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.5,ease:'expo.out'},T.tile+.18);
F2('#sweep',{x:0,opacity:0},{x:560,opacity:1,duration:.55,ease:'power2.inOut'},T.sweep);
F2('#sweep',{opacity:1},{opacity:0,duration:.15},T.sweep+.45);
F2('#tilew',{y:0},{y:-10,duration:Math.max(.6,DUR-T.tile-.75),ease:'sine.inOut'},T.tile+.75);
F2('#disc',{opacity:0},{opacity:1,duration:.4,ease:'power2.out'},T.disc);
tl.to({},{duration:0.001},DUR-0.001);
window.__timelines=window.__timelines||{}; window.__timelines['main']=tl; tl.seek(0);
"""
JS = (JS.replace("__T__", json.dumps(T)).replace("__CH__", json.dumps(CHAR_T)).replace("__Q__", json.dumps(Q)).replace("__DUR__", str(DUR))
      .replace("__PILL__", json.dumps(PILL)).replace("__PANEL__", json.dumps(PANEL)).replace("__BTN__", json.dumps(BTN))
      .replace("__ROW__", json.dumps(ROW)).replace("__BADGE__", json.dumps(BADGE)).replace("__TILE__", json.dumps(TILE)))
html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="position:absolute;inset:0">{BODY}</div>'
        f'</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok dur", DUR, "T", T)
print("words", [(w["w"], w["s"]) for w in W])
