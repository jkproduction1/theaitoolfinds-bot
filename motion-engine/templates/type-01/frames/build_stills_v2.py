"""Template #5 "Kinetic Type" — STILLS v2 (unofficial Spotify spec ad). Jan 2026-12-16: DARK ground with a green aurora
gradient, WHITE text, inventive highlights rotating per beat: (a) glowing white->green gradient word, (b) green marker
pill wiping in behind the word (word turns near-black on it), (c) outline -> green fill rising from the bottom.
VO (Lily): "Music for every mood. Podcasts for every question. Audiobooks for every commute. 777 million people already
pressed play. Now it's your turn."  Fact: 777 million MAUs (Spotify Q2 2026 earnings). Font Inter Tight (OFL).
Render: ./run_v2.sh
"""
from pathlib import Path
HERE = Path(__file__).parent / "k2"
GRN = "linear-gradient(100deg,#1ED760 0%,#19C37A 60%,#17B890 100%)"
GA = "linear-gradient(95deg,#FFFFFF 0%,#C9F7D8 22%,#4BE283 60%,#1ED760 100%)"
GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')


def bg(a=(860, 420), b=(160, 1560), rot=0):
    return (f'<div class="bg"><i class="a1" style="left:{a[0]-620}px;top:{a[1]-620}px;transform:rotate({rot}deg) scale(1.25,.8)"></i>'
            f'<i class="a2" style="left:{b[0]-560}px;top:{b[1]-560}px;transform:rotate({-rot}deg) scale(1.3,.75)"></i>'
            f'<i class="a3" style="left:{(a[0]+b[0])/2-300:.0f}px;top:{(a[1]+b[1])/2-300:.0f}px"></i></div>')


def glow(word, style=""):
    """highlight (a): white->green gradient word with bloom."""
    return (f'<span class="rel" style="{style}"><span class="ga bloom" aria-hidden="true">{word}</span><span class="ga">{word}</span></span>')


def pill(word, pct, tail=""):
    """highlight (b): green marker pill wiping in L->R behind the word; letters on the pill turn near-black."""
    return (f'<span class="rel pw"><span class="pl" style="width:calc({pct}% + .16em)"></span><span class="pedge" style="left:calc({pct}% + .02em)"></span>'
            f'<span class="pwhite">{word}</span><span class="pdark" style="width:{pct}%">{word}</span></span>{tail}')


def fill(word, pct, cls=""):
    """highlight (c): thin white outline, green fill rising from the bottom to pct %."""
    return (f'<span class="rel of {cls}"><span class="oo">{word}</span><span class="ofl" style="clip-path:inset({100-pct}% -10% -20% -10%)">{word}</span>'
            + (f'<span class="oline" style="top:{100-pct}%"></span>' if 0 < pct < 100 else "") + '</span>')


S = []
# K1 — scale play: huge cropped "Music"
S.append(bg((880, 500), (120, 1500), 20) +
         '<div class="k1 gh" style="transform:translate(-50%,-50%) scale(1.10);opacity:.08;filter:blur(28px)">Music</div>'
         '<div class="k1 gh" style="transform:translate(-50%,-50%) scale(1.045);opacity:.14;filter:blur(12px)">Music</div>'
         '<div class="k1">Music</div>'
         '<div class="k1hint">for every</div>')
# K2 — centred, key word: glow gradient + letter-spacing breathing wide (no floating period)
S.append(bg((200, 380), (900, 1500), -15) +
         '<div class="sent c" style="top:700px;font-size:150px"><div class="ln">Music for every</div>'
         '<div class="ln" style="margin-top:26px;font-size:216px">' +
         '<span class="rel"><span class="ga gh2" style="letter-spacing:.04em;margin-right:-.04em">mood</span>'
         '<span class="ga bloom" style="letter-spacing:.3em;margin-right:-.3em;font-weight:700">mood</span><span class="ga" style="font-weight:700;letter-spacing:.3em;margin-right:-.3em">mood</span></span></div></div>'
         '<div class="brk" style="top:1150px"><i></i><i></i></div>')
# K3 — left-aligned, lower; vertical hand-over + marker pill mid-wipe
S.append(bg((900, 700), (140, 300), 30) +
         '<div class="sent l" style="top:470px;font-size:150px;opacity:.16;filter:blur(11px);transform:translateY(-40px) scale(.96);transform-origin:left"><div class="ln">Music for every</div><div class="ln">mood.</div></div>'
         '<div class="sent l" style="top:960px;font-size:150px"><div class="ln">Podcasts for</div>'
         '<div class="ln" style="margin-top:10px">every ' + pill("question", 64) + '<span style="opacity:.3;filter:blur(5px)">.</span></div></div>')
