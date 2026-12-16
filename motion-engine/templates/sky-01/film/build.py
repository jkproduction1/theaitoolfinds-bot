"""Framer · Sky · template #4 — film (unofficial spec ad). Look = approved stills v4 (frames/build_stills_v4.py).
python3 build.py   -> index.html (+ assets/vo.mp3, sound/plan.json, qa_motion.json)
VO: Sarah (ElevenLabs), "Open Framer. Describe your site. Agents build it. Live in seconds."
Facts (framer.com/ai): sites from a prompt; agents generate structure, sections, copy, CMS, SEO; publish = live in seconds.
"Ember Roast" / the URL are illustrative. Framer icon = assets/framer_icon_3d.png (Jan-supplied, UNCHANGED, only scaled).
The 4 other dock icons and the 3D cursor are our own generic designs. NO BIG UI (principles.md G): one small hero shape
morphs through the whole film: dock icon -> prompt pill -> carousel chip -> Publish/Live pill -> Framer icon.
Procedural motion (cursor path, dock magnification, carousel drum) is a pure function of time, driven by a proxy tween
with a JS setter (seek-safe: no callbacks).
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
A = HERE / "assets"
sys.path.insert(0, str(HERE.parent / "frames"))
BLUE, INK = "#0099FF", "#0E1726"

# ------------------------------------------------------------ VO: the 4 phrases are placed on the visual beats
vw = json.loads((A / "vo_raw.json").read_text())
vw = vw["words"] if isinstance(vw, dict) else vw
assert len(vw) == 11, [w["word"] for w in vw]
SRV = 44100
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SRV), "-"], capture_output=True).stdout
au = np.frombuffer(raw, np.int16).astype(float) / 32768
PH = [(0, 1), (2, 4), (5, 7), (8, 10)]
# the delivered word stamps are coarse; phrase boundaries are taken from the audio itself (silences at 0.98 / 2.14 / 3.26 s)
CUTS = [0.0, 0.98, 2.14, 3.26, len(au) / SRV]
ONSET = [0.04, 1.02, 2.17, 3.29]
for pi, (i0, i1) in enumerate(PH):
    dlt = ONSET[pi] - vw[i0]["start"]
    for j in range(i0, i1 + 1):
        vw[j]["start"] += dlt if j == i0 or pi == 3 else 0; vw[j]["end"] = min(vw[j]["end"] + (dlt if pi == 3 else 0), CUTS[pi + 1] - 0.03)


def phrase(i0, i1):
    pi = PH.index((i0, i1)); a, b = CUTS[pi], CUTS[pi + 1]
    x = au[int(a * SRV):int(b * SRV)].copy()
    f = int(0.012 * SRV); x[:f] *= np.linspace(0, 1, f); g = int(0.03 * SRV); x[-g:] *= np.linspace(1, 0, g)
    return a, x


T, W, S = {}, [], {}
vo = np.zeros(int(40 * SRV))


def put(pi, t_first):
    """place phrase pi so that its first word starts at t_first"""
    i0, i1 = PH[pi]; a, x = phrase(i0, i1)
    off = t_first - vw[i0]["start"]
    k = int((a + off) * SRV); vo[k:k + len(x)] += x
    for j in range(i0, i1 + 1):
        W.append({"w": vw[j]["word"], "s": round(vw[j]["start"] + off, 3), "e": round(vw[j]["end"] + off, 3)})
        S[vw[j]["word"].lower().strip(".,")] = W[-1]["s"]
    return W[-1]["e"]


Q = "Build a site for my coffee shop"
ROT = 1.05
T["rise"] = 0.0
e0 = put(0, 0.70)                                  # "Open Framer."
T["land"] = round(S["framer"] + 0.02, 3)           # cursor arrives ON her "Framer"           # cursor lands on the Framer icon
T["curIn"] = round(max(0.05, T["land"] - 1.05), 3)
T["click"] = round(T["land"] + 0.10, 3)
T["morph"] = round(T["click"] + 0.18, 3)           # icon -> prompt pill (container transform)
e1 = put(1, max(e0 + 0.30, T["morph"] + 0.42))     # "Describe your site."
T["type0"] = round(S["describe"] + 0.05, 3)
T["type1"] = round(T["type0"] + 1.10, 3)
T["sclick"] = round(T["type1"] + 0.22, 3)          # click send
T["cond"] = round(T["sclick"] + 0.12, 3)           # pill condenses into the front chip
T["fan"] = round(T["cond"] + 0.40, 3)              # hero -> chips hand-over, carousel fans out
e2 = put(2, max(e1 + 0.28, T["cond"] + 0.34))      # "Agents build it."
T["rot0"] = round(max(S["agents"] + 0.06, T["fan"] + 0.04), 3)
T["coll"] = round(T["rot0"] + ROT - 0.08, 3)       # carousel collapses behind the last chip
T["pubm"] = round(T["coll"] + 0.20, 3)             # chip -> Publish pill
T["pclick"] = round(T["pubm"] + 0.44, 3)
T["live"] = round(T["pclick"] + 0.10, 3)           # Publish -> Live
e3 = put(3, max(e2 + 0.28, T["live"] + 0.02))      # "Live in seconds."
T["url"] = round(S["seconds"] + 0.05, 3)
T["endm"] = round(e3 + 0.42, 3)                    # Live pill -> Framer icon
T["sweep"] = round(T["endm"] + 0.72, 3)
T["ew"] = round(T["endm"] + 0.38, 3)               # end line, word by word
T["disc"] = round(T["endm"] + 0.95, 3)
DUR = round(T["endm"] + 3.0, 2)
vo = vo[:int((e3 + 0.5) * SRV)]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SRV), "-ac", "1", "-i", "-", "-b:a", "192k", str(A / "vo.mp3")],
               input=vo.astype("<f4").tobytes(), check=True)

rng = np.random.default_rng(11)
d = rng.uniform(0.7, 1.35, len(Q)); d[[i for i, ch in enumerate(Q) if ch == " "]] *= 1.45
CHAR_T = [round(float(x), 3) for x in T["type0"] + np.cumsum(d / d.sum() * (T["type1"] - T["type0"]))]

# ------------------------------------------------------------ geometry
ICONS = ["cal", "notes", "framer", "music", "mail"]
BASE, MAXS, GAP, PAD, SIG, DB = 132, 210, 12, 20, 190.0, 1180
FOC = 75.0                                              # magnification focus = cursor tip x - FOC (tip sits lower-right on the icon)
PILL = dict(l=70, t=930, w=940, h=170, r=85)
CHIP = dict(l=180, t=862, w=720, h=176, r=50)
PUB = dict(l=300, t=980, w=480, h=180, r=90)
LIVE = dict(l=322, t=980, w=436, h=180, r=90)
END = dict(l=420, t=720, w=240, h=240, r=55)
CF = (615.0, 1139.0)                                    # click point on the magnified Framer icon
SC = (936.0, 1028.0)                                    # click point on send (button centre 926,1015: arrow stays visible)
PC = (716.0, 1096.0)                                    # click point on Publish
# cursor: [t0, t1, p0, ctrl, p1] quadratic arcs, min-jerk timing (zero velocity + acceleration at both ends)
SEGS = [[T["curIn"], T["land"], [-90, 1330], [230, 1075], list(CF)],
        [T["morph"] + 0.04, T["morph"] + 0.80, list(CF), [800, 1150], [884, 1300]],
        [T["type1"] - 0.34, T["sclick"] - 0.08, [884, 1300], [985, 1180], list(SC)],
        [T["sclick"] + 0.12, T["sclick"] + 0.85, list(SC), [1000, 1200], [872, 1356]],
        [T["coll"], T["pclick"] - 0.06, [872, 1356], [880, 1200], list(PC)],
        [T["live"] + 0.42, T["live"] + 1.45, list(PC), [880, 1250], [1010, 1470]]]


def mj(u):
    u = min(1.0, max(0.0, u)); return u * u * u * (10 - 15 * u + 6 * u * u)


def cur(t):
    p = SEGS[0][2]
    for t0, t1, p0, c, p1 in SEGS:
        if t < t0: break
        u = mj((t - t0) / (t1 - t0))
        p = [(1 - u) ** 2 * p0[k] + 2 * u * (1 - u) * c[k] + u * u * p1[k] for k in (0, 1)]
    return [p[0] + 2.5 * math.sin(1.7 * t), p[1] + 3.0 * math.sin(2.3 * t + 1.0)]


AR, BR = 0.22, 0.30


def EE(u):
    u = min(1.0, max(0.0, u)); tot = 1 - AR / 2 - BR / 2
    if u < AR: f = u / 2 - AR / (2 * math.pi) * math.sin(math.pi * u / AR)
    elif u <= 1 - BR: f = AR / 2 + (u - AR)
    else:
        v = 1 - u; f = AR / 2 + (1 - AR - BR) + BR / 2 - (v / 2 - BR / (2 * math.pi) * math.sin(math.pi * v / BR))
    return f / tot


def when(fn, target, lo, hi):
    for _ in range(50):
        m = (lo + hi) / 2
        if fn(m) < target: lo = m
        else: hi = m
    return round((lo + hi) / 2, 3)


TICK = [when(lambda t: 4 * EE((t - T["rot0"]) / ROT), k - 0.5 + 0.5, T["rot0"], T["rot0"] + ROT) for k in (1, 2, 3)] + [round(T["rot0"] + ROT - 0.14, 3)]
cx0 = 540 - (5 * BASE + 4 * GAP) / 2 + BASE / 2
PASS = [when(lambda t: cur(t)[0] - FOC, cx0 + i * (BASE + GAP), T["curIn"], T["land"]) for i in (0, 1)]
T["tick"] = TICK; T["pass"] = PASS

# ------------------------------------------------------------ sound plan (approved samples only)
EV = [[0.03, "whoosh_soft_a", -6, -3, 0.0],
      [PASS[0], "pop_soft_1", -17, 0, -0.35], [PASS[1], "pop_soft_2", -16, 2, -0.15],
      [T["land"] - 0.02, "pop_soft_1", -14, 5, 0.0],
      [S["open"] - 0.03, "word_flick", -19, -1, -0.1],
      [T["click"], "click_soft", -7, 0, 0.05],
      [T["morph"] + 0.02, "whoosh_soft_a", -7, 2, 0.0], [T["morph"] + 0.40, "snap_soft", -11, -2, 0.0],
      [T["morph"] + 0.50, "pop_soft_2", -17, 4, 0.3],
      [T["type0"], "typing_soft", 12, 0, -0.05, round(T["type1"] - T["type0"] + 0.06, 2)],
      [T["sclick"] - 0.42, "whoosh_soft_a", -14, 5, 0.3],
      [T["sclick"], "click_soft", -7, 2, 0.3],
      [T["cond"] + 0.02, "whoosh_soft_a", -8, -1, 0.0], [T["cond"] + 0.30, "snap_soft", -12, 1, 0.0],
      [T["fan"] + 0.12, "pop_soft_1", -17, 3, 0.0]]
for i, tk in enumerate(TICK):
    EV.append([tk, "click_soft", -13 - (0 if i < 3 else 1), [3, 5, 7, 10][i], [-.2, .15, -.1, .1][i]])
    EV.append([tk + 0.01, ["pop_soft_2", "pop_soft_1"][i % 2], -19, [1, 3, 5, 8][i], [.2, -.15, .1, -.1][i]])
EV += [[T["rot0"] + 0.1, "whoosh_soft_a", -13, 4, -0.2],
       [T["coll"], "whoosh_soft_a", -10, 1, 0.0],
       [T["pubm"] + 0.30, "snap_soft", -11, -1, 0.0],
       [T["pclick"] - 0.45, "whoosh_soft_a", -15, 6, 0.3],
       [T["pclick"], "click_soft", -7, -1, 0.15],
       [T["live"] + 0.10, "ping_done", -10, 0, 0.0], [T["live"] + 0.16, "pop_soft_1", -15, 4, -0.1],
       [T["url"], "pop_soft_2", -17, 6, 0.0],
       [T["url"] + 0.45, "word_flick", -21, 4, 0.2],
       [T["endm"], "whoosh_soft_a", -7, -3, 0.0], [T["endm"] + 0.40, "snap_soft", -10, -3, 0.0], [T["endm"] + 0.44, "pop_soft_1", -15, -4, 0.0],
       [T["sweep"], "word_flick", -18, 5, 0.2], [T["sweep"] + 0.08, "ping_done", -17, 7, 0.0]]
EW = ["From", "prompt", "to", "live", "site."]
EWT = [round(T["ew"] + i * 0.15, 3) for i in range(5)]
for i, t in enumerate(EWT):
    EV.append([t - 0.02, "word_flick", -19 + (2 if i == 4 else 0), [0, 2, 3, 5, 7][i], [-.3, -.15, 0, .15, .3][i]])
EV.append([DUR - 1.15, "pop_soft_2", -21, 9, 0.0])
EV.sort(key=lambda e: e[0])
(HERE / "sound").mkdir(exist_ok=True)
(HERE / "sound/plan.json").write_text(json.dumps({"dur": DUR, "music": "t2", "music_start": 20.0, "music_lufs": -26, "vo": "vo.mp3", "T": T, "words": W, "events": EV,
                                                  "sfx_dir": str(HERE.parents[2] / "sound/library")}, indent=1))
# motion QA samples (cursor speed continuity, carousel phase) at 120 Hz
ts = np.arange(0, DUR, 1 / 120)
cp = np.array([cur(t) for t in ts]); sp = np.hypot(*np.diff(cp, axis=0).T) * 120
ph = np.array([4 * EE((t - T["rot0"]) / ROT) for t in ts]); pv = np.diff(ph) * 120
(HERE / "qa_motion.json").write_text(json.dumps({"cursor_max_speed_px_s": round(float(sp.max()), 1), "cursor_max_accel_px_s2": round(float(np.abs(np.diff(sp)).max() * 120), 1),
                                                 "carousel_max_speed_chips_s": round(float(pv.max()), 3), "carousel_max_accel": round(float(np.abs(np.diff(pv)).max() * 120), 2)}))

# ------------------------------------------------------------ markup (v4 look)
import build_stills_v4 as V4   # noqa: E402  (re-uses the approved CSS / icons / cursor; also rewrites frames/v4/index.html, harmless)

ARROW = V4.ARROW.format(s=40)
LI = V4.LI
NAMES = ["Structure", "Sections", "Copy", "CMS", "SEO"]


def chipc(name):
    ic = (f'<span class="ci"><svg viewBox="0 0 24 24" width="60" height="60" fill="none" stroke="#5B6B85" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{LI[name]}</svg>'
          f'<svg class="cib" viewBox="0 0 24 24" width="60" height="60" fill="none" stroke="{BLUE}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{LI[name]}</svg></span>')
    return f'{ic}<span class="cn">{name}</span>'


dock_icons = "".join(f'<div class="dic" id="dic{i}">{"<i class=hole id=hole></i><img id=dimg src=assets/framer_icon_3d.png alt>" if k == "framer" else V4.gicon(k)}</div>' for i, k in enumerate(ICONS))
specks = "".join(f'<i class="speck" id="sp{j}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>'
                 for j, (x, y, s, o) in enumerate([(190, 540, 26, .75), (920, 1620, 40, .7), (980, 450, 16, .8), (300, 1500, 54, .55), (680, 1740, 22, .8), (130, 1220, 18, .7), (800, 1380, 30, .6)]))
curhtml = V4.cursor(0, 0, 1.0, -8).replace('<div class="cur" style="left:-8px;top:-6px;transform:rotate(-8deg) scale(1.0);">', '<div id="curp"><div class="cur" id="cur" style="left:-8px;top:-6px">') + "</div>"
assert 'id="curp"' in curhtml


def kin(i, y, words):
    return f'<div class="kin" id="k{i}" style="top:{y}px">' + " ".join(f'<span id="k{i}w{j}" class="{c}">{w}</span>' for j, (w, c) in enumerate(words)) + "</div>"


BODY = f'''<div id="stage">
<div class="bg"><i class="b1" id="b1"></i><i class="b2" id="b2"></i><i class="b3" id="b3"></i></div>
<div class="pglow" id="pglow" style="top:900px"></div><div class="fgblob" id="fgb"></div>{specks}
{kin(1, 540, [("Open", ""), ("Framer.", "acc")])}
{kin(2, 700, [("Describe", ""), ("your", ""), ("site.", "acc")])}
{kin(3, 470, [("Agents", ""), ("build", "acc"), ("it.", "")])}
{kin(4, 760, [("Live", ""), ("in", ""), ("seconds.", "acc")])}
<div id="poolw"><div class="pool" id="pool" style="left:160px;top:0;width:760px;background:radial-gradient(closest-side,rgba(255,255,255,.9),rgba(255,255,255,0))"></div>
<div class="pool" id="poolg" style="left:220px;top:0;width:640px;background:radial-gradient(closest-side,rgba(190,245,215,.9),rgba(190,245,215,0))"></div>
<div class="pool2" id="pool2" style="left:266px;top:40px;width:548px"></div></div>
<div id="dockw"><div class="dockshadow" id="dsh" style="top:{DB - 20}px"></div><div class="dockbar" id="dbar" style="top:{DB - BASE - 2 * PAD}px;height:{BASE + 2 * PAD}px"></div>{dock_icons}<i class="ddot" id="ddot" style="top:{DB - 15}px"></i></div>
<div id="chips">{"".join(f'<div class="chip" id="chip{k}" style="top:{CHIP["t"]}px"><i class="cf"></i>{chipc(n)}</div>' for k, n in enumerate(NAMES))}</div>
<div class="pubglow" id="pubglow"></div>
<div id="hw"><i class="sh" id="shI"></i><i class="sh" id="shP"></i><i class="sh" id="shD"></i><i class="sh" id="shL"></i>
 <div id="hero"><i class="fl" id="fDark"></i><i class="fl" id="fGlass"></i><i class="fl" id="fPub"></i><i class="fl" id="fLive"></i><i id="wipe"></i>
  <img id="hic" src="assets/framer_icon_3d.png" alt=""><img id="hic2" src="assets/framer_icon_3d.png" alt="">
  <div id="pc"><div class="ptxt"><span id="typed"></span><span class="car" id="caret"></span></div><span class="send" id="send"><i id="sendb"></i>{ARROW}</span></div>
  <div class="chipc" id="hc0">{chipc("Structure")}</div><div class="chipc" id="hc4">{chipc("SEO")}</div>
  <div id="plb">Publish</div><div id="lvb"><s id="dot"><b id="dotr"></b></s><span>Live</span></div>
  <i class="psheen" id="sheen"></i></div></div>
<div class="url" id="url">emberroast.framer.website</div>
<div class="eshadow" id="eshadow"></div><div class="eicon" id="eicon"><img src="assets/framer_icon_3d.png" alt=""><i class="esweep" id="esweep"></i></div>
<div class="eline" id="eline">{" ".join(f'<span id="ew{i}"{" class=acc" if i > 2 else ""}>{w}</span>' for i, w in enumerate(EW))}</div>
<div class="disc" id="disc">Unofficial spec ad · not affiliated with Framer</div>
<div class="tap" id="tap"></div><div class="tap" id="tapw"></div>
{curhtml}
</div><div class="vig"></div>{V4.GRAIN}'''

CSS = V4.CSS + f"""
#stage{{position:absolute;inset:0;transform-origin:50% 50%}}
.bg i{{will-change:transform}} .kin{{font-size:112px}} .kin span{{opacity:0;will-change:transform,filter}}
#k3{{perspective:900px}} .acc{{padding:0 .04em 0.08em 0;margin-right:-.04em}}
#poolw{{position:absolute;left:0;top:1190px;width:1080px;height:0}} #poolg{{opacity:0}}
#dockw{{position:absolute;inset:0;transform-origin:540px 1100px}} .dic{{transform-origin:50% 60%}} .dic img,.dic .hole{{position:absolute;left:0;top:0}} #hole{{opacity:0}}
#curp{{position:absolute;left:0;top:0;width:0;height:0;z-index:9}} #cur{{transform:rotate(-8deg)}}
.tap{{opacity:0;box-shadow:inset 0 0 0 3px rgba(0,153,255,.6)}} #tapw{{box-shadow:inset 0 0 0 2px rgba(0,153,255,.35)}}
#chips{{position:absolute;inset:0;opacity:0}}
.chip{{will-change:transform}} .chip .cf{{position:absolute;inset:0;border-radius:inherit;background:linear-gradient(180deg,#fff,#F6FAFF);
 box-shadow:inset 0 0 0 1.5px #fff,inset 0 2px 0 #fff,0 2px 6px rgba(30,70,140,.10),0 22px 40px -18px rgba(0,153,255,.34),0 60px 100px -34px rgba(30,80,170,.5)}}
.chip .ci,.chip .cn{{opacity:var(--lo,1)}} .ci{{position:relative;width:60px;height:60px;flex:none;z-index:1}} .ci svg{{position:absolute;left:0;top:0}} .cn{{position:relative;z-index:1}}
.chipc{{position:absolute;inset:0;box-sizing:border-box;display:flex;align-items:center;gap:30px;padding:0 52px;font-size:80px;font-weight:500;letter-spacing:-.035em;color:{INK};opacity:0;white-space:nowrap}}
#hw{{position:absolute;opacity:0;transform-origin:50% 50%}}
#hw .sh{{position:absolute;inset:0;border-radius:inherit;opacity:0}}
#shI{{box-shadow:0 10px 14px rgba(15,45,110,.26),0 2px 3px rgba(15,45,110,.2)}}
#shP{{box-shadow:0 2px 6px rgba(30,70,140,.08),0 22px 40px -18px rgba(0,153,255,.30),0 60px 100px -34px rgba(30,80,170,.42)}}
#shD{{box-shadow:0 2px 6px rgba(30,70,140,.10),0 24px 44px -18px rgba(14,23,38,.45),0 60px 100px -34px rgba(30,80,170,.5)}}
#shL{{box-shadow:0 2px 6px rgba(30,70,140,.08),0 24px 44px -18px rgba(22,179,100,.42),0 60px 100px -34px rgba(30,80,170,.42)}}
#hero{{position:absolute;inset:0;border-radius:inherit;overflow:hidden}}
#hero .fl{{position:absolute;inset:0;border-radius:inherit;opacity:0}}
#fDark{{background:linear-gradient(180deg,#4B4C4A,#1B1C1C 55%,#111212)}}
#fGlass{{background:linear-gradient(180deg,#fff,rgba(255,255,255,.93));box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),inset 0 2px 0 #fff,inset 0 -3px 0 rgba(120,150,200,.10)}}
#fPub{{background:linear-gradient(180deg,#1E2A3D,#0B1322);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.14),inset 0 2px 0 rgba(255,255,255,.16)}}
#fLive{{background:linear-gradient(180deg,#fff,#F4FBF7);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95)}}
#wipe{{position:absolute;top:-10%;left:0;width:150px;height:120%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.9) 45%,rgba(190,245,215,.0));filter:blur(14px);opacity:0}}
#hic{{position:absolute;left:0;top:0;opacity:0}} #hic2{{position:absolute;left:50%;top:50%;height:100%;aspect-ratio:1;margin:0;transform:translate(-50%,-50%);opacity:0}}
#pc{{position:absolute;left:0;top:0;width:940px;height:170px;opacity:0}} #pc .ptxt{{position:absolute;left:152px;top:0;line-height:170px;flex:none}}
#pc .send{{position:absolute;right:30px;top:31px;overflow:hidden}} #sendb{{position:absolute;inset:0;border-radius:50%;background:linear-gradient(180deg,#22B0FF,#0A84FF);opacity:0}} #send svg{{position:relative}}
#plb{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:58px;font-weight:500;letter-spacing:-.03em;color:#fff;opacity:0}}
#lvb{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:24px;font-size:66px;font-weight:500;letter-spacing:-.035em;color:#0B7A3E;opacity:0}}
#dot{{position:relative;width:30px;height:30px;border-radius:50%;background:#16B364;box-shadow:0 0 0 10px rgba(22,179,100,.22),0 0 30px rgba(22,179,100,.6);text-decoration:none}}
#dotr{{position:absolute;inset:-4px;border-radius:50%;box-shadow:0 0 0 3px rgba(22,179,100,.5);opacity:0}}
#sheen{{opacity:0}} .pubglow{{opacity:0}} .url{{opacity:0}}
.eshadow,.eicon,.disc{{opacity:0}} .eline span{{display:inline-block;opacity:0}} .esweep{{background:none;overflow:hidden}}
.esweep:before{{content:"";position:absolute;inset:0;background:linear-gradient(112deg,rgba(255,255,255,0) 36%,rgba(255,255,255,.42) 48%,rgba(255,255,255,0) 60%);transform:translateX(var(--sx,-110%))}}
"""

JS = r"""
const T=__T__, CH=__CH__, Q=__Q__, DUR=__DUR__, SEGS=__SEGS__, PILL=__PILL__, CHIP=__CHIP__, PUB=__PUB__, LIVE=__LIVE__, END=__END__, EWT=__EWT__, W=__S__;
const BASE=__BASE__, MAXS=__MAXS__, GAP=__GAP__, PAD=__PAD__, SIG=__SIG__, DB=__DB__, FOC=__FOC__, ROT=__ROT__, AR=__AR__, BR=__BR__, CY=CHIP.t+CHIP.h/2;
const $=id=>document.getElementById(id);
const tl=gsap.timeline({paused:true});
const NI={immediateRender:false}; const F2=(s,f,t,at)=>tl.fromTo(s,f,Object.assign({},t,NI),at);
const SPR=(z,w,k)=>{const wd=w*Math.sqrt(1-z*z), x=t=>1-Math.exp(-z*w*t)*(Math.cos(wd*t)+z*w/wd*Math.sin(wd*t)), n=x(1); return t=>x(Math.pow(t,k))/n;};
const SP=SPR(.72,8,1.5), SPB=SPR(.62,9,1.5);
const cl=u=>Math.min(1,Math.max(0,u)), mj=u=>{u=cl(u);return u*u*u*(10-15*u+6*u*u)}, sm=u=>{u=cl(u);return u*u*(3-2*u)};
// ---------------- procedural motion = pure functions of time
function curAt(t){ let p=SEGS[0][2]; for(const [t0,t1,p0,c,p1] of SEGS){ if(t<t0)break; const u=mj((t-t0)/(t1-t0)); p=[0,1].map(k=>(1-u)*(1-u)*p0[k]+2*u*(1-u)*c[k]+u*u*p1[k]); }
  return [p[0]+2.5*Math.sin(1.7*t), p[1]+3*Math.sin(2.3*t+1)]; }
function dockAt(t){ const c=curAt(Math.min(t,T.click)), fx=c[0]-FOC, prox=sm((1345-c[1])/170)*(1-mj((t-T.morph)/.5)), n=5, bw=n*BASE+(n-1)*GAP; let sizes=[],tot=(n-1)*GAP;
  for(let i=0;i<n;i++){ const cx=540-bw/2+BASE/2+i*(BASE+GAP); const s=BASE+(MAXS-BASE)*Math.exp(-Math.pow((cx-fx)/SIG,2))*prox; sizes.push(s); tot+=s; }
  let x=540-tot/2; const r=[]; for(let i=0;i<n;i++){ r.push({l:x,t:DB-PAD-sizes[i],s:sizes[i]}); x+=sizes[i]+GAP; } return {r,tot}; }
function EE(u){ u=cl(u); const tot=1-AR/2-BR/2; let f; if(u<AR) f=u/2-AR/(2*Math.PI)*Math.sin(Math.PI*u/AR); else if(u<=1-BR) f=AR/2+(u-AR);
  else{ const v=1-u; f=AR/2+(1-AR-BR)+BR/2-(v/2-BR/(2*Math.PI)*Math.sin(Math.PI*v/BR)); } return f/tot; }
const dic=[0,1,2,3,4].map(i=>$('dic'+i)), chip=[0,1,2,3,4].map(i=>$('chip'+i)), curp=$('curp'), dbar=$('dbar'), dsh=$('dsh'), ddot=$('ddot');
const cfs=chip.map(c=>c.querySelector('.cf')), cibs=chip.map(c=>c.querySelector('.cib'));
const lerp=(a,b,f)=>Math.round(a+(b-a)*f);
function render(t){
  const c=curAt(t); curp.style.transform=`translate(${c[0].toFixed(2)}px,${c[1].toFixed(2)}px)`;
  if(t<T.morph+1.2){ const d=dockAt(t); d.r.forEach((q,i)=>{ const s=dic[i].style; s.left=q.l.toFixed(2)+'px'; s.top=q.t.toFixed(2)+'px'; s.width=s.height=q.s.toFixed(2)+'px'; });
    const bwid=d.tot+2*PAD; dbar.style.left=(540-bwid/2).toFixed(2)+'px'; dbar.style.width=bwid.toFixed(2)+'px'; dsh.style.left=(540-bwid/2+40).toFixed(2)+'px'; dsh.style.width=(bwid-80).toFixed(2)+'px';
    ddot.style.left=(d.r[2].l+d.r[2].s/2-5).toFixed(2)+'px'; }
  if(t>T.fan-.05 && t<T.pubm+.05){ const p=4*EE((t-T.rot0)/ROT), spread=Math.min(mj((t-T.fan)/.4), 1-mj((t-T.coll)/.2)), top=Math.round(p), lo=sm((spread-.55)/.4);
    for(let k=0;k<5;k++){ const a=(k-p)*34*spread, r=a*Math.PI/180, z=Math.max(0,Math.cos(r)), s=chip[k].style;
      if(Math.abs(a)>89){ s.opacity=0; continue; }
      const f=sm(1.15-Math.abs(k-p)*34/18), sc=.56+.44*Math.pow(z,1.6), op=cl(.12+.88*Math.pow(z,2.2))*(k===top?1:sm(spread*1.6)); s.setProperty('--lo',k===top?1:lo.toFixed(3));
      s.opacity=op.toFixed(3); s.zIndex=(k===top?200:Math.round(z*100)-Math.abs(k-top)); s.filter=`blur(${((1-z)*9).toFixed(2)}px)`;
      s.transform=`translateY(${(Math.sin(r)*280).toFixed(2)}px) perspective(1100px) rotateX(${(-a*.9).toFixed(2)}deg) scale(${sc.toFixed(4)})`;
      s.color=`rgb(${lerp(59,14,f)},${lerp(74,23,f)},${lerp(99,38,f)})`; cfs[k].style.opacity=f.toFixed(3); cibs[k].style.opacity=f.toFixed(3); } }
}
const proxy={_t:0}; Object.defineProperty(proxy,'t',{get(){return this._t},set(v){this._t=v;render(v)}});
tl.fromTo(proxy,{t:0},{t:DUR,duration:DUR,ease:'none'},0);
// ---------------- background: continuous drift (never still)
const drift=(id,dx,dy,ds,dur)=>{ for(let k=0;k<Math.ceil(DUR/dur)+1;k++){ const s=k%2?-1:1; const a=k?-s:0; F2(id,{x:a*dx,y:a*dy,scale:1+a*ds},{x:s*dx,y:s*dy,scale:1+s*ds,duration:k?dur:dur*.5,ease:k?'sine.inOut':'sine.out'},k?dur*.5+(k-1)*dur:0); } };
drift('#b1',70,-40,.06,3.4); drift('#b2',-90,36,.08,4.1); drift('#b3',80,-46,.07,3.7); drift('#fgb',60,-30,.05,3.1);
[0,1,2,3,4,5,6].forEach(j=>{ F2('#sp'+j,{y:0},{y:-(90+j*26),duration:DUR,ease:'none'},0); F2('#sp'+j,{x:-14},{x:14,duration:2.2+j*.3,ease:'sine.inOut',yoyo:true,repeat:Math.ceil(DUR/2.2)},0); });
F2('#stage',{scale:1.0},{scale:1.03,duration:DUR,ease:'sine.inOut'},0);
// light pool follows the hero through the film
const pool=(top,w,at,d)=>{ tl.to('#poolw',{top:top,duration:d,ease:'power2.inOut'},at); tl.to('#poolw',{scaleX:w/760,duration:d,ease:'power2.inOut'},at); };
tl.set('#poolw',{top:1190,scaleX:1,transformOrigin:'540px 0'},0);
F2('#poolw',{opacity:0},{opacity:1,duration:.9,ease:'power2.out'},0);
pool(1090,820,T.morph,.7); pool(1130,700,T.cond,.7); pool(1150,640,T.coll,.8); pool(1000,520,T.endm,.8);
tl.to('#pglow',{top:880,duration:1,ease:'sine.inOut'},T.morph); tl.to('#pglow',{top:860,duration:1,ease:'sine.inOut'},T.cond); tl.to('#pglow',{top:900,duration:1,ease:'sine.inOut'},T.coll); tl.to('#pglow',{top:700,duration:1,ease:'power2.inOut'},T.endm);
// ---------------- kinetic lines: word by word on her words, each line its own treatment, one flow
const wIn=(id,from,at,d)=>F2(id,Object.assign({opacity:0},from),{opacity:1,x:0,y:0,scale:1,rotationX:0,filter:'blur(0px)',letterSpacing:'0em',duration:d||.55,ease:'expo.out'},at-.05);
const lOut=(id,to,at,d)=>tl.to(id+' span',Object.assign({opacity:0,duration:d||.32,ease:'power2.in',stagger:.035},to),at);
const life=(id,a,b)=>F2(id,{y:0},{y:-12,duration:b-a+.4,ease:'sine.inOut'},a);
// 1 rises from below
wIn('#k1w0',{y:60,filter:'blur(14px)'},W.open); wIn('#k1w1',{y:60,filter:'blur(14px)'},W.framer,.6); life('#k1',W.open,T.morph);
lOut('#k1',{y:-50,filter:'blur(12px)'},W.describe-.3,.26);
// 2 slides in from the left (follows the pill opening sideways)
['#k2w0','#k2w1','#k2w2'].forEach((w,i)=>wIn(w,{x:-90,filter:'blur(14px)'},[W.describe,W.your,W.site][i])); life('#k2',W.describe,T.cond);
lOut('#k2',{x:70,filter:'blur(12px)'},T.cond-.06,.28);
// 3 tips in from above like the chips on the drum
['#k3w0','#k3w1','#k3w2'].forEach((w,i)=>wIn(w,{y:-46,rotationX:70,filter:'blur(12px)'},[W.agents,W.build,W.it][i],.6)); life('#k3',W.agents,T.coll);
lOut('#k3',{y:40,rotationX:-60,filter:'blur(10px)'},T.coll+.02,.3);
// 4 focus pull (scale down out of blur)
['#k4w0','#k4w1','#k4w2'].forEach((w,i)=>wIn(w,{scale:1.22,filter:'blur(18px)'},[W.live,W.in,W.seconds][i],.6)); life('#k4',W.live,T.endm);
lOut('#k4',{scale:.92,y:-30,filter:'blur(12px)'},T.endm-.08,.3);
// ---------------- 1 dock rises, cursor glides over it (magnification is procedural), click
F2('#dockw',{y:300,opacity:0,scale:.92,filter:'blur(10px)'},{y:0,opacity:1,scale:1,filter:'blur(0px)',duration:1.0,ease:'expo.out'},T.rise);
F2('#cur',{opacity:0},{opacity:1,duration:.3,ease:'power1.out'},T.curIn);
const ring=(at,x,y,col)=>{ tl.set('#tap',{left:x-46,top:y-46,boxShadow:`inset 0 0 0 3px rgba(${col},.6)`},at-.1); tl.set('#tapw',{left:x-46,top:y-46,boxShadow:`inset 0 0 0 2px rgba(${col},.4)`},at-.1);
  F2('#tap',{opacity:.9,scale:.4},{opacity:0,scale:1.25,duration:.4,ease:'power2.out'},at); F2('#tapw',{opacity:.7,scale:.5},{opacity:0,scale:2.3,duration:.6,ease:'expo.out'},at+.03); };
const press=(at)=>{ F2('#cur',{scale:1},{scale:.9,duration:.09,ease:'sine.inOut'},at-.06); F2('#cur',{scale:.9},{scale:1,duration:.32,ease:SP},at+.05);
  F2('#cur .curshadow',{opacity:1,x:22,y:30},{opacity:.55,x:10,y:14,duration:.09,ease:'sine.inOut'},at-.06); F2('#cur .curshadow',{opacity:.55,x:10,y:14},{opacity:1,x:22,y:30,duration:.3,ease:'power2.out'},at+.05); };
tl.set('#cur',{transformOrigin:'8px 6px',rotation:-8},0);
press(T.click); ring(T.click,SEGS[0][4][0],SEGS[0][4][1],'0,153,255');
F2('#dic2',{scale:1,filter:'brightness(1)'},{scale:.93,filter:'brightness(.88)',duration:.09,ease:'sine.inOut'},T.click-.04);
F2('#dic2',{scale:.93,filter:'brightness(.88)'},{scale:1,filter:'brightness(1)',duration:.13,ease:'sine.out'},T.click+.05);
// ---------------- 2 icon -> prompt pill: shape first, radius +40 ms, fill crossfade +80 ms, icon slides to the left slot; dock sinks
const IR=dockAt(T.morph).r[2], ICO={l:IR.l,t:IR.t,w:IR.s,h:IR.s,r:IR.s*.225};
const g=o=>({left:o.l,top:o.t,width:o.w,height:o.h}), M=T.morph, MD=.62;
tl.set('#hw',Object.assign(g(ICO),{borderRadius:ICO.r}),0); tl.set(['#fGlass','#shI'],{opacity:1},0); tl.set('#caret',{opacity:0},0); tl.set('#hic',{opacity:1,left:0,top:0,width:ICO.w,height:ICO.w},0);
tl.set('#hw',{opacity:1},M); tl.set('#dimg',{opacity:0},M); tl.set('#hole',{opacity:1},M);
F2('#hw',g(ICO),Object.assign(g(PILL),{duration:MD,ease:SP}),M);
F2('#hw',{borderRadius:ICO.r},{borderRadius:PILL.r,duration:MD,ease:SP},M+.04);
F2('#hic',{left:0,top:0,width:ICO.w,height:ICO.w},{left:34,top:39,width:92,height:92,duration:MD,ease:'expo.inOut'},M);
F2('#shP',{opacity:0},{opacity:1,duration:.4,ease:'power2.inOut'},M+.08); F2('#shI',{opacity:1},{opacity:0,duration:.3},M+.08);
F2('#hw',{y:0},{y:-10,duration:.22,ease:'sine.inOut',yoyo:true,repeat:1},M+.02);
F2('#dockw',{y:0,opacity:1,scale:1,filter:'blur(0px)'},{y:210,opacity:0,scale:.93,filter:'blur(9px)',duration:.62,ease:'power2.inOut'},M+.02);
tl.set('#pc',{opacity:1},M+.2); F2('#send',{scale:.4,opacity:0},{scale:1,opacity:1,duration:.5,ease:SPB},M+.3);
F2('#caret',{opacity:0,scaleY:.3},{opacity:1,scaleY:1,duration:.25,ease:'power2.out'},M+.34);
F2('#sheen',{xPercent:-120,opacity:.6},{xPercent:330,opacity:.6,duration:.9,ease:'power2.inOut'},M+.3); tl.set('#sheen',{opacity:0},M+1.2);
// typing: one span per char
$('typed').innerHTML=Q.split('').map((c,i)=>`<span class="c${i}" style="display:none">${c===' '?'&nbsp;':c}</span>`).join('');
CH.forEach((ct,i)=>{ tl.set(`.c${i}`,{display:'inline'},ct); F2(`.c${i}`,{opacity:0},{opacity:1,duration:.07,ease:'power1.out'},ct); });
for(let k=0;k<12;k++){ const b=T.type1+.08+k*.5; if(b<T.cond){ tl.set('#caret',{opacity:.15},b); tl.set('#caret',{opacity:1},b+.22); } }
F2('#hw',{scale:1},{scale:1.012,duration:(T.sclick-M-MD)/2,ease:'sine.inOut',yoyo:true,repeat:1},M+MD);
// send click
press(T.sclick); ring(T.sclick,926,1015,'0,153,255');
F2('#send',{scale:1},{scale:.9,duration:.09,ease:'sine.inOut'},T.sclick-.04); F2('#send',{scale:.9},{scale:1,duration:.3,ease:SP},T.sclick+.05);
F2('#sendb',{opacity:0},{opacity:1,duration:.1,ease:'power1.out'},T.sclick-.02);
// ---------------- 3 pill condenses into the front chip, carousel fans out and turns (procedural)
const C=T.cond, CD=.36;
F2('#pc',{opacity:1,x:0,filter:'blur(0px)'},{opacity:0,x:60,filter:'blur(10px)',duration:.16,ease:'power2.in'},C-.02);
F2('#hic',{opacity:1,scale:1},{opacity:0,scale:.7,duration:.18,ease:'power2.in'},C);
F2('#hw',g(PILL),Object.assign(g(CHIP),{duration:CD,ease:SP}),C); F2('#hw',{borderRadius:PILL.r},{borderRadius:CHIP.r,duration:CD,ease:SP},C+.04);
F2('#hc0',{opacity:0,y:26,filter:'blur(10px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.24,ease:'power2.out'},C+.14);
tl.set('#chips',{opacity:1},T.fan); tl.set('#hw',{opacity:0},T.fan);
F2('#chips',{y:0},{y:-8,duration:(T.coll-T.fan)/2,ease:'sine.inOut',yoyo:true,repeat:1},T.fan);
// ---------------- 4 carousel collapses behind the last chip -> Publish pill -> click -> Live
const P=T.pubm, PD=.38;
tl.set('#hw',Object.assign(g(CHIP),{borderRadius:CHIP.r,opacity:1,scale:1,y:0}),P); tl.set('#hc0',{opacity:0},P-.2); tl.set('#hc4',{opacity:1},P-.2); tl.set('#chips',{opacity:0},P);
F2('#hc4',{opacity:1,scale:1},{opacity:0,scale:.9,duration:.2,ease:'power2.in'},P+.02);
F2('#hw',g(CHIP),Object.assign(g(PUB),{duration:PD,ease:SP}),P); F2('#hw',{borderRadius:CHIP.r},{borderRadius:PUB.r,duration:PD,ease:SP},P+.04);
F2('#fPub',{clipPath:'circle(0% at 50% 50%)',opacity:1},{clipPath:'circle(85% at 50% 50%)',opacity:1,duration:.32,ease:'power2.inOut'},P+.02); F2('#shD',{opacity:0},{opacity:1,duration:.3},P+.08); tl.to('#shP',{opacity:0,duration:.3},P+.08);
F2('#plb',{opacity:0,scale:.8},{opacity:1,scale:1,duration:.24,ease:'power2.out'},P+.08);
press(T.pclick); ring(T.pclick,SEGS[4][4][0]-14,SEGS[4][4][1]-16,'22,179,100');
F2('#hw',{scale:1},{scale:.94,duration:.1,ease:'sine.inOut'},T.pclick-.04); F2('#hw',{scale:.94},{scale:1,duration:.4,ease:SP},T.pclick+.06);
const L=T.live;
F2('#fLive',{clipPath:'inset(0% 100% 0% 0%)',opacity:1},{clipPath:'inset(0% 0% 0% 0%)',opacity:1,duration:.42,ease:'power2.inOut'},L);
F2('#wipe',{x:-150,opacity:1},{x:520,opacity:1,duration:.42,ease:'power2.inOut'},L); tl.set('#wipe',{opacity:0},L+.43);
F2('#plb',{opacity:1,x:0,filter:'blur(0px)'},{opacity:0,x:50,filter:'blur(8px)',duration:.24,ease:'power2.in'},L);
F2('#lvb',{opacity:0,x:-46,filter:'blur(8px)'},{opacity:1,x:0,filter:'blur(0px)',duration:.4,ease:'expo.out'},L+.16);
F2('#hw',g(PUB),Object.assign(g(LIVE),{duration:.5,ease:SPB}),L+.1);
F2('#shL',{opacity:0},{opacity:1,duration:.4},L+.1); tl.to('#shD',{opacity:0,duration:.4},L+.1);
F2('#pubglow',{opacity:0,scale:.7},{opacity:1,scale:1,duration:.6,ease:'power2.out'},L+.1); F2('#poolg',{opacity:0},{opacity:1,duration:.6,ease:'power2.out'},L+.1);
F2('#dot',{scale:.3},{scale:1,duration:.45,ease:SPB},L+.2);
for(let k=0;k<6;k++){ const b=L+.45+k*.62; if(b<T.endm-.1) F2('#dotr',{opacity:.9,scale:1},{opacity:0,scale:2.6,duration:.6,ease:'power2.out'},b); }
F2('#url',{opacity:0,y:26,filter:'blur(8px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.5,ease:'expo.out'},T.url);
F2('#hw',{y:0},{y:-8,duration:Math.max(.3,(T.endm-L-.6)/2),ease:'sine.inOut',yoyo:true,repeat:1},L+.6);
tl.to('#cur',{opacity:0,duration:.5,ease:'power1.in'},L+.9);
// ---------------- 5 Live pill -> Framer icon (unchanged PNG), sweep, end line, disclaimer
const E=T.endm, ED=.62;
F2('#lvb',{opacity:1,scale:1,filter:'blur(0px)'},{opacity:0,scale:.7,filter:'blur(8px)',duration:.18,ease:'power2.in'},E);
tl.to('#url',{opacity:0,y:-20,filter:'blur(8px)',duration:.25,ease:'power2.in'},E-.04);
tl.to(['#pubglow','#poolg'],{opacity:0,duration:.5,ease:'power2.inOut'},E);
F2('#hw',g(LIVE),Object.assign(g(END),{duration:ED,ease:SPB}),E); F2('#hw',{borderRadius:LIVE.r},{borderRadius:END.r,duration:ED,ease:SPB},E+.04);
tl.set('#fDark',{opacity:0},E-.1); tl.to('#fDark',{opacity:1,duration:.3,ease:'power2.inOut'},E+.08);
tl.to('#shL',{opacity:0,duration:.3},E+.08); tl.to('#shI',{opacity:1,duration:.3},E+.2);
F2('#hic2',{opacity:0},{opacity:1,duration:.26,ease:'power2.out'},E+.22);
F2('#eshadow',{opacity:0,scaleX:.6},{opacity:1,scaleX:1,duration:.6,ease:'power2.out'},E+.2);
tl.set('#eicon',{opacity:1},E+ED); tl.to('#hw',{opacity:0,duration:.12},E+ED);
F2('#eicon',{y:0,scale:1},{y:-10,scale:1.025,duration:(DUR-E-ED)/2,ease:'sine.inOut',yoyo:true,repeat:1},E+ED);
F2('#esweep',{'--sx':'-110%'},{'--sx':'110%',duration:.7,ease:'power2.inOut'},T.sweep);
EWT.forEach((t,i)=>F2('#ew'+i,{opacity:0,y:34,filter:'blur(12px)'},{opacity:1,y:0,filter:'blur(0px)',duration:.6,ease:'power3.out'},t-.05));
F2('#eline',{y:0},{y:-8,duration:DUR-EWT[0],ease:'sine.inOut'},EWT[0]);
F2('#disc',{opacity:0},{opacity:1,duration:.5,ease:'power2.out'},T.disc);
tl.to({},{duration:0.001},DUR-0.001);
window.__timelines=window.__timelines||{}; window.__timelines['main']=tl; tl.seek(0); render(0);
"""
rep = {"T": T, "CH": CHAR_T, "Q": Q, "DUR": DUR, "SEGS": SEGS, "PILL": PILL, "CHIP": CHIP, "PUB": PUB, "LIVE": LIVE, "END": END, "EWT": EWT, "S": S,
       "BASE": BASE, "MAXS": MAXS, "GAP": GAP, "PAD": PAD, "SIG": SIG, "DB": DB, "FOC": FOC, "ROT": ROT, "AR": AR, "BR": BR}
for k, v in rep.items():
    JS = JS.replace(f"__{k}__", json.dumps(v))
html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="position:absolute;inset:0">{BODY}</div>'
        f'</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok dur", DUR)
print("T", json.dumps(T))
print("words", [(w["w"], w["s"], w["e"]) for w in W])
print("qa", (HERE / "qa_motion.json").read_text())
