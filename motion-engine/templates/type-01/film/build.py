"""Spotify · Kinetic Type · template #5 — film (unofficial spec ad). Look = approved stills v2 (frames/build_stills_v2.py).
python3 build.py   -> index.html (+ assets/vo.mp3, sound/plan.json)
VO: Lily (ElevenLabs): "Music for every mood. Podcasts for every question. Audiobooks for every commute. 777 million
people already pressed play. Now it's your turn."  Fact: 777 million MAUs (Spotify Q2 2026 earnings).
Text-only film: the text IS the voiceover, every word becomes readable on its spoken word. Dark ground, drifting green
aurora, white type, three highlight treatments: (a) white->green glow word, (b) green marker pill wiping behind the word,
(c) outline -> green fill from the bottom.  Logo = assets/spotify_app_logo.svg (Jan-supplied, UNCHANGED, only scaled).
Procedural motion (aurora, the big "Music", pills, typing + caret) is a pure function of time driven by a proxy tween
(seek-safe); everything else is plain GSAP tweens on one paused timeline.
"""
import json, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
A = HERE / "assets"
GRN = "linear-gradient(100deg,#1ED760 0%,#19C37A 60%,#17B890 100%)"
GA = "linear-gradient(95deg,#FFFFFF 0%,#C9F7D8 22%,#4BE283 60%,#1ED760 100%)"

# ------------------------------------------------------------ VO: used as delivered (pauses already 0.15-0.17 s);
# lead-in V0, and the pause after "play." is opened from 0.08 to 0.25 s so the hit can land.
V0, CUT, GAP = 0.35, 9.58, 0.17
vw = json.loads((A / "vo_raw.json").read_text()); vw = vw["words"] if isinstance(vw, dict) else vw
assert len(vw) == 24, len(vw)
SRV = 44100
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SRV), "-"], capture_output=True).stdout
au = np.frombuffer(raw, np.int16).astype(float) / 32768
k = int(CUT * SRV); f = int(0.02 * SRV)
p1, p2 = au[:k].copy(), au[k:].copy(); p1[-f:] *= np.linspace(1, 0, f); p2[:f] *= np.linspace(0, 1, f)
vo = np.concatenate([np.zeros(int(V0 * SRV)), p1, np.zeros(int(GAP * SRV)), p2, np.zeros(SRV * 3)])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SRV), "-ac", "1", "-i", "-", "-b:a", "192k", str(A / "vo.mp3")],
               input=(np.clip(vo, -1, 1) * 32767).astype("<i2").tobytes(), check=True)
W = []
for x in vw:
    sh = V0 + (GAP if x["start"] >= CUT else 0)
    W.append({"w": x["word"], "s": round(x["start"] + sh, 3), "e": round(x["end"] + sh, 3)})
s = [w["s"] for w in W]
(MUSIC, FOR1, EVERY1, MOOD, PODC, FOR2, EVERY2, QUEST, AUDIO, FOR3, EVERY3, COMM, SEVEN, HUND, SEVENTY, MILL, PEOPLE, ALREADY, PRESSED,
 PLAY, NOW, ITS, YOUR, TURN) = s
T = {"d1": SEVEN, "d2": SEVENTY, "d3": round(SEVENTY + 0.40, 3),      # "seven hundred" / "seventy" / "-seven"
     "aOut": round(PODC - 0.21, 3), "bOut": round(AUDIO - 0.12, 3), "cOut": round(SEVEN - 0.24, 3), "dOut": round(PLAY - 0.11, 3),
     "eOut": round(NOW - 0.27, 3), "pillQ": round(QUEST + 0.10, 3), "pillT": round(W[-1]["e"] - 0.10, 3)}
T["logo"] = round(T["pillT"] + 0.30, 3); T["disc"] = round(T["logo"] + 0.15, 3)
DUR = round(T["logo"] + 1.35, 2)
LEAD, RD = 0.08, 0.26   # word reveal: starts LEAD before the spoken word, RD long -> ~70 % there on the word, done 2 frames later

