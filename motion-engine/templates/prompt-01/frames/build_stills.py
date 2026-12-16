"""Gemini · Graphite Prompt #3 — STILLS v1 (unofficial spec ad). 6 mid-motion states, 1 s each.
Look (principles.md H + Jan's ElevenLabs-MCP reference, principles only): graphite-grey world (not black), crisp light-grey UI,
colour ONLY from Gemini's palette (blue/lilac + small red/yellow/green accents from the logo) inside the prompt field, on the
typed letters and in the payoff. No aurora, no glass panels, no horizon arc (= Airbnb template's signature).
Logo = assets/gemini.svg (Jan-supplied, UNCHANGED). Font: Geist (OFL, @fontsource; licence in assets/OFL-geist.txt).
Facts (blog.google + gemini.google, Deep Research page): Deep Research "can automatically browse hundreds of websites" and
"create insightful multi-page reports in minutes". "248 sites", report contents and chips are illustrative UI content.
Render: python3 build_stills.py && cd g && npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5,2.5,3.5,4.5,5.5 ; python3 sheet.py
"""
import random
from pathlib import Path

HERE = Path(__file__).parent / "g"
BLUE, BLUE2, LIL, LIL2 = "#3186FF", "#4893FC", "#969DFF", "#BD99FE"
RED, YEL, GRN = "#FC413D", "#FBBC04", "#00B95C"
GRAD = f"linear-gradient(90deg,{BLUE} 0%,{BLUE2} 30%,{LIL} 65%,{LIL2} 100%)"

GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".85" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')

PLUS = '<svg viewBox="0 0 24 24" width="46" height="46"><path d="M12 5v14M5 12h14" stroke="#C9CBD1" stroke-width="1.8" stroke-linecap="round"/></svg>'
MIC = '<svg viewBox="0 0 24 24" width="44" height="44"><rect x="9" y="3.5" width="6" height="11" rx="3" fill="none" stroke="#C9CBD1" stroke-width="1.7"/><path d="M6 11.5a6 6 0 0012 0M12 17.5V21" fill="none" stroke="#C9CBD1" stroke-width="1.7" stroke-linecap="round"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="#1A1B1E" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def field(x, y, w, h, inner, glow=1.0, extra=""):
    """graphite prompt field with a soft multicolour gradient glowing INSIDE it"""
    return (f'<div class="field" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<div class="fglow" style="opacity:{glow}"></div><div class="fin">{inner}</div></div>')


S = []

# G1 — wide: prompt field, typing the first words
S.append(f'''<div class="wash" style="opacity:.55"></div>
<div class="hint" style="top:610px">What do you want to create?</div>
{field(70, 740, 940, 400, f"""<div class="typed" style="font-size:76px">Plan our <span class="gt">launch</span><span class="car"></span></div>
<div class="row b"><span>{PLUS}</span><span class="chip0">Deep Research</span><span style="margin-left:auto">{MIC}</span><span class="send sm">{ARROW.format(s=40)}</span></div>""")}
''')

# G2 — EXTREME macro close-up of the typed words, gradient flowing across the letters, shallow DOF
S.append(f'''<div class="wash" style="opacity:.35"></div>
<div class="macro">
 <div class="mfield"><div class="fglow big"></div></div>
 <div class="mtxt" style="left:auto;right:70px"><span class="blurw">our&nbsp;</span><span class="gt mg">launch in Tok</span><span class="car big"></span></div>
 <div class="mtxt ghost">Plan our launch in Tok</div>
</div>''')

# G3 — giant round send button pressed, tap ring, UI out of focus
S.append(f'''<div class="wash" style="opacity:.45"></div>
<div class="dof">{field(80, 700, 920, 330, f"""<div class="typed" style="font-size:62px">Plan our <span class="gt">launch in Tokyo</span></div>
<div class="row b"><span>{PLUS}</span><span class="chip0">Deep Research</span><span style="margin-left:auto">{MIC}</span></div>""", glow=.8)}</div>
<div class="bigsend" style="transform:scale(.93)"><div class="sglow"></div><div class="sbtn">{ARROW.format(s=170)}</div></div>
<div class="tap" style="left:598px;top:1078px"></div><div class="tapw" style="left:556px;top:1036px"></div>''')