# K4 — upper, left-aligned; shared-axis horizontal reflow + glow word with motion stretch
S.append(bg((240, 1250), (920, 260), -25) +
         '<div class="sent l" style="top:600px;font-size:150px;transform:translateX(-980px);opacity:.2;filter:blur(10px)"><div class="ln">Podcasts for</div><div class="ln">every question.</div></div>'
         '<div class="sent l" style="top:600px;font-size:116px"><div class="ln" style="font-size:176px;letter-spacing:-.045em">Audiobooks</div>'
         '<div class="ln" style="margin-top:8px"><span style="display:inline-block;transform:translateX(6px)">for</span> '
         '<span style="display:inline-block;transform:translateX(16px);opacity:.9">every</span> '
         '<span class="rel" style="display:inline-block;transform:translateX(22px)">'
         '<span class="ga gh2" style="left:54px;transform:scaleX(1.5) skewX(-10deg);transform-origin:left;filter:blur(16px);opacity:.35">commute.</span>'
         '<span class="ga bloom" style="transform:scaleX(1.0) skewX(-8deg);transform-origin:left">commute.</span>'
         '<span class="ga" style="display:inline-block;transform:scaleX(1.0) skewX(-8deg);transform-origin:left">commute.</span></span></div></div>'
         '<div class="streak" style="top:912px;left:520px;width:520px"></div><div class="streak" style="top:944px;left:640px;width:400px;opacity:.5"></div>')
# K5 — odometer number, outline -> fill
def dg(n, dy, ghost=False, blur=0):
    g = (f'<span class="oo" style="position:absolute;left:0;top:-.5em;opacity:.13;filter:blur(6px)">{n}</span>' if ghost else "")
    return (f'<span class="rel dgx" style="transform:translateY({dy}px);{"filter:blur(%spx)" % blur if blur else ""}">{g}' + fill(str(n), 52) + '</span>')
S.append(bg((540, 1500), (700, 200), 10) +
         '<div class="num">' + dg(7, 0) + dg(7, 14, True, .6) + dg(7, 46, True, 1.6) + '</div>'
         '<div class="mil">million</div>'
         '<div class="ppl"><span>people</span> <span style="opacity:.8">already</span> <span style="opacity:.3;filter:blur(4px);display:inline-block;transform:translateY(14px)">pressed</span></div>')
# K6 — "play." giant, fill complete + glow; crisp outlined ghosts show the tracking closing in
S.append(bg((540, 980), (540, 900), 0) + '<div class="pglow"></div>'
         '<div class="k6 ghs" style="letter-spacing:.2em;margin-right:-.2em;opacity:.13">play<span style="visibility:hidden">.</span></div>'
         '<div class="k6 ghs" style="letter-spacing:.07em;margin-right:-.07em;opacity:.3">play<span style="visibility:hidden">.</span></div>'
         '<div class="k6 fl">play.</div>'
         '<div class="ppl" style="top:520px;opacity:.26;filter:blur(5px);transform:translateY(-30px)">people already pressed</div>')
# K7 — typed line with caret, pill highlight, empty logo slot
S.append(bg((540, 1240), (200, 200), 0) +
         '<div class="sent c" style="top:560px;font-size:190px"><div class="ln">Now it’s</div>'
         '<div class="ln" style="margin-top:14px">' + pill("your tur", 100) + '<span class="caret"></span></div></div>'
         '<div class="slot"></div>'
         '<div class="disc">Unofficial spec ad · not affiliated with Spotify</div>')