# typing schedule for "Now it's" / "your turn."
TY = []
for word, t0 in (("Now", NOW), (" it’s", ITS), ("your", YOUR), (" turn.", TURN)):
    for i, c in enumerate(word): TY.append(round(t0 - 0.06 + i * 0.03, 3))

# ------------------------------------------------------------ music: t3 (89 bpm, dark/rhythmic). A beat is put exactly on "play.";
# the sentence starts then fall within a few hundredths of the 8th-note grid.
B = np.array(json.loads((HERE.parents[3] / "video/public/music/beats.json").read_text())["t3"]["beats"])
bi = int(np.searchsorted(B, 139.78 + PLAY)) ; MSTART = round(float(B[bi] - PLAY) + 0.045, 3)   # 45 ms compromise: sentence starts and "play." all within ~0.06 s of the grid
grid = np.sort(np.concatenate([B, (B[:-1] + B[1:]) / 2])) - MSTART
BEATQA = [(n, round(t, 2), round(float(t - grid[np.abs(grid - t).argmin()]), 3)) for n, t in (("Music", MUSIC), ("Podcasts", PODC), ("Audiobooks", AUDIO), ("Seven", SEVEN), ("play", PLAY), ("Now", NOW))]
PULSE = [round(float(b - MSTART), 3) for b in B if PLAY - 0.01 <= b - MSTART <= DUR]   # glow pulses from "play." on

# ------------------------------------------------------------ sound plan (approved samples only)
EV = [[0.02, "whoosh_soft_a", -7, -3, 0.0], [MUSIC - 0.03, "pop_soft_1", -15, -4, 0.0]]
for i, t in enumerate(s):
    if i in (0, 12, 13, 14, 19) or i >= 20: continue
    EV.append([t - 0.03, "word_flick", -20, [0, 2, 3, 5, -1, 1, 3, 5, -2, 0, 2, 4, 0, 0, 0, 2, 3, 5, 7][i], [-.3, -.1, .1, 0][i % 4]])
EV += [[MOOD + 0.12, "pop_soft_2", -14, 5, 0.0],
       [T["aOut"], "whoosh_soft_a", -10, 1, -0.2],
       [T["pillQ"], "whoosh_soft_a", -15, 7, 0.2], [T["pillQ"] + 0.30, "pop_soft_1", -13, 3, 0.2],
       [T["bOut"], "whoosh_soft_a", -9, -1, 0.25],
       [COMM - 0.15, "whoosh_soft_a", -13, 6, 0.3], [COMM + 0.22, "pop_soft_2", -13, 4, 0.2],
       [T["cOut"], "whoosh_soft_a", -10, 2, 0.0]]
for i, k_ in enumerate(("d1", "d2", "d3")):
    EV.append([T[k_], "click_soft", -8, [0, 2, 4][i], [-.3, 0, .3][i]])
    EV.append([T[k_] + 0.34, "pop_soft_1", -16, [3, 5, 7][i], [-.3, 0, .3][i]])
for t in np.arange(SEVEN + 0.10, T["d3"] - 0.05, 0.085):       # odometer roll ticks
    EV.append([round(float(t), 3), "click_soft", -19, 9, 0.15])
EV += [[T["dOut"] - 0.10, "whoosh_soft_a", -6, -2, 0.0],
       [PLAY - 0.01, "snap_soft", -6, -4, 0.0], [PLAY, "pop_soft_1", -7, -7, 0.0], [PLAY + 0.01, "click_soft", -6, -5, 0.0],
       [PLAY + 0.04, "ping_done", -13, -5, 0.0], [PULSE[1] if len(PULSE) > 1 else PLAY + 0.34, "pop_soft_2", -13, 0, 0.0],
       [T["eOut"], "whoosh_soft_a", -10, 3, 0.0],
       [NOW - 0.05, "typing_soft", 12, 0, 0.0, round(TY[-1] - NOW + 0.14, 2)],
       [T["pillT"], "whoosh_soft_a", -14, 7, 0.0], [T["pillT"] + 0.32, "pop_soft_1", -12, 2, 0.0],
       [T["logo"] + 0.02, "whoosh_soft_a", -15, 4, 0.0], [T["logo"] + 0.22, "ping_done", -11, 0, 0.0], [T["logo"] + 0.24, "pop_soft_2", -15, -3, 0.0],
       [DUR - 0.55, "word_flick", -23, 7, 0.0]]
