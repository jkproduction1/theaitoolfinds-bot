"""Template #5 "Kinetic Type" — STILLS (unofficial Spotify spec ad). Text-only motion design, no icons, no UI.
VO (Lily): "Music for every mood. Podcasts for every question. Audiobooks for every commute. 777 million people already
pressed play. Now it's your turn."  Fact: 777 million MAUs (Spotify Q2 2026 earnings, newsroom.spotify.com, 2026-08-04).
Font Inter Tight (OFL, assets/OFL-inter-tight.txt). Each still = a mid-motion state of a DIFFERENT type treatment.
Render: ./run.sh
"""
from pathlib import Path
HERE = Path(__file__).parent / "k"
INK, G = "#121212", "linear-gradient(100deg,#1ED760 0%,#19C37A 55%,#17B890 100%)"
GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .5 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')


def bg(x=620, y=700, dark=False):
    if dark:
        return f'<div class="bg dk"><i style="left:{x-520}px;top:{y-520}px"></i></div>'
    return f'<div class="bg"><i style="left:{x-560}px;top:{y-560}px"></i><b></b></div>'


S = []
# K1 — scale play: "Music" huge, cropped, about to settle
S.append(bg(300, 900) +
         '<div class="k1 gh" style="transform:translate(-50%,-50%) scale(1.09);opacity:.10;filter:blur(26px)">Music</div>'
         '<div class="k1 gh" style="transform:translate(-50%,-50%) scale(1.045);opacity:.16;filter:blur(12px)">Music</div>'
         '<div class="k1">Music</div>'
         '<div class="k1hint">for every</div>')
# K2 — settled sentence, key word breathing wide
S.append(bg(700, 1000) +
         '<div class="sent" style="top:770px"><div class="ln">Music for every</div>'
         '<div class="ln"><span class="rel"><span class="g gh" style="letter-spacing:.02em;opacity:.16;filter:blur(7px);position:absolute;left:50%;transform:translateX(-50%)">mood</span>'
         '<span class="g" style="letter-spacing:.34em;margin-right:-.34em">mood</span></span><span style="margin-left:.34em">.</span></div></div>'
         '<div class="ticks" style="top:1036px"><i></i><i></i><i></i><i></i><i></i></div>')
# K3 — line hand-over (vertical) + underline draw on an italic key word
S.append(bg(380, 1100) +
         '<div class="sent" style="top:430px;opacity:.22;filter:blur(9px);transform:scale(.94)"><div class="ln">Music for every</div><div class="ln"><span class="g">mood.</span></div></div>'
         '<div class="sent" style="top:800px"><div class="ln">Podcasts for every</div>'
         '<div class="ln"><span class="rel"><span class="g it">question</span>'
         '<svg class="ul" viewBox="0 0 460 40" width="460" height="40"><path d="M6 24 C 90 6, 190 34, 300 16" fill="none" stroke="url(#ug)" stroke-width="7" stroke-linecap="round"/>'
         '<defs><linearGradient id="ug" x1="0" x2="1"><stop offset="0" stop-color="#1ED760"/><stop offset="1" stop-color="#17B890"/></linearGradient></defs></svg></span>'
         '<span style="opacity:.35;filter:blur(5px);display:inline-block;transform:translateY(14px)">.</span></div></div>')
# K4 — shared-axis re-flow (horizontal) + motion-stretch on the key word
S.append(bg(760, 820) +
         '<div class="sent" style="top:800px;transform:translateX(-900px);opacity:.22;filter:blur(10px)"><div class="ln">Podcasts for every</div><div class="ln"><span class="g">question.</span></div></div>'
         '<div class="sent" style="top:800px"><div class="ln"><span style="display:inline-block;transform:translateX(-8px)">Audiobooks</span></div>'
         '<div class="ln"><span style="display:inline-block;transform:translateX(10px);opacity:.95">for</span> '
         '<span style="display:inline-block;transform:translateX(22px);opacity:.85;filter:blur(1.2px)">every</span> '
         '<span class="rel" style="display:inline-block;transform:translateX(40px)">'
         '<span class="g gh" style="position:absolute;left:70px;top:0;opacity:.22;filter:blur(14px);transform:scaleX(1.5);transform-origin:left">commute.</span>'
         '<span class="g" style="display:inline-block;transform:scaleX(1.10) skewX(-7deg);transform-origin:left;filter:blur(1.2px)">commute.</span></span></div></div>'
         '<div class="streak" style="top:1012px;left:640px;width:520px"></div><div class="streak" style="top:1052px;left:720px;width:420px;opacity:.5"></div>')
# K5 — odometer number
def digit(cur, nxt, off):
    return (f'<span class="dg"><span class="dcol" style="transform:translateY({-off/2}%)"><b>{cur}</b><b>{nxt}</b></span></span>')
S.append(bg(540, 760) +
         '<div class="num">' + digit(7, 8, 0) + digit(6, 7, 93) + digit(6, 7, 56) + '</div>'
         '<div class="mil">million</div>'
         '<div class="ppl"><span>people</span> <span style="opacity:.75">already</span> <span style="opacity:.3;filter:blur(4px);display:inline-block;transform:translateY(12px)">pressed</span></div>')
# K6 — "play." alone, letter-spacing closing in
S.append(bg(540, 960) + '<div class="glow"></div>'
         '<div class="k6 gh" style="letter-spacing:.16em;margin-right:-.16em;opacity:.10;filter:blur(16px)">play</div>'
         '<div class="k6 gh" style="letter-spacing:.06em;margin-right:-.06em;opacity:.16;filter:blur(8px)">play</div>'
         '<div class="k6">play.</div>'
         '<div class="ppl" style="top:690px;opacity:.28;filter:blur(5px);transform:translateY(-26px)">people already pressed</div>')
