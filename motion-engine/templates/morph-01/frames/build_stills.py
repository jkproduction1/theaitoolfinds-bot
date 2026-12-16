"""Airbnb · Morph · App #1 — STILLS (6 mid-motion states, 1 s each) for Jan's direction review.
Unofficial spec ad. Logo = assets/airbnb_logo.png (Jan-supplied, unchanged). Font: Plus Jakarta Sans (OFL, @fontsource).
Facts (news.airbnb.com, 2026 fall update + 2023 winter release): search in your own words (AI search), Guest Favorites,
side-by-side compare of wishlist homes with AI summaries. Listing details below are fictional UI content.
Render: python3 build_stills.py && npx hyperframes snapshot --at 0.5,1.5,2.5,3.5,4.5,5.5 --no-end
"""
from pathlib import Path

HERE = Path(__file__).parent
CORAL = "#FF5A5F"


def land(kind, w, h, uid):
    """Our own stylised landscape 'photos' drawn in SVG."""
    if kind == "lake":
        return f'''<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none"><defs>
<linearGradient id="sk{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3A6B"/><stop offset=".55" stop-color="#C9677A"/><stop offset="1" stop-color="#F6A27C"/></linearGradient>
<linearGradient id="wa{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9907E"/><stop offset="1" stop-color="#2B2E55"/></linearGradient></defs>
<rect width="{w}" height="{h*.62}" fill="url(#sk{uid})"/><circle cx="{w*.72}" cy="{h*.5}" r="{h*.09}" fill="#FFD8B0" opacity=".9"/>
<path d="M0 {h*.6} L{w*.18} {h*.36} L{w*.34} {h*.55} L{w*.52} {h*.3} L{w*.74} {h*.58} L{w} {h*.42} L{w} {h*.64} L0 {h*.64}Z" fill="#2E2C54"/>
<path d="M0 {h*.6} L{w*.12} {h*.47} L{w*.25} {h*.6} L{w*.42} {h*.44} L{w*.6} {h*.62} L{w} {h*.5} L{w} {h*.64} L0 {h*.64}Z" fill="#23223F"/>
<rect y="{h*.62}" width="{w}" height="{h*.38}" fill="url(#wa{uid})"/>
<rect x="{w*.6}" y="{h*.66}" width="{w*.24}" height="3" fill="#FFD8B0" opacity=".5"/><rect x="{w*.64}" y="{h*.72}" width="{w*.16}" height="3" fill="#FFD8B0" opacity=".3"/>
<g transform="translate({w*.16},{h*.5})"><path d="M0 {h*.12} L{w*.09} {h*.02} L{w*.18} {h*.12}Z" fill="#191A2E"/><rect x="{w*.02}" y="{h*.11}" width="{w*.14}" height="{h*.1}" fill="#1E1F35"/>
<rect x="{w*.065}" y="{h*.14}" width="{w*.04}" height="{h*.045}" fill="#FFC27A"/></g></svg>'''
    if kind == "pines":
        trees = "".join(f'<path d="M{x} {h*.9} L{x+22} {h*y} L{x+44} {h*.9}Z" fill="{c}"/>' for x, y, c in
                        [(-10, .35, "#1F3B33"), (30, .28, "#24463B"), (w - 80, .3, "#1F3B33"), (w - 40, .38, "#24463B"), (w * .38, .42, "#2B5245")])
        return f'''<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none"><defs>
<linearGradient id="ps{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FA7B8"/><stop offset="1" stop-color="#E7D7C0"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#ps{uid})"/><rect y="{h*.78}" width="{w}" height="{h*.22}" fill="#3C5A46"/>
<g transform="translate({w*.5},{h*.32})"><path d="M0 0 L{w*.2} {h*.5} L{-w*.2} {h*.5}Z" fill="#3A2A22"/><path d="M0 {h*.1} L{w*.13} {h*.5} L{-w*.13} {h*.5}Z" fill="#F2B36B"/>
<rect x="{-w*.015}" y="{h*.3}" width="{w*.03}" height="{h*.2}" fill="#3A2A22"/></g>{trees}</svg>'''
    return f'''<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none"><defs>
<linearGradient id="bs{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7B59A"/><stop offset="1" stop-color="#FCE3C9"/></linearGradient></defs>
<rect width="{w}" height="{h*.55}" fill="url(#bs{uid})"/><circle cx="{w*.3}" cy="{h*.48}" r="{h*.14}" fill="#FFF1DA"/>
<rect y="{h*.52}" width="{w}" height="{h*.2}" fill="#5FA9B9"/><rect y="{h*.58}" width="{w}" height="3" fill="#fff" opacity=".5"/>
<rect y="{h*.7}" width="{w}" height="{h*.3}" fill="#EBD3AE"/>
<g transform="translate({w*.56},{h*.36})"><rect width="{w*.3}" height="{h*.3}" fill="#FFFDF8"/><path d="M-10 0 L{w*.15} {-h*.12} L{w*.3+10} 0Z" fill="#E58C6E"/>
<rect x="{w*.04}" y="{h*.08}" width="{w*.08}" height="{h*.1}" fill="#8BC1CC"/><rect x="{w*.17}" y="{h*.08}" width="{w*.08}" height="{h*.1}" fill="#8BC1CC"/></g></svg>'''