# G4 — colour explosion: source chips streaming toward the centre, counter rolling
random.seed(7)
names = ["tokyo-guide", "events·jp", "venue-list", "metro-map", "press-kit", "launch-101", "shibuya-now", "weather.jp",
         "travel-notes", "pr-calendar", "food-map", "space-rent", "jp-holidays", "visa-info", "hotel-search", "speaker-db",
         "media-list", "rail-pass", "tech-meetups", "budget-calc", "translate", "brand-jp", "pop-up-ideas", "night-events",
         "maps·tokyo", "ticketing", "sponsor-list", "stage-hire"]
cols = [BLUE, LIL, RED, YEL, GRN, BLUE2, LIL2]
chips = []
for i, n in enumerate(names):
    ang = random.uniform(0, 6.283)
    import math
    rad = random.uniform(260, 820)
    cx, cy = 540 + math.cos(ang) * rad * 0.9, 900 + math.sin(ang) * rad
    depth = rad / 820
    sc = 0.55 + 0.75 * depth
    bl = max(0, (depth - 0.72) * 18) + max(0, (0.42 - depth) * 10)
    op = 0.35 + 0.65 * min(1, depth * 1.3)
    c = cols[i % len(cols)]
    tx, ty = -math.cos(ang) * 60, -math.sin(ang) * 60   # motion toward centre: streak trails outward
    chips.append(f'<div class="src" style="left:{cx-120:.0f}px;top:{cy-34:.0f}px;transform:scale({sc:.2f});filter:blur({bl:.1f}px);opacity:{op:.2f};'
                 f'box-shadow:{tx:.0f}px {ty:.0f}px 26px -10px {c}66,0 10px 30px -12px rgba(0,0,0,.6)">'
                 f'<i style="background:{c}"></i>{n}</div>')
S.append(f'''<div class="wash" style="opacity:.75"></div><div class="core"></div>
{"".join(chips)}
<div class="counter"><b>248</b><span>sites</span></div>
<div class="ctag">Deep Research · reading</div>''')

# G5 — report spread: 3 pages fanned in depth (chart, timeline, map-diagram)
bars = "".join(f'<div class="bar" style="height:{h}px;background:{c}"></div>' for h, c in
               [(120, BLUE), (180, BLUE2), (150, LIL), (240, LIL2), (210, BLUE), (300, RED)])
S.append(f'''<div class="wash" style="opacity:.7"></div>
<div class="page p3" style="left:600px;top:520px;transform:rotate(10deg) scale(.86);filter:blur(1.6px)">
 <div class="ph">Venues</div>
 <svg viewBox="0 0 400 300" width="400" height="300"><path d="M30 250 C110 120 200 210 260 90 S360 60 380 40" fill="none" stroke="{LIL2}" stroke-width="5" stroke-linecap="round"/>
 <circle cx="80" cy="190" r="16" fill="{RED}"/><circle cx="200" cy="170" r="20" fill="{YEL}"/><circle cx="300" cy="90" r="18" fill="{GRN}"/><circle cx="360" cy="50" r="14" fill="{BLUE}"/></svg>
</div>
<div class="page p2" style="left:20px;top:640px;transform:rotate(-9deg) scale(.88);filter:blur(1px)">
 <div class="ph">Timeline</div>
 <div class="tl"><i style="background:{BLUE}"></i><span>Mar · Venue</span></div><div class="tl"><i style="background:{LIL}"></i><span>Apr · Press</span></div>
 <div class="tl"><i style="background:{YEL}"></i><span>May · Events</span></div><div class="tl"><i style="background:{GRN}"></i><span>Jun · Launch</span></div>
</div>
<div class="page p1" style="left:200px;top:470px">
 <div class="pk">Report</div><div class="pt">Tokyo launch plan</div>
 <div class="bars">{bars}</div>
 <div class="leg"><span><i style="background:#3186FF"></i>Venues</span><span><i style="background:#BD99FE"></i>Press</span><span><i style="background:#FC413D"></i>Launch</span></div><div class="lines"><b></b><b style="width:78%"></b></div>
</div>''')

# G6 — end card: logo with multicolour bloom, one line, tiny disclaimer
S.append(f'''<div class="wash" style="opacity:.4"></div>
<div class="bloom"></div>
<img class="logo" src="assets/gemini.svg" alt="">
<div class="line">Hours of research. <span class="gt">Minutes with Gemini.</span></div>
<div class="disc">Unofficial spec ad · not affiliated with Google</div>''')