EV.sort(key=lambda e: e[0])
(HERE / "sound").mkdir(exist_ok=True)
(HERE / "sound/plan.json").write_text(json.dumps({"dur": DUR, "music": "t3", "music_start": MSTART, "music_lufs": -21, "vo": "vo.mp3", "T": T, "words": W, "TY": TY,
                                                  "beatqa": BEATQA, "pulse": PULSE, "events": EV, "sfx_dir": str(HERE.parents[2] / "sound/library")}, indent=1))

# ------------------------------------------------------------ page
GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter><rect width="100%" height="100%" filter="url(#gn)"/></svg>')


def w(i, txt, cls="w"): return f'<span class="{cls}" id="{i}">{txt}</span>'


def pill(i, inner_html, plain):
    return (f'<span class="rel pw" id="{i}"><span class="pl"></span><span class="pwhite">{inner_html}</span><span class="pdark" aria-hidden="true">{plain}</span></span>')


def col(i, n):
    digs = "".join(f"<b>{(7 - (n - 1 - j)) % 10}</b>" for j in range(n))
    return f'<span class="dc" id="dc{i}"><span class="dwin"><span class="ds" id="ds{i}">{digs}</span></span><span class="dfill" id="df{i}">7</span></span>'


NCOL = [5, 14, 20]
chars = iter(range(100))
def typed(txt): return "".join(f'<span class="ch" id="ch{next(chars)}">{"&nbsp;" if c == " " else c}</span>' for c in txt)
L1 = typed("Now it’s"); L2 = typed("your turn.")
assert len(TY) == 18

BODY = f"""
<div class="bg"><i class="a1" id="a1"></i><i class="a2" id="a2"></i><i class="a3" id="a3"></i></div>
<div class="blk c" id="A" style="top:690px;font-size:150px"><div class="ln"><span class="w" id="mus">Music</span> {w('a_for', 'for')} {w('a_every', 'every')}</div>
 <div class="ln" style="margin-top:26px;font-size:216px;font-weight:700"><span class="rel" id="mood"><span class="ga bloom md" id="moodB">mood</span><span class="ga md">mood</span><span class="mw md" id="moodW">mood</span></span></div></div>
<div class="blk l" id="B" style="top:1000px;font-size:140px"><div class="ln">{w('b_pod', 'Podcasts')} {w('b_for', 'for')}</div>
 <div class="ln" style="margin-top:10px">{w('b_every', 'every')} <span class="w" id="b_q">{pill('pq', 'question.', 'question.')}</span></div></div>
<div class="blk l" id="C" style="top:300px;font-size:146px"><div class="ln">{w('c_aud', 'Audiobooks')} {w('c_for', 'for')}</div>
 <div class="ln" style="margin-top:10px">{w('c_every', 'every')} <span class="rel w" id="c_com"><span class="ga bloom" id="comB">commute.</span><span class="ga">commute.</span></span></div></div>
<div id="D"><div class="num">{col(1, NCOL[0])}{col(2, NCOL[1])}{col(3, NCOL[2])}</div>
 <div class="mil">{w('d_mil', 'million')}</div><div class="ppl">{w('d_p', 'people')} {w('d_a', 'already')} {w('d_pr', 'pressed')}</div></div>
<div class="pglow" id="pglow"></div>
<div id="E"><div class="k6" id="pw_">play.</div><div class="k6 fl" id="pf_">play.</div></div>
<div class="blk c" id="F" style="top:560px;font-size:190px"><div class="ln">{L1}</div>
 <div class="ln" style="margin-top:14px">{pill('pt', L2, 'your turn.')}</div><i class="caret" id="caret"></i></div>
<div class="lglow" id="lglow"></div><img id="logo" src="assets/spotify_app_logo.svg" alt="">
<div class="disc" id="disc">Unofficial spec ad · not affiliated with Spotify</div>
<div class="vig"></div>{GRAIN}
"""

