"""Framer · light gradient template (#4) — STILL PROPOSALS v2 (unofficial spec ad).
Jan dropped the code-made sky/clouds: keep the animation ideas of the invideo reference (kinetic type on a clean light
ground, prompt bar, dark app window floating on the background, close-ups, halftone transition, clean end card) on LIGHT
soft-gradient backgrounds. Scenes 0-2 = background options A/B/C on the same key frame; scenes 3-8 = story F1-F6 in the
chosen variant (BG below). Logos: assets/framer_icon_3d.png + framer_wordmark_black.svg (Jan-supplied, UNCHANGED).
Font: Geist (OFL, assets/OFL-geist.txt). Facts (framer.com/ai, /solutions/ai-website-builder, help article): sites from a
prompt; agents generate structure, sections and draft copy; select a section and ask the agent to update it; publish with
managed hosting, "Go from design to live site in seconds." Page content ("Ember Roast") is illustrative.
Render: python3 build_stills_v2.py && cd v2 && npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5,...,8.5 ; python3 sheet_v2.py
"""
import base64
from pathlib import Path

HERE = Path(__file__).parent / "v2"
BLUE, INK = "#0099FF", "#0E1726"
BG = "A"  # chosen variant for the story

GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg viewBox="0 0 24 24" width="44" height="44"><path d="M12 5v14M5 12h14" stroke="#7C8798" stroke-width="1.8" stroke-linecap="round"/></svg>'
SPARK = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z" fill="{c}"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def bg(v, glow_y=None):
    g = f'<div class="pglow" style="top:{glow_y}px"></div>' if glow_y is not None else ""
    return f'<div class="bg bg{v}"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>{g}<div class="fgblob fg{v}"></div>'


def prompt(y, text, pressed=False, scale=1.0):
    snd = "send pressed" if pressed else "send"
    return (f'<div class="pbar" style="top:{y}px;transform:scale({scale})"><div class="ptxt">{text}<span class="car"></span></div>'
            f'<div class="prow"><span class="pl">{PLUS}</span><span class="pchip">{SPARK.format(s=26, c=BLUE)} Agent</span>'
            f'<span class="{snd}">{ARROW.format(s=44)}</span></div></div>')


def keyframe(v):
    return (bg(v, 760) + '<div class="kline"><span>Describe</span> <span>your</span> <span class="acc">site.</span></div>' +
            prompt(800, "Build a landing page for my coffee shop"))


# ---------- the editor window (our own generic design), 960 x 1240, reused in F3/F4/F5 ----------
def page(state):
    """white artboard 520 x 1040. state: assemble | warm | live"""
    warm = state in ("warm", "live")
    hero_over = ""
    if state == "warm":
        hero_over = '<div class="hwarm sweep"></div><div class="sweepedge"></div>'
    elif state == "live":
        hero_over = '<div class="hwarm"></div>'
    cards = ""
    for i, (t, c) in enumerate([("Single origin", "#E9EEF5"), ("Roasted daily", "#E9EEF5"), ("Ships free", "#E9EEF5")]):
        cls = "fc"
        st = ""
        if state == "assemble" and i == 1:
            st = "transform:translateY(26px) scale(.96);opacity:.7;filter:blur(1.5px)"
        if state == "assemble" and i == 2:
            st = "transform:translateY(70px) scale(.9);opacity:.22;filter:blur(5px)"
        col = "#F7E7D8" if warm else c
        cards += f'<div class="{cls}" style="{st}"><i style="background:{col}"></i><b>{t}</b><u></u><u style="width:60%"></u></div>'
    foot = '<div class="pfoot ghost"></div>' if state == "assemble" else '<div class="pfoot"><b></b><u></u><u></u><u></u></div>'
    sel = ""
    if state == "warm":
        sel = ('<div class="sel"><em>Hero</em><i style="left:-7px;top:-7px"></i><i style="right:-7px;top:-7px"></i><i style="left:-7px;bottom:-7px"></i>'
               '<i style="right:-7px;bottom:-7px"></i><i style="left:calc(50% - 6px);top:-7px"></i><i style="left:calc(50% - 6px);bottom:-7px"></i></div>')
    btn = "#C8642F" if state == "live" else INK
    return (f'<div class="page"><div class="pnav"><b></b><span>Ember Roast</span><u></u><u></u><u></u></div>'
            f'<div class="phero"><div class="hcool"></div>{hero_over}<div class="horb o1"></div><div class="horb o2"></div>'
            f'<div class="hk">Small-batch coffee</div><div class="hh">Ember Roast</div><div class="hs">Roasted this morning.<br>At your door tomorrow.</div>'
            f'<div class="hb" style="background:{btn}">Shop the roast</div>{sel}</div>'
            f'<div class="pfeat">{cards}</div>{foot}</div>')