SPARK = f'<svg viewBox="0 0 24 24" width="30" height="30"><path fill="{CORAL}" d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/></svg>'
HEART = f'<svg viewBox="0 0 24 24" width="40" height="40"><path fill="{CORAL}" d="M12 21s-7.5-4.6-9.6-9.2C1 8.6 3 5 6.6 5c2.1 0 3.6 1.2 5.4 3.2C13.8 6.2 15.3 5 17.4 5 21 5 23 8.6 21.6 11.8 19.5 16.4 12 21 12 21z"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" width="46" height="46"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M15.5 15.5L21 21" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" width="74" height="74"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def cursor(x, y, dark=True, s=1.0):
    f, st = ("#fff", "#0E1220") if dark else ("#191919", "#fff")
    return (f'<svg class="cur" style="left:{x}px;top:{y}px;transform:scale({s})" viewBox="0 0 40 52" width="56" height="72">'
            f'<path d="M3 3 L3 41 L13 31 L20 48 L27 45 L20 29 L34 29 Z" fill="{f}" stroke="{st}" stroke-width="3" stroke-linejoin="round"/></svg>')


def card_row(kind, uid, title, meta, sub, badge=False, style=""):
    b = f'<div class="badge" id="bdg{uid}">{SPARK}<span>Guest favorite</span></div>' if badge else ""
    return f'''<div class="hcard" style="{style}"><div class="ph">{land(kind, 250, 210, uid)}</div>
<div class="hc"><div class="ht">{title}</div><div class="hm">{meta}</div><div class="hs">{sub}</div></div>{b}</div>'''


def caption(text, key, dark=True, y=1560):
    words = text.split(" ")
    out = " ".join(f'<b>{w}</b>' if w.strip(".,") in key else w for w in words)
    return f'<div class="cap {"dk" if dark else "lt"}" style="top:{y}px">{out}</div>'


S = []
# S1 — search pill, typing
S.append(f'''<div class="sc dark" id="s0"><div class="glow"></div>
<div class="pillwrap"><div class="ring"></div><div class="pill press">
<div class="sbtn">{SEARCH}</div><div class="ptx"><div class="plab">Where to?</div><div class="ptyp">cabin by a lake, 4 friends, June<i class="car"></i></div></div></div></div>
{cursor(760, 905)}{caption("Search in your own words.", {"own", "words"})}</div>''')

# S2 — pill → tall rect (container transform), cards rising
S.append(f'''<div class="sc dark" id="s1"><div class="glow"></div>
<div class="ghostpill"></div>
<div class="rect" style="top:330px;height:1100px">
<div class="qchip">{SEARCH.replace('46','30')}<span>cabin by a lake · 4 friends · June</span></div>
{card_row("lake", "a", "Lakeside cabin", "Sleeps 6 · 3 bedrooms", "Jun 12–15", True, "top:150px")}
{card_row("pines", "b", "A-frame in the pines", "Sleeps 4 · 2 bedrooms", "Jun 12–15", False, "top:440px;transform:translateY(34px);opacity:.92;filter:blur(1.5px)")}
{card_row("beach", "c", "Beach house", "Sleeps 5 · 2 bedrooms", "Jun 13–16", False, "top:730px;transform:translateY(120px);opacity:.3;filter:blur(7px)")}
</div>{caption("Find a place people love.", {"love"})}</div>''')