CSS = f"""
@font-face{{font-family:IT;font-weight:500;src:url(assets/inter-tight-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:600;src:url(assets/inter-tight-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:700;src:url(assets/inter-tight-latin-700-normal.woff2) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;background:#0E0F0E;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:IT,Inter,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.bg{{position:absolute;inset:0;background:linear-gradient(180deg,#101110 0%,#0E0F0E 50%,#0B0C0B 100%)}}
.bg i{{position:absolute;border-radius:50%;left:0;top:0}}
.a1{{width:1240px;height:1240px;margin:-620px 0 0 -620px;background:radial-gradient(closest-side,rgba(30,215,96,.36),rgba(22,150,84,.16) 50%,rgba(30,215,96,0));filter:blur(60px)}}
.a2{{width:1120px;height:1120px;margin:-560px 0 0 -560px;background:radial-gradient(closest-side,rgba(12,110,92,.52),rgba(9,74,66,.22) 55%,rgba(9,74,66,0));filter:blur(60px)}}
.a3{{width:700px;height:700px;margin:-350px 0 0 -350px;background:radial-gradient(closest-side,rgba(120,255,170,.08),rgba(120,255,170,0));filter:blur(40px)}}
.grain{{position:absolute;inset:0;opacity:.05;mix-blend-mode:screen;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(115% 82% at 50% 48%,rgba(0,0,0,0) 52%,rgba(0,0,0,.62) 100%);pointer-events:none}}
.rel{{position:relative;display:inline-block}}
.blk{{position:absolute;left:76px;right:76px;font-weight:600;line-height:1.04;letter-spacing:-.04em;white-space:nowrap}}
.blk.c{{text-align:center}}.blk.l{{text-align:left}}
.ln{{display:block}}
.w{{display:inline-block;opacity:0}}
#mus{{transform-origin:50% 50%;opacity:1}}
.ga{{background:{GA};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;padding:.1em .06em .16em;margin:-.1em -.06em -.16em;display:inline-block}}
.ga.bloom{{position:absolute;left:0;top:0;filter:blur(22px);opacity:0;background:{GRN};-webkit-background-clip:text;background-clip:text}}
.mw{{position:absolute;left:0;top:0;color:#fff;display:inline-block}}
#mood{{opacity:0}}
.md{{letter-spacing:-4px;margin-right:4px}}
.ga.md{{margin-right:calc(4px - .06em)}}
.pw{{margin-left:.04em}}
.pl{{position:absolute;left:-.14em;right:-.14em;top:.02em;bottom:-.04em;border-radius:.2em;background:{GRN};box-shadow:0 0 60px rgba(30,215,96,.45),0 10px 40px rgba(0,0,0,.35);clip-path:inset(-90px 100% -90px -90px)}}
.pwhite{{position:relative}}
.pdark{{position:absolute;left:0;top:0;color:#0C0D0C;white-space:nowrap;clip-path:inset(-20% 100% -30% -20%)}}
#D{{position:absolute;inset:0;transform-origin:50% 1010px}}
.num{{position:absolute;left:0;right:0;top:600px;text-align:center;font-weight:700;font-size:470px;letter-spacing:-.045em;line-height:1.08;font-variant-numeric:tabular-nums;white-space:nowrap}}
.dc{{position:relative;display:inline-block;height:1.08em;margin:0 -.01em;vertical-align:top}}
.dwin{{display:block;height:1.08em;overflow:hidden;padding:0 .04em;margin:0 -.04em}}
.ds{{display:block}}
.ds b{{display:block;height:1.08em;font-weight:700;color:transparent;-webkit-text-fill-color:transparent;-webkit-text-stroke:3.5px rgba(255,255,255,.92)}}
.dfill{{position:absolute;left:0;top:0;background:{GRN};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 26px rgba(30,215,96,.55));clip-path:inset(100% -10% -10% -10%)}}
.mil{{position:absolute;left:0;right:0;top:1120px;text-align:center;font-weight:600;font-size:190px;letter-spacing:-.045em;line-height:1}}
.ppl{{position:absolute;left:0;right:0;top:1352px;text-align:center;font-weight:500;font-size:86px;letter-spacing:-.025em;color:rgba(255,255,255,.82)}}
.pglow{{position:absolute;left:40px;top:560px;width:1000px;height:800px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,215,96,.46),rgba(30,215,96,.10) 60%,rgba(30,215,96,0));filter:blur(50px);opacity:0}}
#E{{position:absolute;inset:0;transform-origin:50% 960px;opacity:0}}
.k6{{position:absolute;left:0;right:0;top:650px;text-align:center;font-weight:700;font-size:520px;line-height:1.1;white-space:nowrap;padding:0 0 .2em;letter-spacing:-34px;color:#fff}}
.k6.fl{{background:{GRN};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 40px rgba(30,215,96,.55));clip-path:inset(100% -10% 0% -10%)}}
.ch{{display:inline-block;opacity:0}}
.caret{{position:absolute;left:0;top:0;width:10px;height:164px;border-radius:4px;background:#fff;box-shadow:0 0 26px rgba(255,255,255,.7);opacity:0}}
#logo{{position:absolute;left:432px;top:1150px;width:216px;height:216px;opacity:0}}
.lglow{{position:absolute;left:290px;top:1008px;width:500px;height:500px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,215,96,.40),rgba(30,215,96,.08) 60%,rgba(30,215,96,0));filter:blur(30px);opacity:0}}
.disc{{position:absolute;left:0;right:0;top:1752px;text-align:center;font-size:24px;font-weight:500;color:rgba(255,255,255,.42);opacity:0}}
"""