def window(state, pub=False):
    steps = [("Structure", 1), ("Hero section", 1), ("Feature cards", 2 if state == "assemble" else 1), ("Footer", 0 if state == "assemble" else 1)]
    rows = ""
    for t, s in steps:
        ic = CHECK.format(s=22, c="#4ADE80") if s == 1 else ('<span class="spin"></span>' if s == 2 else '<span class="pend"></span>')
        rows += f'<div class="st s{s}">{ic}<span>{t}</span></div>'
    ask = ""
    if state == "warm":
        ask = f'<div class="ask">{SPARK.format(s=22, c=BLUE)}<span>Make the hero warmer</span><b></b></div>'
    pcls = "pub on" if pub else "pub"
    return (f'<div class="win"><div class="wbar"><i></i><i></i><i></i><span>Ember Roast · Home</span><div class="{pcls}">Publish</div></div>'
            f'<div class="wbody"><div class="canvas"><div class="ruler"></div>{page(state)}{ask}</div>'
            f'<div class="agent"><div class="ah">{SPARK.format(s=24, c=BLUE)} Agent</div>'
            f'<div class="ab">Build a landing page for my coffee shop</div><div class="ar">{rows}</div>'
            f'<div class="ai">Ask Agent…</div></div></div><div class="wsheen"></div></div>')


