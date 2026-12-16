"""Airbnb · Morph · App #1 — STILLS v5 (no captions, no arc, smaller bevelled panel, LIGHT end card; readable near-solid cards + coral horizon arc; premium look, darker glass, symbol-only end card, principles.md §H): 6 mid-motion states, 1 s each.
Unofficial spec ad. Logo = assets/airbnb_logo.png (Jan-supplied, unchanged). Fonts: Geist + Instrument Serif (OFL, @fontsource).
Facts (news.airbnb.com, 2026 fall update + 2023 winter release): search in your own words, Guest Favorites; Stays /
Experiences / Services. Listing rows are fictional UI content.
Render: python3 build_stills_v2.py && cd v2 && npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5,2.5,3.5,4.5,5.5
"""
from pathlib import Path

HERE = Path(__file__).parent / "v5"
C = "#FF5A5F"          # brand coral (measured from logo)
BG = "#0B0A0C"

GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')


def aurora(seed, cx=540, cy=1100, k=1.0, extra=""):
    """layered blurred blobs/ribbons: coral core, plum depth, warm amber hint; rotated per scene (= motion)."""
    r = seed * 23
    return f'''<div class="aur" style="transform:rotate({r % 40 - 20}deg) scale({k})">
<div class="blob" style="left:{cx-520}px;top:{cy-380}px;width:1040px;height:760px;background:radial-gradient(closest-side,rgba(255,90,95,.95),rgba(255,90,95,0));filter:blur(90px)"></div>
<div class="blob" style="left:{cx-700+seed*40}px;top:{cy-120}px;width:900px;height:520px;background:radial-gradient(closest-side,rgba(150,20,95,.95),rgba(150,20,95,0));filter:blur(110px)"></div>
<div class="blob" style="left:{cx+40-seed*30}px;top:{cy-560}px;width:700px;height:620px;background:radial-gradient(closest-side,rgba(255,110,140,.42),rgba(255,110,140,0));filter:blur(120px)"></div>
<div class="rib" style="left:{cx-560}px;top:{cy-260}px;transform:rotate({-28+seed*9}deg)"></div>
<div class="rib r2" style="left:{cx-380}px;top:{cy-60}px;transform:rotate({18-seed*7}deg)"></div>{extra}</div>'''


SEARCH = '<svg viewBox="0 0 24 24" width="54" height="54"><circle cx="10.5" cy="10.5" r="6.6" fill="none" stroke="rgba(255,255,255,.92)" stroke-width="1.7"/><path d="M15.4 15.4L20.5 20.5" stroke="rgba(255,255,255,.92)" stroke-width="1.7" stroke-linecap="round"/></svg>'
SPARK = f'<svg viewBox="0 0 24 24" width="26" height="26"><path fill="{C}" d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/></svg>'


def arc(top=1620, seed=0):
    """glowing coral horizon arc: edge of a huge circle low in the frame (the stage the UI sits on)"""
    return (f'<div class="arc" style="left:{-610+seed*6}px;top:{top}px"></div>'
            f'<div class="arc soft" style="left:{-610+seed*6}px;top:{top}px"></div>')


def under(x, y, w, h):
    """coral glow bleeding from under a card"""
    return f'<div class="under" style="left:{x+w*.12}px;top:{y+h*.55}px;width:{w*.76}px;height:{h*.6}px"></div>'


def cap(text, key, y=1440):
    t = text.replace(key, f'<b>{key}</b>')
    return f'<div class="cap" style="top:{y}px">{t}</div>'


def cursor(x, y, s=1.0, press=False):
    """touch tap ring (phone), no desktop arrow"""
    k = .86 if press else 1.0
    return (f'<div class="tap" style="left:{x-48}px;top:{y-48}px;transform:scale({k*s})"></div>'
            + (f'<div class="tapw" style="left:{x-80}px;top:{y-80}px"></div>' if press else ''))


S = []
# S1 — wide: pill emerging from the glow
S.append(aurora(0, cy=1000, k=.95) + f'''
{under(81, 880, 918, 196)}
<div class="glass pill" style="left:81px;top:880px;width:918px;height:196px;transform:translateY(12px) scale(.98)">
  <div class="pin">{SEARCH}<span class="ph">Where to?</span></div></div>
{cursor(860, 1010)}''')