def rev(sel, t, y=38, x=0, d=RD):
    return f"tl.fromTo('{sel}',{{opacity:0,y:{y},x:{x},filter:'blur(9px)'}},{{opacity:1,y:0,x:0,filter:'blur(0px)',duration:{d},ease:'power3.out'}},{t - LEAD:.3f});"


J = []
# A — "for", "every", "mood" (Music itself is procedural)
J += [rev('#a_for', FOR1), rev('#a_every', EVERY1)]
J.append(f"tl.fromTo('#mood',{{opacity:0,y:30,filter:'blur(8px)'}},{{opacity:1,y:0,filter:'blur(0px)',duration:.24,ease:'power3.out'}},{MOOD - LEAD - 0.07:.3f});")
J.append(f"tl.fromTo('.md',{{letterSpacing:'-4px'}},{{letterSpacing:'62px',duration:.62,ease:'power3.out'}},{MOOD - LEAD - 0.07:.3f});")
J.append(f"tl.fromTo('.mw.md,.bloom.md',{{marginRight:'4px'}},{{marginRight:'-62px',duration:.62,ease:'power3.out'}},{MOOD - LEAD - 0.07:.3f});")
J.append(f"tl.fromTo('.ga.md:not(.bloom)',{{marginRight:'-5px'}},{{marginRight:'-75px',duration:.62,ease:'power3.out'}},{MOOD - LEAD - 0.07:.3f});")
J.append(f"tl.to('#moodW',{{opacity:0,duration:.26,ease:'power1.inOut'}},{MOOD + 0.08:.3f});tl.to('#moodB',{{opacity:.8,duration:.3,ease:'power1.out'}},{MOOD + 0.08:.3f});")
J.append(f"tl.to('#A',{{y:-420,opacity:0,scale:.93,filter:'blur(16px)',duration:.42,ease:'power2.inOut'}},{T['aOut']:.3f});")
# B — word by word from below, pill is procedural
J += [rev('#b_pod', PODC, 54), rev('#b_for', FOR2, 54), rev('#b_every', EVERY2, 54), rev('#b_q', QUEST, 54)]
J.append(f"tl.fromTo('#B',{{scale:1}},{{scale:1.03,duration:{T['bOut'] - PODC + 0.5:.3f},ease:'none',transformOrigin:'0% 50%'}},{PODC - LEAD:.3f});")
J.append(f"tl.to('#B',{{x:-900,opacity:0,filter:'blur(14px)',duration:.44,ease:'power2.inOut'}},{T['bOut']:.3f});")
# C — shared axis: everything arrives from the right
J += [rev('#c_aud', AUDIO - 0.05, 0, 170, .3), rev('#c_for', FOR3, 0, 120), rev('#c_every', EVERY3, 0, 120)]
J.append(f"tl.fromTo('#c_com',{{opacity:0,x:300,scaleX:1.5,skewX:-16,filter:'blur(12px)',transformOrigin:'0% 50%'}},{{opacity:1,x:0,scaleX:1,skewX:0,filter:'blur(0px)',duration:.36,ease:'power3.out'}},{COMM - 0.19:.3f});")
J.append(f"tl.to('#comB',{{opacity:.8,duration:.3,ease:'power1.out'}},{COMM + 0.16:.3f});")
J.append(f"tl.fromTo('#C',{{x:14}},{{x:-14,duration:{T['cOut'] - AUDIO + 0.5:.3f},ease:'none'}},{AUDIO - LEAD:.3f});")
J.append(f"tl.to('#C',{{y:-200,opacity:0,scale:.92,filter:'blur(16px)',duration:.3,ease:'power2.in',transformOrigin:'50% 50%'}},{T['cOut']:.3f});")
# D — odometer
for i, (k_, n) in enumerate(zip(("d1", "d2", "d3"), NCOL)):
    t0 = T["d1"] - 0.20; t1 = T[k_] + 0.05
    J.append(f"tl.fromTo('#ds{i+1}',{{yPercent:0}},{{yPercent:{-100 * (n - 1) / n:.4f},duration:{t1 - t0:.3f},ease:'{'power3.out' if i == 0 else 'power2.out'}'}},{t0:.3f});")
    J.append(f"tl.fromTo('#dc{i+1}',{{opacity:0}},{{opacity:{1 if i == 0 else .42},duration:.16,ease:'power1.out'}},{t0 + i * 0.06:.3f});")
    if i:
        J.append(f"tl.fromTo('#ds{i+1}',{{filter:'blur(7px)'}},{{filter:'blur(0px)',duration:.3,ease:'power2.out'}},{T[k_] - 0.26:.3f});")
        J.append(f"tl.to('#dc{i+1}',{{opacity:1,duration:.24,ease:'power2.out'}},{T[k_] - 0.24:.3f});")
    J.append(f"tl.to('#df{i+1}',{{clipPath:'inset(0% -10% -10% -10%)',duration:.4,ease:'power2.inOut'}},{T[k_] + 0.06:.3f});")