# K7 — black: typed line + empty logo slot
S.append(bg(540, 900, dark=True) +
         '<div class="sent wh" style="top:700px"><div class="ln">Now it’s</div><div class="ln"><span class="g">your tur</span><span class="caret"></span></div></div>'
         '<div class="slot"></div>'
         '<div class="disc">Unofficial spec ad · not affiliated with Spotify</div>')

CSS = f"""
@font-face{{font-family:IT;font-weight:500;src:url(assets/inter-tight-latin-500-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:600;src:url(assets/inter-tight-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:IT;font-weight:700;src:url(assets/inter-tight-latin-700-normal.woff2) format('woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;background:#F5F5F2;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:IT,Inter,sans-serif;color:{INK};-webkit-font-smoothing:antialiased;font-feature-settings:'ss01','cv11'}}
.sc{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.bg{{position:absolute;inset:0;background:linear-gradient(180deg,#F8F8F5 0%,#F5F5F2 55%,#EFF0EC 100%)}}
.bg i{{position:absolute;width:1120px;height:1120px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,215,96,.13),rgba(30,215,96,.05) 55%,rgba(30,215,96,0));filter:blur(30px)}}
.bg b{{position:absolute;left:-200px;top:1300px;width:900px;height:900px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.9),rgba(255,255,255,0));filter:blur(40px)}}
.bg.dk{{background:radial-gradient(120% 80% at 50% 45%,#1A1A1A 0%,#121212 55%,#0B0B0B 100%)}}
.bg.dk i{{width:1040px;height:1040px;background:radial-gradient(closest-side,rgba(30,215,96,.16),rgba(30,215,96,.04) 60%,rgba(30,215,96,0))}}
.grain{{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(120% 85% at 50% 48%,rgba(0,0,0,0) 62%,rgba(0,0,0,.07) 100%);pointer-events:none}}
.g{{background:{G};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;padding:.08em .04em .14em;margin:-.08em -.04em -.14em}}
.rel{{position:relative;display:inline-block}}
.sent{{position:absolute;left:76px;right:76px;text-align:center;font-weight:600;font-size:108px;line-height:1.12;letter-spacing:-.038em;white-space:nowrap}}
.sent .ln{{display:block}}
.sent.wh{{color:#fff}}
.it{{display:inline-block;transform:skewX(-9deg) translateY(-3px) rotate(-1.2deg)}}
.ul{{position:absolute;left:-6px;bottom:-34px;overflow:visible}}
.ticks{{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:86px;opacity:.0}}
.k1{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-weight:700;font-size:640px;letter-spacing:-.06em;line-height:1;white-space:nowrap;margin-left:10px;filter:blur(1.2px)}}
.k1.gh{{margin-left:10px}}
.k1hint{{position:absolute;left:0;right:0;top:1330px;text-align:center;font-weight:600;font-size:104px;letter-spacing:-.035em;opacity:.12;filter:blur(12px);transform:translateY(40px)}}
.streak{{position:absolute;height:4px;border-radius:2px;background:linear-gradient(90deg,rgba(30,215,96,0),rgba(30,215,96,.35) 40%,rgba(23,184,144,0));filter:blur(2px)}}
.num{{position:absolute;left:0;right:0;top:560px;text-align:center;font-weight:700;font-size:440px;letter-spacing:-.05em;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap}}
.dg{{display:inline-block;height:1em;overflow:hidden;vertical-align:top;width:.56em;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 86%,transparent 100%)}}
.dcol{{display:block}}
.dcol b{{display:block;height:1em;line-height:1;font-weight:700;text-align:center}}
.dg:nth-child(3) .dcol{{filter:blur(5px)}}
.dg:nth-child(2) .dcol{{filter:blur(1.2px)}}
.mil{{position:absolute;left:0;right:0;top:1010px;text-align:center;font-weight:600;font-size:150px;letter-spacing:-.045em;line-height:1}}
.mil::first-letter{{}}
.ppl{{position:absolute;left:0;right:0;top:1210px;text-align:center;font-weight:500;font-size:62px;letter-spacing:-.02em;color:rgba(18,18,18,.72)}}
.glow{{position:absolute;left:140px;top:640px;width:800px;height:640px;border-radius:50%;background:radial-gradient(closest-side,rgba(30,215,96,.30),rgba(30,215,96,.08) 60%,rgba(30,215,96,0));filter:blur(40px)}}
.k6{{position:absolute;left:0;right:0;top:790px;text-align:center;font-weight:700;font-size:330px;letter-spacing:-.065em;line-height:1.1;white-space:nowrap;background:{G};-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;padding:0 .1em .2em}}
.caret{{display:inline-block;width:7px;height:.92em;margin-left:10px;border-radius:3px;background:#1ED760;vertical-align:-.1em;box-shadow:0 0 22px rgba(30,215,96,.8)}}
.slot{{position:absolute;left:465px;top:1130px;width:150px;height:150px;border-radius:50%;border:2px dashed rgba(255,255,255,.10)}}
.disc{{position:absolute;left:0;right:0;top:1750px;text-align:center;font-size:24px;font-weight:500;color:rgba(255,255,255,.38);letter-spacing:0}}
"""
N = len(S)
scenes = "".join(f'<div class="sc" id="s{k}">{s}{"" if k == N - 1 else chr(60) + "div class=vig></div>"}{GRAIN}</div>' for k, s in enumerate(S))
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