# S3 — two hearted cards merging into Compare
col = lambda kind, uid, t, lines: (f'<div class="ccol"><div class="cph">{land(kind, 360, 230, uid)}<div class="hrt">{HEART}</div></div>'
                                   f'<div class="ct">{t}</div>' + "".join(f'<div class="ai">{SPARK}<span>{l}</span></div>' for l in lines) + '</div>')
S.append(f'''<div class="sc dark" id="s2"><div class="glow"></div>
<div class="cmp"><div class="chd"><span>Compare</span><em>{SPARK}AI summary</em></div><div class="ccols">
{col("lake", "d", "Lakeside cabin", ["Lake view from the deck", "Sleeps 6 · 3 bedrooms", "10 min to the trail"])}
<div class="cdiv"></div>
{col("pines", "e", "A-frame in the pines", ["Wood stove & sauna", "Sleeps 4 · 2 bedrooms", "Quiet pine forest"])}
</div><div class="cres">Reserve</div></div>
<div class="mghost l"></div><div class="mghost r"></div>
{caption("Compare them side by side.", {"side", "by"})}</div>''')

# S4 — Reserve pressed → light wave (dark→light flip)
S.append(f'''<div class="sc dark" id="s3"><div class="glow"></div>
<div class="cmp dim" style="transform:scale(.94);filter:blur(5px);opacity:.55"><div class="chd"><span>Compare</span></div></div>
<div class="wave"></div><div class="resbtn">Reserve</div>
{cursor(660, 1262, False, .92)}</div>''')

# S5 — confirmation card shrinking toward the logo (light)
S.append(f'''<div class="sc light" id="s4"><div class="lglow"></div>
<div class="conf"><div class="cc">{CHECK}</div><div class="cy">You're going</div><div class="cd">Lakeside cabin · Jun 12–15</div>
<div class="cg"><i style="background:#F3B49C">M</i><i style="background:#B9C9E8">J</i><i style="background:#C8E0C3">A</i><i style="background:#EAD2F0">S</i><span>4 guests</span></div></div>
<div class="sh1"></div><div class="sh2"></div></div>''')

# S6 — end card
S.append(f'''<div class="sc light" id="s5"><div class="lglow"></div>
<img class="logo" src="assets/airbnb_logo.png" alt="">
<div class="tag">Your next trip, <b>a few taps away.</b></div>
<div class="disc">Unofficial spec ad · not affiliated with Airbnb</div></div>''')