J += [rev('#d_mil', MILL, 44), rev('#d_p', PEOPLE, 26), rev('#d_a', ALREADY, 26), rev('#d_pr', PRESSED + 0.04 - 0.08, 26, 0, .2)]
J.append(f"tl.fromTo('#D',{{scale:1}},{{scale:1.035,duration:{T['dOut'] - T['d1'] + 0.2:.3f},ease:'none'}},{T['d1'] - 0.2:.3f});")
J.append(f"tl.to('#D',{{scale:.5,opacity:0,filter:'blur(18px)',duration:.17,ease:'power1.in'}},{T['dOut']:.3f});")
# E — "play." from depth, tracking closes, green fill + glow on the beat
J.append(f"tl.fromTo('#E',{{opacity:0,scale:.22,filter:'blur(12px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.3,ease:'power3.out'}},{PLAY - 0.07:.3f});")
J.append(f"tl.fromTo('#pw_',{{letterSpacing:'120px',marginRight:'-120px'}},{{letterSpacing:'-34px',marginRight:'34px',duration:.36,ease:'power3.out'}},{PLAY - 0.07:.3f});")
J.append(f"tl.set('#pf_',{{marginRight:'34px'}},0);tl.to('#pf_',{{clipPath:'inset(0% -10% 0% -10%)',duration:.26,ease:'power2.inOut'}},{PLAY + 0.10:.3f});")
J.append(f"tl.to('#E',{{scale:1.06,duration:{T['eOut'] - PLAY - 0.25:.3f},ease:'none'}},{PLAY + 0.25:.3f});")
J.append(f"tl.to('#E',{{scale:1.9,opacity:0,filter:'blur(20px)',duration:.3,ease:'power2.in'}},{T['eOut']:.3f});")
# F — typed (procedural), block drift, logo, disclaimer
J.append(f"tl.fromTo('#F',{{scale:1}},{{scale:1.022,duration:{DUR - T['pillT']:.3f},ease:'none',transformOrigin:'50% 40%'}},{T['pillT']:.3f});")
J.append(f"tl.fromTo('#logo',{{opacity:0,scale:.72,y:26,filter:'blur(8px)'}},{{opacity:1,scale:1,y:0,filter:'blur(0px)',duration:.5,ease:'power3.out'}},{T['logo']:.3f});")
J.append(f"tl.to('#logo',{{scale:1.035,duration:{DUR - T['logo'] - .5:.3f},ease:'none'}},{T['logo'] + .5:.3f});")
J.append(f"tl.fromTo('#disc',{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4,ease:'power2.out'}},{T['disc']:.3f});")