# S2 — extreme close-up (match cut on the typed words), depth of field
S.append(aurora(1, cy=1150, k=1.25) + f'''
<div class="xcu">
  <div class="xedge t"></div><div class="xedge b"></div>
  <div class="xtxt"><span class="dof">by a </span><span>lake, 4 fr</span><span class="car"></span></div>
</div>''')

# S3 — pill morphed into a glass panel with 3 minimal rows, one lighting up
rows = [("Lakeside cabin", "Jun 12–15", "$240", True), ("A-frame in the pines", "Jun 12–15", "$210", False),
        ("Beach house", "Jun 13–16", "$265", False)]
rh = "".join(f'''<div class="row{' hot' if hot else ''}{' first' if i == 0 else ''}" style="opacity:{1 if i < 2 else .45};transform:translateY({0 if i < 2 else 26}px)">
<div class="rl"><div class="rt">{n}</div><div class="rm">{m}</div>{f'<div class="tag">{SPARK}<span>Guest favorite</span></div>' if hot else ''}</div>
<div class="pr"><span class="pv">{pr}</span><span class="pn">/ night</span></div></div>'''
             for i, (n, m, pr, hot) in enumerate(rows))
S.append(aurora(2, cy=1040, k=1.0) + f'''
{under(140, 530, 800, 860)}
<div class="glass panel" style="left:140px;top:530px;width:800px;height:860px"><div class="rim"></div>
  <div class="q">{SEARCH}<span>cabin by a lake · 4 friends · June</span></div>{rh}</div>''')

# S4 — Reserve pressed, igniting; light streak launching
S.append(aurora(3, cy=1000, k=1.1) + f'''
<svg class="streak" width="1080" height="1920" viewBox="0 0 1080 1920">
  <defs><linearGradient id="sg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{C}" stop-opacity="0"/><stop offset=".55" stop-color="{C}"/><stop offset="1" stop-color="#FFE3D6"/></linearGradient>
  <filter id="gw" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
  <filter id="mb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5 1"/></filter></defs>
  <path d="M560 990 C 700 900, 820 760, 960 560" stroke="url(#sg)" stroke-width="46" fill="none" filter="url(#gw)" opacity=".9"/>
  <path d="M560 990 C 700 900, 820 760, 960 560" stroke="url(#sg)" stroke-width="7" fill="none" stroke-linecap="round" filter="url(#mb)"/>
  <circle cx="960" cy="560" r="16" fill="#FFF3EC" filter="url(#mb)"/></svg>
<div class="btn" style="left:280px;top:910px;width:520px;height:160px;transform:scale(.955)"><span>Reserve</span></div>
{cursor(700, 1040, .92, press=True)}''')

# S5 — streak curling, "You're going." forming from light
S.append(aurora(4, cy=980, k=1.0) + f'''
<svg class="streak" width="1080" height="1920" viewBox="0 0 1080 1920">
  <defs><linearGradient id="sg5" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C}" stop-opacity="0"/><stop offset=".6" stop-color="{C}"/><stop offset="1" stop-color="#FFE3D6"/></linearGradient>
  <filter id="gw5" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter></defs>
  <path d="M120 1240 C 260 1300, 420 1160, 380 1060 C 340 960, 220 1010, 250 1090 C 290 1190, 560 1140, 960 1010" stroke="url(#sg5)" stroke-width="40" fill="none" filter="url(#gw5)" opacity=".85"/>
  <path d="M120 1240 C 260 1300, 420 1160, 380 1060 C 340 960, 220 1010, 250 1090 C 290 1190, 560 1140, 960 1010" stroke="url(#sg5)" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
<div class="going"><span>You’re </span><span class="ga">going.</span></div>''')

# S6 — DARK end card: dark "liquid glass" tile (aurora refracting through), Belo (pixel crop, unchanged) inside
S.append(aurora(5, cy=1180, k=.55) + '''<div class="calm2"></div><div class="hot2"></div><div class="lgu"></div>
<div class="lg"><div class="lgsheen"></div><img src="assets/airbnb_symbol.png" alt=""></div>
<div class="disc">Unofficial spec ad · not affiliated with Airbnb</div>''')