CSS = f"""
@font-face{{font-family:IT;font-weight:500;src:url(assets/inter-tight-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:600;src:url(assets/inter-tight-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:700;src:url(assets/inter-tight-latin-700-normal.woff2) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;background:#0E0F0E;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:IT,Inter,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.sc{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.bg{{position:absolute;inset:0;background:linear-gradient(180deg,#101110 0%,#0E0F0E 50%,#0B0C0B 100%)}}
.bg i{{position:absolute;border-radius:50%}}
.a1{{width:1240px;height:1240px;background:radial-gradient(closest-side,rgba(30,215,96,.34),rgba(22,150,84,.16) 50%,rgba(30,215,96,0));filter:blur(60px)}}
.a2{{width:1120px;height:1120px;background:radial-gradient(closest-side,rgba(12,110,92,.50),rgba(9,74,66,.22) 55%,rgba(9,74,66,0));filter:blur(60px)}}
.a3{{width:600px;height:600px;background:radial-gradient(closest-side,rgba(120,255,170,.07),rgba(120,255,170,0));filter:blur(40px)}}
.grain{{position:absolute;inset:0;opacity:.05;mix-blend-mode:screen;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(115% 82% at 50% 48%,rgba(0,0,0,0) 52%,rgba(0,0,0,.62) 100%);pointer-events:none}}
.rel{{position:relative;display:inline-block}}
.sent{{position:absolute;left:76px;right:76px;font-weight:600;line-height:1.04;letter-spacing:-.04em;white-space:nowrap;text-shadow:0 2px 30px rgba(0,0,0,.35)}}
.sent.c{{text-align:center}}.sent.l{{text-align:left}}
.sent .ln{{display:block}}
/* (a) glow gradient */
.ga{{background:{GA};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;padding:.1em .06em .16em;margin:-.1em -.06em -.16em;text-shadow:none;display:inline-block}}
.ga.bloom{{position:absolute;left:0;top:0;filter:blur(22px);opacity:.75;background:{GRN};-webkit-background-clip:text;background-clip:text}}
.ga.gh2{{position:absolute;left:50%;top:0;transform:translateX(-50%);opacity:.07;filter:blur(8px)}}
/* (b) marker pill */
.pw{{text-shadow:none;margin-left:.1em}}
.pl{{position:absolute;left:-.16em;top:.02em;bottom:-.04em;border-radius:.2em;background:{GRN};box-shadow:0 0 60px rgba(30,215,96,.45),0 10px 40px rgba(0,0,0,.35)}}
.pedge{{position:absolute;top:-.02em;bottom:-.08em;width:.5em;margin-left:-.1em;background:linear-gradient(90deg,rgba(30,215,96,.55),rgba(30,215,96,0));filter:blur(10px)}}
.pwhite{{position:relative}}
.pdark{{position:absolute;left:0;top:0;overflow:hidden;color:#0C0D0C;white-space:nowrap}}
/* (c) outline -> fill */
.of{{text-shadow:none}}
.oo{{color:transparent;-webkit-text-fill-color:transparent;-webkit-text-stroke:3.5px rgba(255,255,255,.92)}}
.ofl{{position:absolute;left:0;top:0;background:{GRN};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 26px rgba(30,215,96,.55))}}
.oline{{position:absolute;left:-4%;right:-4%;height:5px;margin-top:-2px;border-radius:3px;background:linear-gradient(90deg,rgba(30,215,96,0),rgba(170,255,200,.95) 30%,rgba(170,255,200,.95) 70%,rgba(30,215,96,0));filter:blur(1.5px);box-shadow:0 0 26px rgba(30,215,96,.9)}}
.k1{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-weight:700;font-size:640px;letter-spacing:-.06em;line-height:1;white-space:nowrap;margin-left:10px;filter:blur(1.2px);color:#fff}}
.k1.gh{{margin-left:10px}}
.k1hint{{position:absolute;left:0;right:0;top:1340px;text-align:center;font-weight:600;font-size:150px;letter-spacing:-.04em;opacity:.12;filter:blur(13px);transform:translateY(46px)}}
.brk{{position:absolute;left:150px;right:150px;height:18px;display:flex;justify-content:space-between}}
.brk i{{width:2px;height:18px;background:rgba(255,255,255,.28);border-radius:1px}}
.streak{{position:absolute;height:4px;border-radius:2px;background:linear-gradient(90deg,rgba(30,215,96,0),rgba(30,215,96,.5) 40%,rgba(23,184,144,0));filter:blur(2px)}}
.num{{position:absolute;left:0;right:0;top:500px;text-align:center;font-weight:700;font-size:470px;letter-spacing:-.045em;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap}}
.dgx{{margin:0 -.01em}}
.mil{{position:absolute;left:0;right:0;top:1010px;text-align:center;font-weight:600;font-size:190px;letter-spacing:-.045em;line-height:1}}
.ppl{{position:absolute;left:0;right:0;top:1250px;text-align:center;font-weight:500;font-size:72px;letter-spacing:-.02em;color:rgba(255,255,255,.78)}}
.pglow{{position:absolute;left:90px;top:620px;width:900px;height:700px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,215,96,.42),rgba(30,215,96,.10) 60%,rgba(30,215,96,0));filter:blur(50px)}}
.k6{{position:absolute;left:0;right:0;top:650px;text-align:center;font-weight:700;font-size:520px;letter-spacing:-.065em;line-height:1.1;white-space:nowrap;padding:0 0 .2em}}
.k6.fl{{background:{GRN};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 40px rgba(30,215,96,.55))}}
.k6.ghs{{color:transparent;-webkit-text-fill-color:transparent;-webkit-text-stroke:2.5px rgba(255,255,255,.9)}}
.caret{{display:inline-block;width:10px;height:.86em;margin-left:.2em;border-radius:4px;background:#fff;vertical-align:-.08em;box-shadow:0 0 26px rgba(255,255,255,.7)}}
.slot{{position:absolute;left:460px;top:1210px;width:160px;height:160px;border-radius:50%;border:2px dashed rgba(255,255,255,.12)}}
.disc{{position:absolute;left:0;right:0;top:1750px;text-align:center;font-size:24px;font-weight:500;color:rgba(255,255,255,.4)}}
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