CSS = f"""
@font-face{{font-family:Geist;font-weight:300;src:url(assets/geist-latin-300-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:400;src:url(assets/geist-latin-400-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:500;src:url(assets/geist-latin-500-normal.woff2)}}
html,body{{margin:0;background:#1A1B1E;width:1080px;height:1920px;overflow:hidden;font-family:Geist,Inter,sans-serif}}
.sc{{position:absolute;inset:0;overflow:hidden;background:linear-gradient(180deg,#242529 0%,#1E1F22 45%,#1A1B1E 100%)}}
.grain{{position:absolute;inset:0;opacity:.06;mix-blend-mode:overlay;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(115% 85% at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.42) 100%)}}
.wash{{position:absolute;left:-200px;right:-200px;top:520px;height:900px;background:radial-gradient(50% 50% at 50% 50%,rgba(72,147,252,.16),rgba(189,153,254,.08) 50%,rgba(0,0,0,0) 75%);filter:blur(30px)}}
.hint{{position:absolute;left:0;right:0;text-align:center;font-size:46px;font-weight:400;color:#E4E5E9;letter-spacing:-.01em}}
.field{{position:absolute;border-radius:56px;background:linear-gradient(180deg,#2C2D31,#26272B);overflow:hidden;
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.10),inset 0 1.5px 0 rgba(255,255,255,.10),0 40px 80px -30px rgba(0,0,0,.7)}}
.fglow{{position:absolute;left:-10%;right:-10%;top:30%;bottom:-60%;background:radial-gradient(40% 60% at 22% 70%,rgba(49,134,255,.55),rgba(49,134,255,0) 70%),
 radial-gradient(38% 60% at 55% 85%,rgba(189,153,254,.55),rgba(189,153,254,0) 70%),radial-gradient(30% 50% at 85% 75%,rgba(252,65,61,.32),rgba(252,65,61,0) 70%),
 radial-gradient(25% 45% at 70% 60%,rgba(251,188,4,.22),rgba(251,188,4,0) 70%);filter:blur(38px)}}
.fglow.big{{top:0;bottom:0;left:-20%;right:-20%;filter:blur(70px);opacity:.9}}
.fin{{position:relative;height:100%;padding:52px 56px 0;box-sizing:border-box}}
.typed{{color:#F1F2F5;font-weight:400;letter-spacing:-.02em;white-space:nowrap}}
.gt{{background:{GRAD};-webkit-background-clip:text;background-clip:text;color:transparent}}
.car{{display:inline-block;width:5px;height:66px;margin-left:6px;vertical-align:-10px;background:{GRAD};border-radius:3px;box-shadow:0 0 18px {LIL}}}
.row.b{{position:absolute;left:44px;right:36px;bottom:36px;display:flex;align-items:center;gap:20px}}
.chip0{{font-size:30px;color:#D6D8DE;padding:12px 26px;border-radius:999px;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.14);background:rgba(255,255,255,.04)}}
.send{{width:84px;height:84px;border-radius:50%;background:#ECEDF1;display:flex;align-items:center;justify-content:center;margin-left:14px}}
.macro{{position:absolute;inset:0}}
.mfield{{position:absolute;left:-120px;right:-120px;top:520px;height:880px;border-radius:120px;background:linear-gradient(180deg,#2C2D31,#26272B);overflow:hidden;
 box-shadow:inset 0 3px 0 rgba(255,255,255,.10)}}
.mtxt{{position:absolute;left:-40px;top:830px;font-size:178px;font-weight:400;letter-spacing:-.04em;white-space:nowrap;color:#F1F2F5;line-height:1}}
.mtxt .blurw{{filter:blur(14px);opacity:.55}}
.mg{{filter:drop-shadow(0 0 22px rgba(150,157,255,.35))}}
.car.big{{width:10px;height:180px;vertical-align:-24px;margin-left:16px;box-shadow:0 0 40px {LIL}}}
.mtxt.ghost{{top:1180px;left:60px;font-size:120px;opacity:.10;filter:blur(18px)}}
.dof{{position:absolute;inset:0;filter:blur(10px);opacity:.75}}
.bigsend{{position:absolute;left:290px;top:830px;width:500px;height:500px}}
.sglow{{position:absolute;inset:-120px;border-radius:50%;background:radial-gradient(closest-side,rgba(72,147,252,.55),rgba(189,153,254,.35) 50%,rgba(0,0,0,0));filter:blur(30px)}}
.sbtn{{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 40% 30%,#FFFFFF,#E6E7EC 70%);display:flex;align-items:center;justify-content:center;
 box-shadow:inset 0 -10px 30px rgba(0,0,0,.12),inset 0 4px 0 rgba(255,255,255,.9),0 40px 90px -20px rgba(0,0,0,.75),0 0 0 3px rgba(150,157,255,.55)}}
.tap{{position:absolute;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle,rgba(72,147,252,.28),rgba(72,147,252,.10) 60%,rgba(72,147,252,0) 72%);box-shadow:0 0 0 2px rgba(72,147,252,.45)}}
.tapw{{position:absolute;width:194px;height:194px;border-radius:50%;box-shadow:0 0 0 3px rgba(72,147,252,.55);opacity:.8}}
.core{{position:absolute;left:340px;top:700px;width:400px;height:400px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.35),rgba(150,157,255,.35) 40%,rgba(49,134,255,0));filter:blur(24px)}}
.src{{position:absolute;display:flex;align-items:center;gap:14px;padding:16px 26px 16px 18px;border-radius:999px;background:#2E2F34;color:#E9EAEE;font-size:30px;font-weight:400;white-space:nowrap;
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.10)}}
.src i{{display:block;width:30px;height:30px;border-radius:9px}}
.counter{{position:absolute;left:0;right:0;top:820px;text-align:center;color:#fff}}
.counter b{{display:block;font-size:220px;font-weight:300;letter-spacing:-.05em;line-height:1;background:{GRAD};-webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 0 30px rgba(72,147,252,.35))}}
.counter span{{font-size:44px;color:#D6D8DE}}
.ctag{{position:absolute;left:0;right:0;top:1640px;text-align:center;font-size:32px;color:#AEB1B9;letter-spacing:.02em}}
.page{{position:absolute;width:680px;height:880px;border-radius:44px;background:linear-gradient(180deg,#F4F5F8,#E9EBF0);box-shadow:0 60px 120px -30px rgba(0,0,0,.75),inset 0 2px 0 #fff;padding:60px;box-sizing:border-box;color:#1E1F22}}
.page.p2,.page.p3{{width:460px;height:640px;padding:44px}}
.ph{{font-size:40px;font-weight:500;margin-bottom:30px}}
.pk{{font-size:28px;color:{BLUE};font-weight:500;letter-spacing:.06em;text-transform:uppercase}}
.pt{{font-size:68px;font-weight:500;letter-spacing:-.03em;margin:14px 0 44px}}
.bars{{display:flex;align-items:flex-end;gap:22px;height:320px;padding-bottom:6px;border-bottom:2px solid #D5D8DF}}
.bar{{flex:1;border-radius:14px 14px 6px 6px}}
.leg{{display:flex;gap:30px;margin-top:30px;font-size:28px;color:#4A4D55}} .leg i{{display:inline-block;width:20px;height:20px;border-radius:6px;margin-right:10px;vertical-align:-2px}}
.lines b{{display:block;height:20px;border-radius:10px;background:#D9DCE3;margin-top:30px;width:92%}}
.tl{{display:flex;align-items:center;gap:20px;font-size:30px;margin:26px 0}} .tl i{{width:28px;height:28px;border-radius:50%}}
.bloom{{position:absolute;left:190px;top:560px;width:700px;height:700px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(72,147,252,.55),rgba(189,153,254,.35) 45%,rgba(251,188,4,.10) 65%,rgba(0,0,0,0));filter:blur(50px)}}
.logo{{position:absolute;left:421px;top:791px;width:238px;height:238px;filter:drop-shadow(0 0 30px rgba(150,157,255,.45))}}
.line{{position:absolute;left:0;right:0;top:1120px;text-align:center;font-size:50px;font-weight:400;letter-spacing:-.02em;color:#F1F2F5}}
.disc{{position:absolute;left:0;right:0;top:1700px;text-align:center;font-size:24px;color:rgba(255,255,255,.38)}}
"""

N = len(S)
scenes = "".join(f'<div class="sc" id="s{k}">{s}<div class="vig"></div>{GRAIN}</div>' for k, s in enumerate(S))
js = "const tl=gsap.timeline({paused:true});" + "".join(
    f"tl.set('#s{k}',{{opacity:{1 if k == 0 else 0}}},0);" + (f"tl.set('#s{k}',{{opacity:1}},{k});" if k else "") +
    (f"tl.set('#s{k}',{{opacity:0}},{k+1});" if k < N - 1 else "") for k in range(N)) + \
    f"tl.to({{}},{{duration:0.001}},{N}-0.001);window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);"
html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{N}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{N}" data-track-index="1" style="position:absolute;inset:0">{scenes}</div>'
        f'</div><script>{js}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok", N)