CSS = f"""
@font-face{{font-family:Geist;font-weight:300;src:url(assets/geist-latin-300-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:400;src:url(assets/geist-latin-400-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:500;src:url(assets/geist-latin-500-normal.woff2)}}
@font-face{{font-family:'Instrument Serif';font-style:normal;src:url(assets/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:'Instrument Serif';font-style:italic;src:url(assets/instrument-serif-latin-400-italic.woff2)}}
html,body{{margin:0;background:{BG};width:1080px;height:1920px;overflow:hidden}}
#root{{position:relative;width:1080px;height:1920px;background:{BG};overflow:hidden;font-family:Geist,sans-serif;color:#fff}}
.sc{{position:absolute;inset:0;overflow:hidden;background:radial-gradient(120% 70% at 50% 60%,#140A12 0%,{BG} 60%)}}
.aur{{position:absolute;inset:-200px;transform-origin:50% 55%}}
.blob{{position:absolute;border-radius:50%;mix-blend-mode:screen}}
.rib{{position:absolute;width:1120px;height:150px;border-radius:50%;background:linear-gradient(90deg,rgba(255,90,95,0),rgba(255,120,110,.55),rgba(255,90,95,0));filter:blur(38px);mix-blend-mode:screen}}
.rib.r2{{width:900px;height:110px;background:linear-gradient(90deg,rgba(150,30,90,0),rgba(190,50,110,.5),rgba(150,30,90,0))}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(110% 80% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%)}}
#s5 .vig{{background:radial-gradient(90% 65% at 50% 50%,rgba(0,0,0,0) 35%,rgba(0,0,0,.85) 100%)}}
.glass{{position:absolute;background:linear-gradient(180deg,rgba(28,19,26,.92),rgba(18,13,18,.9));backdrop-filter:blur(40px) saturate(120%);
 -webkit-backdrop-filter:blur(34px) saturate(140%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),inset 0 2px 0 rgba(255,255,255,.12),inset 0 -40px 80px -40px rgba(255,90,95,.18),0 40px 90px -30px rgba(0,0,0,.85)}}
.pill{{border-radius:98px;box-shadow:inset 0 0 0 1px rgba(255,190,185,.32),inset 0 2px 0 rgba(255,255,255,.14),0 0 50px rgba(255,90,95,.28),0 40px 90px -30px rgba(0,0,0,.8)}}
.pin{{position:absolute;left:58px;top:0;bottom:0;display:flex;align-items:center;gap:30px}}
.ph{{font-size:74px;font-weight:400;letter-spacing:-.02em;color:rgba(255,255,255,.86)}}
.cap{{position:absolute;left:0;right:0;text-align:center;font-size:62px;font-weight:400;letter-spacing:-.03em;color:#fff}}
.cap b{{font-weight:500;color:#FF9A9C;text-shadow:0 0 22px rgba(255,90,95,.55)}}
.cap{{text-shadow:0 2px 14px rgba(0,0,0,.85),0 0 40px rgba(0,0,0,.6)}}
.cur{{position:absolute;transform-origin:0 0;filter:drop-shadow(0 6px 14px rgba(0,0,0,.5))}}
.ring{{position:absolute;width:72px;height:72px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,200,190,.55),0 0 30px rgba(255,90,95,.7)}}
.xcu{{position:absolute;left:-40px;right:-40px;top:620px;height:680px}}
.xedge{{position:absolute;left:0;right:0;height:3px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.55) 30%,rgba(255,255,255,.2));filter:blur(.6px)}}
.xedge.t{{top:40px;box-shadow:0 -30px 60px rgba(255,90,95,.25)}} .xedge.b{{bottom:40px}}
.xcu::before{{content:'';position:absolute;left:0;right:0;top:40px;bottom:40px;background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.02));backdrop-filter:blur(30px)}}
.xtxt{{position:absolute;left:-330px;top:0;bottom:0;display:flex;align-items:center;white-space:nowrap;font-size:230px;font-weight:400;letter-spacing:-.045em;color:#fff;text-shadow:0 0 40px rgba(255,140,130,.25)}}
.xtxt .dof{{filter:blur(9px);opacity:.75}}
.car{{display:inline-block;width:10px;height:230px;margin-left:18px;background:{C};border-radius:5px;box-shadow:0 0 30px {C},0 0 70px rgba(255,90,95,.7)}}
.panel{{border-radius:64px;padding:0}}
.q{{position:absolute;left:48px;top:46px;display:flex;align-items:center;gap:18px;font-size:34px;color:rgba(255,255,255,.82);letter-spacing:-.01em}}
.q svg{{width:36px;height:36px}}
.row{{position:relative;margin:0 28px;height:190px;border-radius:40px;display:flex;align-items:center;justify-content:space-between;padding:0 38px;box-sizing:border-box}}
.row.hot{{height:240px}}
.row.first{{margin-top:128px}}
.row+.row{{margin-top:22px;box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}}
.rt{{white-space:nowrap;font-size:48px;font-weight:500;letter-spacing:-.03em;color:#fff}} .rm{{white-space:nowrap;font-size:34px;color:rgba(255,255,255,.8);margin-top:10px;letter-spacing:-.01em}}
.row.hot{{background:linear-gradient(90deg,rgba(255,90,95,.16),rgba(255,90,95,.05));box-shadow:inset 0 0 0 1.5px rgba(255,120,115,.7),0 0 60px rgba(255,90,95,.35)}}
.tag{{position:relative;margin-top:16px;width:fit-content;display:flex;align-items:center;gap:8px;padding:12px 22px;border-radius:34px;font-size:36px;font-weight:500;
 background:rgba(20,8,12,.85);box-shadow:inset 0 0 0 1.5px rgba(255,150,140,.8);color:#fff;transform:scale(.97)}}
.btn{{position:absolute;border-radius:80px;display:flex;align-items:center;justify-content:center;background:radial-gradient(120% 140% at 50% 0%,#FF8A86,{C} 55%,#D93A46);
 box-shadow:0 0 0 1px rgba(255,220,214,.6) inset,0 0 70px rgba(255,90,95,.85),0 0 160px rgba(255,90,95,.55)}}
.btn span{{font-size:64px;font-weight:500;letter-spacing:-.02em;color:#fff}}
.streak{{position:absolute;left:0;top:0;mix-blend-mode:screen}}
.going{{position:absolute;left:0;right:0;top:860px;text-align:center;font-family:'Instrument Serif',serif;font-size:190px;letter-spacing:-.02em;line-height:1;
 color:#FFF4EF;text-shadow:0 0 26px rgba(255,90,95,.9),0 0 80px rgba(255,90,95,.55)}}
.going .ga{{font-style:italic;filter:blur(3px);opacity:.82}}
.lglow{{position:absolute;left:190px;top:610px;width:700px;height:700px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.55),rgba(255,90,95,0));filter:blur(60px)}}
.logo{{position:absolute;left:190px;top:760px;width:700px;filter:drop-shadow(0 0 22px rgba(255,90,95,.55))}}
.swap{{position:absolute;left:0;right:0;top:1060px;height:170px;text-align:center;font-family:'Instrument Serif',serif;font-size:120px;color:#fff}}
.swap span{{position:absolute;left:0;right:0}}
.swap .out{{top:-34px;opacity:.28;filter:blur(8px)}}
.swap .in{{top:44px;opacity:.85;filter:blur(2.5px);font-style:italic;text-shadow:0 0 30px rgba(255,90,95,.6)}}
.tile{{left:340px;top:760px;width:400px;height:400px;border-radius:96px;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 1.5px rgba(255,190,185,.35),inset 0 1px 0 rgba(255,255,255,.3),0 0 90px rgba(255,90,95,.45),0 40px 90px -30px rgba(0,0,0,.8)}}
.tile img{{width:204px;height:auto;filter:drop-shadow(0 0 18px rgba(255,90,95,.55))}}
.tap{{position:absolute;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.55),rgba(255,255,255,.18) 60%,rgba(255,255,255,0) 72%);box-shadow:0 0 0 2px rgba(255,255,255,.7),0 0 30px rgba(255,140,140,.6)}}
.tapw{{position:absolute;width:160px;height:160px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,190,185,.45);opacity:.7}}
.pr{{display:flex;align-items:baseline;gap:8px;white-space:nowrap;flex:none}} .rl{{min-width:0}} .pv{{font-size:50px;font-weight:300;letter-spacing:-.04em;color:#fff}} .pn{{font-size:28px;color:rgba(255,255,255,.7)}}
.row.hot .pv{{font-size:88px;font-weight:300;text-shadow:0 0 30px rgba(255,90,95,.35)}}
.arc{{position:absolute;width:2300px;height:2300px;border-radius:50%;box-shadow:0 0 0 5px rgba(255,140,140,.95),0 0 40px 10px rgba(255,90,95,.8),0 0 140px 40px rgba(255,90,95,.45);
 background:radial-gradient(closest-side,#0B0A0C 96%,rgba(11,10,12,0))}}
.arc.soft{{box-shadow:0 0 260px 80px rgba(200,40,110,.30);background:none;filter:blur(8px)}}
.under{{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.85),rgba(255,90,95,0));filter:blur(46px)}}
.cap{{background:none}}
.rim{{position:absolute;left:12%;right:12%;top:0;height:1.5px;background:linear-gradient(90deg,rgba(255,90,95,0),rgba(255,140,140,.75),rgba(255,90,95,0));z-index:2}}
.panel{{box-shadow:inset 0 0 0 1px rgba(255,255,255,.18),inset 0 1.5px 0 rgba(255,255,255,.22),inset 0 -2px 0 rgba(0,0,0,.55),inset 0 -50px 90px -50px rgba(255,90,95,.16),0 40px 90px -30px rgba(0,0,0,.85)!important}}
.flood{{position:absolute;right:-420px;top:640px;width:900px;height:900px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,244,238,.85),rgba(255,200,190,.35) 45%,rgba(255,150,150,0));filter:blur(30px);mix-blend-mode:screen}}
.light{{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 48%,#FFF7F3 0%,#F7EFEA 60%,#EFE5DF 100%)}}
.lglow2{{position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.22),rgba(255,90,95,0));filter:blur(50px)}}
.ltile{{position:absolute;left:410px;top:830px;width:260px;height:260px;border-radius:64px;background:linear-gradient(180deg,#FFFFFF,#FBF7F5);display:flex;align-items:center;justify-content:center;
 box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 0 40px rgba(255,220,210,.45),0 0 120px rgba(255,90,95,.35),0 30px 60px -20px rgba(0,0,0,.6)}}
.ltile img{{width:128px;height:auto}}
.disc.dk{{color:rgba(40,28,32,.45)}}
.calm{{position:absolute;inset:0;background:radial-gradient(42% 26% at 50% 50%,rgba(11,10,12,.85),rgba(11,10,12,0))}}
.halo{{position:absolute;left:280px;top:700px;width:520px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,236,228,.55),rgba(255,160,150,.28) 45%,rgba(255,90,95,0));filter:blur(28px)}}
.calm2{{position:absolute;inset:0;background:radial-gradient(48% 30% at 50% 50%,rgba(6,5,7,0) 20%,rgba(6,5,7,.80) 70%,rgba(4,3,5,.96) 100%)}}
.hot2{{position:absolute;left:300px;top:720px;width:480px;height:480px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,110,115,.95),rgba(200,40,110,.55) 50%,rgba(150,20,95,0));filter:blur(34px);mix-blend-mode:screen}}
.lgu{{position:absolute;left:330px;top:880px;width:420px;height:300px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,90,95,.7),rgba(255,90,95,0));filter:blur(40px)}}
.lg{{position:absolute;left:410px;top:830px;width:260px;height:260px;border-radius:70px;overflow:hidden;display:flex;align-items:center;justify-content:center;
 background:linear-gradient(145deg,rgba(30,18,26,.70),rgba(10,6,9,.86) 55%,rgba(3,2,3,.93));
 backdrop-filter:blur(16px) saturate(160%);-webkit-backdrop-filter:blur(16px) saturate(160%);
 box-shadow:inset 3px 3px 1px -1px rgba(255,255,255,1),inset 7px 9px 14px -6px rgba(255,255,255,.45),inset 0 0 0 1px rgba(255,255,255,.55),
  inset -6px -8px 14px -2px rgba(0,0,0,.85),inset -2px -2px 1px -1px rgba(255,170,165,.35),
  0 34px 60px -18px rgba(0,0,0,.75),0 0 70px rgba(255,90,95,.30)}}
.lgsheen{{position:absolute;left:-20%;top:-40%;width:140%;height:76%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.20),rgba(255,255,255,.04) 70%,rgba(255,255,255,0));transform:rotate(-8deg)}}
.lg img{{position:relative;width:132px;height:auto;filter:drop-shadow(0 0 12px rgba(255,90,95,.8)) drop-shadow(0 0 28px rgba(255,90,95,.45)) brightness(1.08)}}
.disc{{position:absolute;left:0;right:0;top:1700px;text-align:center;font-size:24px;color:rgba(255,255,255,.4);letter-spacing:.01em}}
"""

N = len(S)
scenes = "".join(f'<div class="sc" id="s{k}">{s}' + '<div class="vig"></div>' + f'{GRAIN}</div>' for k, s in enumerate(S))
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