JS = f"""
const T={json.dumps(T)},DUR={DUR},TY={json.dumps(TY)},PULSE={json.dumps(PULSE)},MUSIC={MUSIC},PLAY={PLAY},NOW={NOW};
const $=s=>document.querySelector(s),cl=x=>Math.max(0,Math.min(1,x)),P=(t,a,d)=>cl((t-a)/d);
const eo3=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eio2=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const tl=gsap.timeline({{paused:true}});
{chr(10).join(J)}
const a1=$('#a1'),a2=$('#a2'),a3=$('#a3'),mus=$('#mus'),A=$('#A'),F=$('#F'),caret=$('#caret'),pglow=$('#pglow'),lglow=$('#lglow');
const chs=[...document.querySelectorAll('.ch')];
function pillAt(id,p){{const el=$(id),pl=el.querySelector('.pl'),pd=el.querySelector('.pdark');const em=parseFloat(getComputedStyle(el).fontSize),Wd=el.offsetWidth,PW=Wd+.28*em;
  pl.style.clipPath=`inset(-90px ${{((1-p)*PW-90*p).toFixed(1)}}px -90px ${{(-90*p).toFixed(1)}}px)`;pl.style.opacity=p>0?1:0;const edge=-.14*em+p*PW;
  pd.style.clipPath=`inset(-20% ${{Math.max(-40,Wd-edge).toFixed(1)}}px -30% -20%)`;}}
function render(t){{
  // aurora: slow continuous drift, a touch brighter for the end
  const k=1+.35*eio2(P(t,NOW-.2,1.2));
  a1.style.transform=`translate(${{(840+190*Math.sin(.55*t+.4)).toFixed(1)}}px,${{(430+230*Math.cos(.43*t+1)).toFixed(1)}}px) rotate(${{(20+9*t).toFixed(1)}}deg) scale(1.25,.8)`;a1.style.opacity=Math.min(1,.78*k);
  a2.style.transform=`translate(${{(210+200*Math.sin(.47*t+2.2)).toFixed(1)}}px,${{(1500+210*Math.cos(.39*t+.3)).toFixed(1)}}px) rotate(${{(-15-7*t).toFixed(1)}}deg) scale(1.3,.75)`;a2.style.opacity=Math.min(1,.8*k);
  a3.style.transform=`translate(${{(540+300*Math.sin(.6*t)).toFixed(1)}}px,${{(960+420*Math.sin(.37*t+1.3)).toFixed(1)}}px)`;
  // "Music": huge and cropped, then scales down into its place in the line
  const cx=A.offsetLeft+mus.offsetLeft+mus.offsetWidth/2,cy=A.offsetTop+mus.offsetTop+mus.offsetHeight/2;
  const pin=eo3(P(t,0,MUSIC-.08)),q=eio(P(t,MUSIC+.17,.44)),S0=4.27;
  const sc=(S0*(1.2-.2*pin)-.12*P(t,0,MUSIC+.3))*(1-q)+q;
  mus.style.transform=`translate(${{((540-cx)*(1-q)).toFixed(2)}}px,${{((960-cy)*(1-q)).toFixed(2)}}px) scale(${{sc.toFixed(4)}})`;
  const mb=14*(1-pin)+5*Math.sin(Math.PI*q);mus.style.filter=mb>.05?`blur(${{mb.toFixed(2)}}px)`:'none';mus.style.opacity=cl(pin*1.6);
  // marker pills
  pillAt('#pq',eio(P(t,T.pillQ,.36)));pillAt('#pt',eio(P(t,T.pillT,.4)));
  // typing + caret
  let n=0;for(let i=0;i<chs.length;i++){{const on=t>=TY[i];chs[i].style.opacity=on?1:0;if(on)n=i+1;}}
  const cv=P(t,NOW-.16,.1)*(1-P(t,T.pillT+.1,.25));
  if(cv>0){{const fr=F.getBoundingClientRect(),r=(n?chs[n-1]:chs[0]).getBoundingClientRect();
    caret.style.transform=`translate(${{((n?r.right:r.left)-fr.left+10).toFixed(1)}}px,${{(r.top-fr.top+22).toFixed(1)}}px)`;}}
  caret.style.opacity=cv*(t>TY[TY.length-1]+.05?(.55+.45*Math.cos((t-TY[TY.length-1])*9)):1);
  // glow behind "play." pulsing on the beat; logo glow breathing
  let g=0;for(const b of PULSE){{if(t>=b-.04)g=Math.max(g,P(t,b-.04,.07)*Math.exp(-Math.max(0,t-b-.03)*3.2));}}
  pglow.style.opacity=(cl(P(t,PLAY-.05,.2))*(.45+.55*g)*(1-P(t,T.eOut,.3))).toFixed(3);pglow.style.transform=`scale(${{(1+.12*g).toFixed(3)}})`;
  const lg=eo3(P(t,T.logo,.6));lglow.style.opacity=(lg*(.62+.2*g+.14*Math.sin((t-T.logo)*3.1))).toFixed(3);lglow.style.transform=`scale(${{(.8+.2*lg+.05*Math.sin((t-T.logo)*2.3)).toFixed(3)}})`;
}}
const proxy={{_t:0}};Object.defineProperty(proxy,'t',{{get(){{return this._t}},set(v){{this._t=v;render(v)}}}});
tl.fromTo(proxy,{{t:0}},{{t:DUR,duration:DUR,ease:'none'}},0);
window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);render(0);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>render(tl.time()));
"""
html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="position:absolute;inset:0">{BODY}</div>'
        f'</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok DUR", DUR, "music_start", MSTART, "\nbeat offsets (s, vs 8th grid):", BEATQA, "\nT", T)