def halftone_mask():
    """SVG mask: black dots that are solid toward the top-right and vanish toward the bottom-left (window dissolves)."""
    step, out = 40, []
    for r in range(-1, 1920 // step + 2):
        for c in range(-1, 1080 // step + 2):
            x, y = c * step + (step / 2 if r % 2 else 0), r * step
            d = ((1080 - x) * 0.62 + (y - 250) * 0.78) / 1150.0   # 0 = top-right corner, 1 = far bottom-left
            rad = max(0.0, min(1.0, 1.28 - d * 1.75)) * step * 0.78
            if rad > 0.6:
                out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad:.1f}"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" fill="#000">{"".join(out)}</svg>'
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


S = [keyframe("A"), keyframe("B"), keyframe("C")]

# F1 — kinetic type alone
S.append(bg(BG, 700) + '''<div class="kin"><div><span>Describe</span></div><div><span>your</span> <span class="acc arr">site.</span></div></div>''')

# F2 — prompt bar, tap ring on send
S.append(bg(BG, 800) + prompt(760, "Build a landing page for my coffee shop", pressed=True, scale=1.0) +
         '<div class="tap" style="left:842px;top:1010px"></div><div class="tapw" style="left:796px;top:964px"></div>')

# F3 — dark app window floating, page assembling section by section
S.append(bg(BG) + f'<div class="wshadow" style="left:120px;top:1640px;width:840px"></div>'
         f'<div class="wwrap" style="left:60px;top:400px;transform:perspective(2600px) rotateX(5deg) rotateY(-7deg) rotateZ(.6deg)">{window("assemble")}</div>')

# F4 — extreme close-up: hero selected, "Make the hero warmer", hero mid-change
S.append(bg(BG) + f'<div class="wwrap" style="left:60px;top:330px;transform-origin:320px 330px;transform:translate(215px,-200px) scale(1.86)">{window("warm")}</div>'
         '<div class="tap" style="left:820px;top:1000px"></div>')

# F5 — Publish pressed -> halftone dissolve of the window into a clean browser frame with the live site
S.append(bg(BG) + f'''<div class="browser"><div class="bbar"><i></i><i></i><i></i><div class="url"><b></b>emberroast.framer.website</div><div class="live"><s></s>Live</div></div>
<div class="bpage">{page("live")}</div></div>
<div class="livebig"><s></s>Live<span>emberroast.framer.website</span></div>
<div class="htone" style="-webkit-mask-image:url({halftone_mask()});mask-image:url({halftone_mask()})">
 <div class="wwrap" style="left:60px;top:230px;transform-origin:820px 30px;transform:scale(1.16)">{window("live", pub=True)}</div></div>
<div class="tap" style="left:905px;top:214px"></div><div class="tapw" style="left:859px;top:168px"></div>''')

# F6 — end card
S.append(bg(BG, 720) + '''<div class="eshadow"></div><img class="eicon" src="assets/framer_icon_3d.png" alt="">
<div class="eline">From prompt to <span class="acc">live site.</span></div>
<div class="disc">Unofficial spec ad · not affiliated with Framer</div>''')

CSS = f"""
@font-face{{font-family:Geist;font-weight:300;src:url(assets/geist-latin-300-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:400;src:url(assets/geist-latin-400-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:500;src:url(assets/geist-latin-500-normal.woff2)}}
html,body{{margin:0;background:#fff;width:1080px;height:1920px;overflow:hidden;font-family:Geist,Inter,sans-serif;color:{INK}}}
.sc{{position:absolute;inset:0;overflow:hidden;background:#fff}}
.grain{{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 46%,rgba(20,50,110,0) 58%,rgba(20,50,110,.13) 100%);pointer-events:none}}
.bg{{position:absolute;inset:0}} .bg i{{position:absolute;border-radius:50%;filter:blur(90px)}}
/* A — Sky wash */
.bgA{{background:linear-gradient(180deg,#4E9CF2 0%,#7DB9F8 22%,#B5D8FB 46%,#E3F1FE 70%,#F8FBFF 100%)}}
.bgA .b1{{left:-260px;top:120px;width:900px;height:620px;background:rgba(255,255,255,.75)}}
.bgA .b2{{right:-320px;top:520px;width:860px;height:560px;background:rgba(214,244,255,.85)}}
.bgA .b3{{left:60px;top:1280px;width:1000px;height:600px;background:rgba(255,255,255,.9)}}
.fgA{{left:-240px;top:1480px;width:700px;height:520px;background:rgba(255,255,255,.95)}}
/* B — Pearl mesh */
.bgB{{background:linear-gradient(160deg,#F7F7FA 0%,#F1F1F6 50%,#F8F7F5 100%)}}
.bgB .b1{{left:-200px;top:60px;width:800px;height:700px;background:rgba(196,181,253,.38)}}
.bgB .b2{{right:-260px;top:560px;width:820px;height:700px;background:rgba(255,205,178,.42)}}
.bgB .b3{{left:-100px;top:1240px;width:900px;height:700px;background:rgba(167,243,208,.36)}}
.fgB{{right:-220px;top:1500px;width:640px;height:480px;background:rgba(255,255,255,.95)}}
/* C — Sunrise */
.bgC{{background:linear-gradient(180deg,#C5DEF8 0%,#E6EDF5 24%,#FBF4E8 50%,#FCE3CF 78%,#F9CDB3 100%)}}
.bgC .b1{{left:140px;top:560px;width:800px;height:640px;background:rgba(255,246,225,.95)}}
.bgC .b2{{right:-300px;top:1200px;width:800px;height:600px;background:rgba(255,190,150,.55)}}
.bgC .b3{{left:-300px;top:160px;width:700px;height:520px;background:rgba(255,255,255,.6)}}
.fgC{{left:-260px;top:1520px;width:700px;height:500px;background:rgba(255,238,220,.95)}}
.fgblob{{position:absolute;border-radius:50%;filter:blur(70px);opacity:.9}}
.pglow{{position:absolute;left:90px;width:900px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.95),rgba(255,255,255,0));filter:blur(40px)}}
.acc{{color:{BLUE}}}
.kline{{position:absolute;left:0;right:0;top:640px;text-align:center;font-size:58px;font-weight:500;letter-spacing:-.025em}}
.kline span:last-child{{filter:blur(3px);opacity:.75;display:inline-block;transform:translateY(8px)}}
/* prompt bar */
.pbar{{position:absolute;left:70px;width:940px;height:330px;border-radius:60px;box-sizing:border-box;padding:50px 54px;
 background:linear-gradient(180deg,rgba(255,255,255,.96),rgba(255,255,255,.86));
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),inset 0 -2px 0 rgba(120,150,200,.10),0 2px 6px rgba(30,70,140,.08),0 50px 90px -30px rgba(30,80,170,.38)}}
.ptxt{{font-size:52px;font-weight:400;letter-spacing:-.025em;line-height:1.22;color:{INK}}}
.car{{display:inline-block;width:5px;height:54px;margin-left:5px;vertical-align:-9px;background:{BLUE};border-radius:3px}}
.prow{{position:absolute;left:44px;right:36px;bottom:34px;display:flex;align-items:center;gap:18px}}
.pchip{{display:flex;align-items:center;gap:10px;font-size:30px;color:#4B5A70;padding:11px 24px;border-radius:999px;background:rgba(14,23,38,.05)}}
.send{{margin-left:auto;width:92px;height:92px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center;box-shadow:0 12px 26px -8px rgba(14,23,38,.5)}}
.send.pressed{{background:{BLUE};transform:scale(.92);box-shadow:0 0 0 10px rgba(0,153,255,.18),0 10px 30px -6px rgba(0,153,255,.7)}}
.tap{{position:absolute;width:110px;height:110px;border-radius:50%;background:radial-gradient(circle,rgba(0,153,255,.22),rgba(0,153,255,.08) 60%,rgba(0,153,255,0) 72%);box-shadow:0 0 0 2.5px rgba(0,153,255,.55)}}
.tapw{{position:absolute;width:202px;height:202px;border-radius:50%;box-shadow:0 0 0 3px rgba(0,153,255,.35)}}
/* kinetic type */
.kin{{position:absolute;left:0;right:0;top:700px;text-align:center;font-size:176px;font-weight:500;letter-spacing:-.055em;line-height:1.02}}
.kin span{{display:inline-block}}
.kin .arr{{filter:blur(9px);opacity:.7;transform:translateY(34px) scale(1.04)}}
.kcar{{position:absolute;left:0;right:0;top:1130px;margin:auto;width:150px;height:8px;border-radius:4px;background:linear-gradient(90deg,rgba(0,153,255,0),{BLUE},rgba(0,153,255,0));opacity:.55}}
/* window */
.wwrap{{position:absolute;width:960px;height:1240px;transform-origin:50% 50%}}
.wshadow{{position:absolute;height:120px;border-radius:50%;background:rgba(20,60,130,.42);filter:blur(60px)}}
.win{{position:absolute;inset:0;border-radius:34px;background:#17181C;overflow:hidden;
 box-shadow:0 0 0 1.5px rgba(255,255,255,.55),0 2px 0 1.5px rgba(255,255,255,.25),0 30px 60px -20px rgba(15,45,100,.45),0 90px 140px -50px rgba(15,50,120,.55)}}
.wsheen{{position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,.10) 0%,rgba(255,255,255,.03) 22%,rgba(255,255,255,0) 40%);pointer-events:none;border-radius:34px}}
.wbar{{position:absolute;left:0;right:0;top:0;height:70px;background:#1F2025;display:flex;align-items:center;padding:0 22px;gap:11px;box-shadow:inset 0 -1px 0 rgba(255,255,255,.07)}}
.wbar i{{width:15px;height:15px;border-radius:50%;background:#3A3C44}}
.wbar span{{margin-left:18px;font-size:24px;color:#B4B8C2}}
.pub{{margin-left:auto;font-size:23px;font-weight:500;color:#fff;background:{BLUE};padding:10px 24px;border-radius:12px}}
.pub.on{{transform:scale(.93);box-shadow:0 0 0 7px rgba(0,153,255,.28),0 0 34px rgba(0,153,255,.8)}}
.wbody{{position:absolute;left:0;right:0;top:70px;bottom:0;display:flex}}
.canvas{{position:relative;width:640px;background:#111215;background-image:radial-gradient(rgba(255,255,255,.07) 1.2px,transparent 1.3px);background-size:26px 26px}}
.agent{{position:relative;flex:1;background:#1B1C21;box-shadow:inset 1px 0 0 rgba(255,255,255,.07);padding:26px 24px;box-sizing:border-box}}
.ah{{display:flex;align-items:center;gap:10px;font-size:25px;font-weight:500;color:#F2F3F6;margin-bottom:24px}}
.ab{{font-size:22px;line-height:1.35;color:#E8EAEE;background:#2A2C33;border-radius:18px 18px 6px 18px;padding:16px 18px;margin-bottom:26px}}
.st{{display:flex;align-items:center;gap:12px;font-size:22px;color:#D5D8DE;margin:17px 0}}
.st.s0{{color:#6B707C}} .st.s2{{color:#fff}}
.spin{{width:18px;height:18px;border-radius:50%;border:3px solid rgba(0,153,255,.25);border-top-color:{BLUE};box-sizing:border-box;margin:0 2px}}
.pend{{width:12px;height:12px;border-radius:50%;box-shadow:inset 0 0 0 2px #4A4E59;margin:0 5px}}
.ai{{position:absolute;left:20px;right:20px;bottom:22px;height:60px;border-radius:16px;background:#26282E;color:#757A86;font-size:21px;display:flex;align-items:center;padding-left:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}}
/* page artboard */
.page{{position:absolute;left:60px;top:64px;width:520px;height:1040px;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}}
.pnav{{height:58px;display:flex;align-items:center;gap:12px;padding:0 22px;border-bottom:1px solid #EEF0F4}}
.pnav b{{width:20px;height:20px;border-radius:50%;background:{INK}}} .pnav span{{font-size:19px;font-weight:500;color:{INK};margin-right:auto}}
.pnav u{{width:44px;height:8px;border-radius:4px;background:#DFE3EA}}
.phero{{position:relative;height:380px;overflow:visible}}
.hcool,.hwarm{{position:absolute;inset:0}}
.hcool{{background:linear-gradient(135deg,#EEF2F7 0%,#DCE4EE 55%,#C6D2E1 100%)}}
.hwarm{{background:linear-gradient(135deg,#FFF1E2 0%,#FBD3AE 50%,#F2A776 100%)}}
.hwarm.sweep{{-webkit-mask-image:linear-gradient(100deg,#000 0%,#000 44%,rgba(0,0,0,0) 56%);mask-image:linear-gradient(100deg,#000 0%,#000 44%,rgba(0,0,0,0) 56%)}}
.sweepedge{{position:absolute;left:47%;top:-10%;width:60px;height:120%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.75),rgba(255,255,255,0));transform:rotate(10deg);filter:blur(6px)}}
.horb{{position:absolute;border-radius:50%}}
.o1{{right:-50px;top:40px;width:220px;height:220px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.9),rgba(255,255,255,.15) 70%);box-shadow:0 20px 40px -10px rgba(60,40,20,.18)}}
.o2{{right:110px;bottom:34px;width:86px;height:86px;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.85),rgba(255,255,255,.2) 70%)}}
.hk{{position:absolute;left:34px;top:70px;font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#5B6676}}
.hh{{position:absolute;left:32px;top:100px;font-size:62px;font-weight:500;letter-spacing:-.045em;color:{INK};line-height:1}}
.hs{{position:absolute;left:34px;top:184px;font-size:19px;line-height:1.4;color:#445063}}
.hb{{position:absolute;left:34px;top:270px;font-size:17px;font-weight:500;color:#fff;padding:13px 22px;border-radius:999px}}
.sel{{position:absolute;inset:0;box-shadow:inset 0 0 0 2px {BLUE}}}
.sel i{{position:absolute;width:12px;height:12px;background:#fff;box-shadow:0 0 0 2px {BLUE};border-radius:3px}}
.sel em{{position:absolute;left:0;top:-27px;font-style:normal;font-size:14px;font-weight:500;color:#fff;background:{BLUE};padding:4px 10px;border-radius:6px 6px 0 0}}
.pfeat{{display:flex;gap:14px;padding:26px 22px 0}}
.fc{{flex:1;border-radius:14px;background:#F6F7FA;padding:14px;box-sizing:border-box;height:210px}}
.fc i{{display:block;height:84px;border-radius:10px;margin-bottom:14px}} .fc b{{display:block;font-size:15px;font-weight:500;color:{INK};margin-bottom:10px}}
.fc u{{display:block;height:7px;border-radius:4px;background:#DDE1E8;margin-top:8px}}
.pfoot{{position:absolute;left:22px;right:22px;bottom:24px;height:120px;border-radius:14px;background:{INK};display:flex;align-items:center;gap:16px;padding:0 22px;box-sizing:border-box}}
.pfoot b{{width:22px;height:22px;border-radius:50%;background:#fff;margin-right:auto}} .pfoot u{{width:50px;height:8px;border-radius:4px;background:rgba(255,255,255,.35)}}
.pfoot.ghost{{background:none;box-shadow:inset 0 0 0 2px rgba(0,153,255,.35);border-radius:14px;opacity:.6}}
.ask{{position:absolute;left:150px;top:560px;display:flex;align-items:center;gap:10px;background:#23252B;color:#F4F5F8;font-size:19px;padding:13px 18px;border-radius:14px;
 box-shadow:0 0 0 1px rgba(255,255,255,.14),0 18px 36px -10px rgba(0,0,0,.7)}}
.ask b{{width:26px;height:26px;border-radius:50%;background:{BLUE};margin-left:8px;box-shadow:0 0 0 4px rgba(0,153,255,.25)}}
/* browser */
.browser{{position:absolute;left:70px;top:560px;width:940px;height:1180px;border-radius:36px;background:#fff;overflow:hidden;
 box-shadow:0 0 0 1.5px rgba(255,255,255,.9),0 40px 80px -30px rgba(20,60,140,.45),0 100px 140px -60px rgba(20,60,140,.5)}}
.bbar{{height:96px;display:flex;align-items:center;gap:12px;padding:0 26px;background:linear-gradient(180deg,#FBFCFE,#F1F4F9);box-shadow:inset 0 -1px 0 #E3E8F0}}
.bbar i{{width:17px;height:17px;border-radius:50%;background:#D5DBE5}}
.url{{flex:1;margin-left:14px;height:56px;border-radius:28px;background:#fff;box-shadow:inset 0 0 0 1.5px #E1E6EE;display:flex;align-items:center;gap:12px;padding:0 22px;font-size:27px;color:#27344A}}
.url b{{width:16px;height:16px;border-radius:50%;box-shadow:inset 0 0 0 2.5px #9AA6B8}}
.live{{display:flex;align-items:center;gap:10px;font-size:26px;font-weight:500;color:#0B7A3E;background:#DFF7E8;padding:12px 22px;border-radius:999px}}
.live s{{width:14px;height:14px;border-radius:50%;background:#16B364;box-shadow:0 0 0 5px rgba(22,179,100,.22)}}
.bpage{{position:absolute;left:0;top:96px;width:520px;height:1040px;transform-origin:0 0;transform:scale(1.808)}}
.bpage .page{{left:0;top:0;border-radius:0;box-shadow:none}}
.htone{{position:absolute;inset:0;-webkit-mask-size:1080px 1920px;mask-size:1080px 1920px}}
.livebig{{position:absolute;left:110px;top:1650px;display:flex;align-items:center;gap:16px;font-size:40px;font-weight:500;color:#0B7A3E;background:#fff;padding:22px 34px;border-radius:999px;
 box-shadow:0 0 0 1.5px rgba(255,255,255,.9),0 30px 60px -20px rgba(20,60,140,.5)}}
.livebig s{{width:20px;height:20px;border-radius:50%;background:#16B364;box-shadow:0 0 0 7px rgba(22,179,100,.22)}}
.livebig span{{font-weight:400;color:#27344A;margin-left:10px;font-size:34px}}
/* end card */
.eshadow{{position:absolute;left:380px;top:985px;width:320px;height:60px;border-radius:50%;background:rgba(15,50,120,.45);filter:blur(34px)}}
.eicon{{position:absolute;left:390px;top:700px;width:300px;height:300px;filter:drop-shadow(0 26px 30px rgba(15,45,110,.32))}}
.eword{{position:absolute;left:390px;top:1050px;width:300px;height:auto}}
.eline{{position:absolute;left:0;right:0;top:1100px;text-align:center;font-size:64px;font-weight:400;letter-spacing:-.03em}}
.disc{{position:absolute;left:0;right:0;top:1740px;text-align:center;font-size:24px;color:rgba(14,23,38,.42)}}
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