CSS = f"""
@font-face{{font-family:PJ;font-weight:500;src:url(assets/plus-jakarta-sans-latin-500-normal.woff2)}}
@font-face{{font-family:PJ;font-weight:700;src:url(assets/plus-jakarta-sans-latin-700-normal.woff2)}}
@font-face{{font-family:PJ;font-weight:800;src:url(assets/plus-jakarta-sans-latin-800-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body,#root{{width:1080px;height:1920px;overflow:hidden;background:#0E1220;font-family:PJ,sans-serif;-webkit-font-smoothing:antialiased}}
.sc{{position:absolute;inset:0;opacity:0;overflow:hidden}}
.dark{{background:radial-gradient(120% 70% at 50% 40%,#18203A 0%,#0E1220 60%,#090C16 100%)}}
.light{{background:radial-gradient(110% 70% at 50% 45%,#FFFDFA 0%,#FBF6EF 60%,#F3ECE2 100%)}}
.glow{{position:absolute;left:-200px;top:1100px;width:1480px;height:1100px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.30),rgba(255,90,95,.10) 55%,rgba(255,90,95,0))}}
.lglow{{position:absolute;left:-100px;top:500px;width:1280px;height:1000px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.10),rgba(255,90,95,0))}}
.cap{{position:absolute;left:76px;right:76px;text-align:center;font-weight:700;font-size:62px;letter-spacing:-.025em;line-height:1.1}}
.cap.dk{{color:rgba(255,255,255,.92)}}.cap.lt{{color:#1B1B1F}}.cap b{{color:{CORAL};font-weight:800}}
.cur{{position:absolute;transform-origin:0 0;filter:drop-shadow(0 6px 10px rgba(0,0,0,.35))}}
/* S1 */
.pillwrap{{position:absolute;left:90px;top:790px;width:900px;height:170px}}
.pill{{position:absolute;inset:0;border-radius:85px;background:linear-gradient(180deg,#232B45,#1A2036);display:flex;align-items:center;gap:30px;padding:0 44px 0 26px;
 box-shadow:0 0 0 1.5px rgba(255,255,255,.09),0 0 0 6px rgba(255,90,95,.10),0 30px 70px -20px rgba(0,0,0,.8),0 20px 80px -30px rgba(255,90,95,.55)}}
.pill.press{{transform:scale(.985)}}
.sbtn{{width:118px;height:118px;border-radius:50%;background:{CORAL};display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 10px 30px -6px rgba(255,90,95,.7)}}
.plab{{font-size:30px;font-weight:700;color:#8F97B3;letter-spacing:.01em}}
.ptyp{{font-size:46px;font-weight:700;color:#fff;letter-spacing:-.02em;white-space:nowrap;margin-top:6px}}
.car{{display:inline-block;width:4px;height:48px;background:{CORAL};margin-left:4px;vertical-align:-9px;border-radius:2px}}
.ring{{position:absolute;left:640px;top:62px;width:170px;height:170px;margin:-85px 0 0 -85px;border-radius:50%;border:3px solid rgba(255,255,255,.35);transform:scale(.7);opacity:.7}}
/* S2 */
.ghostpill{{position:absolute;left:90px;top:790px;width:900px;height:170px;border-radius:85px;border:2px solid rgba(255,255,255,.10);filter:blur(6px);opacity:.5}}
.rect{{position:absolute;left:120px;width:840px;border-radius:64px;background:linear-gradient(180deg,#202842,#171D31);
 box-shadow:0 0 0 1.5px rgba(255,255,255,.08),0 40px 90px -20px rgba(0,0,0,.85),0 30px 120px -40px rgba(255,90,95,.45);overflow:hidden}}
.qchip{{position:absolute;left:44px;top:44px;height:70px;padding:0 28px 0 20px;border-radius:35px;background:rgba(255,255,255,.07);display:flex;align-items:center;gap:14px;
 font-size:30px;font-weight:700;color:#C9CEE0;white-space:nowrap}}
.hcard{{position:absolute;left:44px;width:752px;height:250px;border-radius:36px;background:#FFFDFA;display:flex;gap:28px;padding:20px;box-shadow:0 22px 50px -18px rgba(0,0,0,.6)}}
.ph{{width:250px;height:210px;border-radius:24px;overflow:hidden;flex:none}}
.hc{{padding-top:22px}}.ht{{font-size:40px;font-weight:800;color:#1B1B1F;letter-spacing:-.02em}}
.hm{{font-size:30px;font-weight:500;color:#6B6B73;margin-top:12px}}.hs{{font-size:30px;font-weight:700;color:#1B1B1F;margin-top:10px}}
.badge{{position:absolute;right:-14px;top:-26px;height:62px;padding:0 24px 0 16px;border-radius:31px;background:#fff;display:flex;align-items:center;gap:10px;
 font-size:28px;font-weight:800;color:#1B1B1F;box-shadow:0 0 0 2px {CORAL},0 14px 30px -8px rgba(255,90,95,.6);transform:scale(1.06) rotate(-3deg)}}
/* S3 */
.cmp{{position:absolute;left:70px;top:300px;width:940px;height:1130px;border-radius:60px;background:#FFFDFA;box-shadow:0 50px 110px -30px rgba(0,0,0,.85),0 30px 130px -40px rgba(255,90,95,.5)}}
.chd{{display:flex;align-items:center;justify-content:space-between;padding:50px 54px 30px;font-size:54px;font-weight:800;color:#1B1B1F;letter-spacing:-.03em}}
.chd em{{font-style:normal;display:flex;align-items:center;gap:8px;font-size:28px;font-weight:700;color:{CORAL};background:rgba(255,90,95,.08);padding:12px 20px 12px 14px;border-radius:28px}}
.ccols{{display:flex;padding:0 36px;gap:0}}.cdiv{{width:2px;background:#EEE7DE;margin:0 22px}}
.ccol{{width:410px}}.cph{{position:relative;width:410px;height:300px;border-radius:30px;overflow:hidden}}.cph svg{{width:100%;height:100%}}
.hrt{{position:absolute;right:16px;top:16px;width:68px;height:68px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px -6px rgba(0,0,0,.35)}}
.ct{{font-size:38px;font-weight:800;color:#1B1B1F;letter-spacing:-.02em;margin:28px 6px 18px;line-height:1.15}}
.ai{{display:flex;align-items:flex-start;gap:10px;font-size:30px;font-weight:500;color:#45454D;margin:0 6px 18px;line-height:1.25}}.ai svg{{flex:none;margin-top:2px}}
.mghost{{position:absolute;top:420px;width:300px;height:500px;border-radius:40px;background:rgba(255,253,250,.10);filter:blur(16px)}}
.mghost.l{{left:-120px}}.mghost.r{{right:-120px}}
.cres{{position:absolute;left:270px;bottom:44px;width:400px;height:120px;border-radius:60px;background:{CORAL};color:#fff;font-size:46px;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px -12px rgba(255,90,95,.75)}}
/* S4 */
.wave{{position:absolute;left:540px;top:1250px;width:2300px;height:2300px;margin:-1150px 0 0 -1150px;border-radius:50%;
 background:radial-gradient(closest-side,#FFFDFA 0%,#FBF6EF 92%,rgba(255,90,95,.55) 99%,rgba(255,90,95,0) 100%);transform:scale(.62)}}
.resbtn{{position:absolute;left:340px;top:1180px;z-index:2;width:400px;height:140px;border-radius:70px;background:{CORAL};color:#fff;font-size:52px;font-weight:800;
 display:flex;align-items:center;justify-content:center;letter-spacing:-.01em;transform:scale(.94);z-index:2;box-shadow:0 20px 60px -10px rgba(255,90,95,.8)}}
/* S5 */
.conf{{position:absolute;left:120px;top:560px;width:840px;height:680px;border-radius:64px;background:#fff;text-align:center;padding-top:70px;transform:scale(.94);
 box-shadow:0 0 0 1.5px rgba(27,27,31,.05),0 50px 100px -30px rgba(60,30,20,.35),0 20px 90px -30px rgba(255,90,95,.35)}}
.cc{{width:150px;height:150px;border-radius:50%;background:{CORAL};margin:0 auto;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 40px -10px rgba(255,90,95,.7)}}
.cy{{font-size:88px;font-weight:800;color:#1B1B1F;letter-spacing:-.035em;margin-top:44px}}
.cd{{font-size:40px;font-weight:600;color:#6B6B73;margin-top:16px}}
.cg{{display:flex;align-items:center;justify-content:center;gap:0;margin-top:44px}}
.cg i{{font-style:normal;width:64px;height:64px;border-radius:50%;margin-left:-14px;border:4px solid #fff;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;color:#2a2a30}}
.cg span{{font-size:30px;font-weight:700;color:#45454D;margin-left:18px}}
.sh1,.sh2{{position:absolute;left:120px;width:840px;border-radius:64px;border:2px solid rgba(255,90,95,.18);filter:blur(4px)}}
.sh1{{top:560px;height:680px;transform:scale(.88);opacity:.6}}.sh2{{top:520px;height:760px;transform:scale(.96);opacity:.3}}
/* S6 */
.logo{{position:absolute;left:220px;top:780px;width:640px;height:auto}}
.tag{{position:absolute;left:76px;right:76px;top:1060px;text-align:center;font-size:54px;font-weight:700;color:#1B1B1F;letter-spacing:-.025em}}
.tag b{{color:{CORAL};font-weight:800}}
.disc{{position:absolute;left:76px;right:76px;top:1760px;text-align:center;font-size:24px;font-weight:500;color:#9A938A}}
"""

N = len(S)
JS = "const tl=gsap.timeline({paused:true});" + "".join(
    f"tl.set('#s{k}',{{opacity:{1 if k == 0 else 0}}},0);" + (f"tl.set('#s{k}',{{opacity:1}},{k});" if k else "") +
    (f"tl.set('#s{k}',{{opacity:0}},{k+1});" if k < N - 1 else "") for k in range(N)) + \
    f"tl.to({{}},{{duration:0.001}},{N}-0.001);window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);"

html = (f'<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">'
        f'<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{N}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{N}" data-track-index="1" style="position:absolute;inset:0">{"".join(S)}</div>'
        f'</div><script>{JS}</script></body></html>')
(HERE / "index.html").write_text(html)
print("ok", N)
