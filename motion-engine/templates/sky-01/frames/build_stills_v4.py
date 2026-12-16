"""Framer · light gradient template (#4) — STILLS v4 (unofficial spec ad; v4 = clear tinted glass dock, 3D chip carousel, shape morph, chunkier cursor). Jan, 2026-12-16: NO BIG UI (principles.md G).
Story with small morphing elements only: D1 glass dock, icons magnify under a 3D cursor -> D2 click on the Framer icon ->
D3 the icon morphs into the prompt pill -> D4 prompt + send -> D5 roller capsule of functions -> D6 Publish -> Live -> D7 end.
Background = v2 option A "Sky wash". Font Geist (OFL, assets/OFL-geist.txt). Framer icon = assets/framer_icon_3d.png
(Jan-supplied, UNCHANGED, only scaled). The 4 other dock icons and the cursor are our own generic designs (no real logos).
Facts (framer.com/ai, /solutions/ai-website-builder): sites from a prompt; agents generate structure, sections, draft copy,
CMS collections, fix SEO; publish — "Go from design to live site in seconds." "Ember Roast" / the URL are illustrative.
Render: ./run_v4.sh  (python3 build_stills_v4.py && hyperframes snapshot --at 0.5..6.5 && python3 sheet_v4.py)
"""
import math
import shutil
from pathlib import Path

SRC = Path(__file__).parent / "v2"
HERE = Path(__file__).parent / "v4"
(HERE / "assets").mkdir(parents=True, exist_ok=True)
for f in (SRC / "assets").iterdir():
    if not (HERE / "assets" / f.name).exists():
        shutil.copy(f, HERE / "assets" / f.name)
for f in ("hyperframes.json", "meta.json", "package.json"):
    if not (HERE / f).exists():
        shutil.copy(SRC / f, HERE / f)

BLUE, INK = "#0099FF", "#0E1726"
GRAIN = ('<svg class="grain" width="1080" height="1920"><filter id="gn"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#gn)"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def bg(glow_y=None, drift=0):
    g = f'<div class="pglow" style="top:{glow_y}px"></div>' if glow_y is not None else ""
    return (f'<div class="bg" style="--d:{drift}px"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>{g}'
            '<div class="fgblob"></div>' + "".join(
                f'<i class="speck" style="left:{(x + drift * k) % 1000 + 40:.0f}px;top:{(y - drift * 1.6 * k) % 1700 + 120:.0f}px;width:{s}px;height:{s}px;opacity:{o}"></i>'
                for x, y, s, o, k in [(150, 420, 26, .75, .6), (880, 1500, 40, .7, 1), (940, 330, 16, .8, .4), (260, 1380, 54, .55, 1.3),
                                      (640, 1620, 22, .8, .8), (90, 1100, 18, .7, .5), (760, 1260, 30, .6, 1.1)]))


def pool(y, w=620, col="255,255,255", o=.9):
    """soft light pool / reflection under the hero element (uses the lower half of the frame)."""
    return (f'<div class="pool" style="left:{540 - w / 2:.0f}px;top:{y}px;width:{w}px;background:radial-gradient(closest-side,rgba({col},{o}),rgba({col},0))"></div>'
            f'<div class="pool2" style="left:{540 - w * .36:.0f}px;top:{y + 40}px;width:{w * .72:.0f}px"></div>')


# ---------- our own 3D cursor (glossy extruded arrow) ----------
CUR_PATH = "M6 4 L6 92 L30 70 L46 106 Q49 111 55 109 L62 106 Q67 103 65 98 L49 63 L82 63 Z"


def cursor(x, y, s=1.0, rot=-8, pressed=False):
    """tip (hotspot) at x,y."""
    depth = "".join(f'<path d="{CUR_PATH}" transform="translate({i * 1.0:.1f},{i * 1.35:.1f})" fill="url(#cz)" stroke="{"#33435F" if i > 11 else "url(#cz)"}" stroke-width="9" stroke-linejoin="round"/>'
                    for i in range(15, 0, -1))
    sc = s * (0.93 if pressed else 1.0)
    sh = "opacity:.55;transform:translate(10px,14px) scale(.96)" if pressed else ""
    return (f'<div class="cur" style="left:{x - 8}px;top:{y - 6}px;transform:rotate({rot}deg) scale({sc});">'
            f'<div class="curshadow" style="{sh}"></div>'
            '<svg viewBox="0 0 110 130" width="165" height="195" style="position:absolute;left:0;top:0;overflow:visible">'
            '<defs><linearGradient id="cz" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9DB0CE"/><stop offset=".5" stop-color="#6077A0"/><stop offset="1" stop-color="#34456A"/></linearGradient>'
            '<linearGradient id="ct" x1="0" y1="0" x2=".9" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F1F5FB"/><stop offset="1" stop-color="#C9D6EA"/></linearGradient>'
            '<linearGradient id="cg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><filter id="cb"><feGaussianBlur stdDeviation="3"/></filter></defs>'
            f'{depth}<path d="{CUR_PATH}" fill="#B9C7DE" stroke="#B9C7DE" stroke-width="9" stroke-linejoin="round" transform="translate(.8,1.1)"/>'
            f'<path d="{CUR_PATH}" fill="url(#ct)" stroke="url(#ct)" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="{CUR_PATH}" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round" opacity=".9"/>'
            '<path d="M10 12 L10 80 L21 70 L21 24 Z" fill="url(#cg)" opacity=".85"/>'
            '<ellipse cx="22" cy="30" rx="9" ry="16" fill="#fff" opacity=".9" transform="rotate(-24 22 30)" filter="url(#cb)"/>'
            '<path d="M52 66 L78 66" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>'
            '</svg></div>')


def tap(x, y, col="0,153,255"):
    return (f'<div class="tap" style="left:{x - 46}px;top:{y - 46}px;box-shadow:inset 0 0 0 3px rgba({col},.55)"></div>'
            f'<div class="tap" style="left:{x - 92}px;top:{y - 92}px;width:184px;height:184px;box-shadow:inset 0 0 0 2px rgba({col},.28)"></div>')


# ---------- our own generic dock icons ----------
def gicon(kind):
    g = {
        "cal": ("#FF8A5B", "#F0443A", '<rect x="24" y="30" width="52" height="46" rx="9" fill="#fff"/><rect x="24" y="30" width="52" height="14" rx="7" fill="#fff" opacity=".55"/>'
                '<circle cx="38" cy="56" r="3.6" fill="#F0443A"/><circle cx="50" cy="56" r="3.6" fill="#F0443A"/><circle cx="62" cy="56" r="3.6" fill="#F0443A" opacity=".45"/>'
                '<circle cx="38" cy="67" r="3.6" fill="#F0443A" opacity=".45"/><circle cx="50" cy="67" r="3.6" fill="#F0443A" opacity=".45"/>'
                '<rect x="35" y="23" width="5" height="13" rx="2.5" fill="#fff"/><rect x="60" y="23" width="5" height="13" rx="2.5" fill="#fff"/>'),
        "notes": ("#FFD95A", "#F5A623", '<rect x="27" y="24" width="46" height="54" rx="9" fill="#fff"/><rect x="35" y="37" width="30" height="5" rx="2.5" fill="#F5A623"/>'
                  '<rect x="35" y="48" width="24" height="5" rx="2.5" fill="#F5A623" opacity=".55"/><rect x="35" y="59" width="27" height="5" rx="2.5" fill="#F5A623" opacity=".55"/>'),
        "music": ("#FF6FB5", "#9B5CFF", '<rect x="27" y="46" width="8" height="26" rx="4" fill="#fff"/><rect x="40" y="32" width="8" height="40" rx="4" fill="#fff"/>'
                  '<rect x="53" y="40" width="8" height="32" rx="4" fill="#fff"/><rect x="66" y="52" width="8" height="20" rx="4" fill="#fff"/>'),
        "mail": ("#5EEAD4", "#10B981", '<rect x="23" y="31" width="54" height="40" rx="9" fill="#fff"/><path d="M29 39 L50 54 L71 39" fill="none" stroke="#10B981" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'),
    }[kind]
    return (f'<svg viewBox="0 0 100 100" width="100%" height="100%"><defs><linearGradient id="g{kind}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g[0]}"/>'
            f'<stop offset="1" stop-color="{g[1]}"/></linearGradient><linearGradient id="h{kind}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/>'
            f'<stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="1" y="1" width="98" height="98" rx="23" fill="url(#g{kind})"/><rect x="1" y="1" width="98" height="98" rx="23" fill="url(#h{kind})"/>'
            f'<rect x="1.6" y="1.6" width="96.8" height="96.8" rx="22.4" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.2"/>{g[2]}</svg>')


ICONS = ["cal", "notes", "framer", "music", "mail"]
BASE, MAXS, GAP, PAD, SIG = 132, 210, 12, 20, 190.0
DOCK_BOTTOM = 1180


def dock(cur_x=None, pressed=None, sink=0.0, settle=1.0, bottom=None):
    """macOS-like magnification: size falls off smoothly (gaussian) with distance from the cursor. Our own glass bar."""
    DOCK_BOTTOM = bottom or globals()['DOCK_BOTTOM']
    n = len(ICONS)
    base_w = n * BASE + (n - 1) * GAP
    centers = [540 - base_w / 2 + BASE / 2 + i * (BASE + GAP) for i in range(n)]
    sizes = []
    for c in centers:
        k = math.exp(-((c - cur_x) / SIG) ** 2) if cur_x is not None else 0.0
        sizes.append(BASE + (MAXS - BASE) * k * settle)
    tot = sum(sizes) + (n - 1) * GAP
    bar_w, bar_h = tot + 2 * PAD, BASE + 2 * PAD
    x = 540 - tot / 2
    out, pos = [], []
    for i, (kind, s) in enumerate(zip(ICONS, sizes)):
        top = DOCK_BOTTOM - PAD - s
        pr = "transform:scale(.94);filter:brightness(.9);" if pressed == i else ""
        inner = '<img src="assets/framer_icon_3d.png" alt="">' if kind == "framer" else gicon(kind)
        out.append(f'<div class="dic" style="left:{x:.1f}px;top:{top:.1f}px;width:{s:.1f}px;height:{s:.1f}px;{pr}">{inner}</div>')
        pos.append((x + s / 2, top + s / 2, s))
        x += s + GAP
    st = f"opacity:{1 - sink * 0.75:.2f};transform:translateY({sink * 190:.0f}px) scale({1 - sink * 0.06:.3f});filter:blur({sink * 7:.1f}px);" if sink else ""
    html = (f'<div class="dockwrap" style="{st}"><div class="dockshadow" style="left:{540 - bar_w / 2 + 40:.0f}px;top:{DOCK_BOTTOM - 20}px;width:{bar_w - 80:.0f}px"></div>'
            f'<div class="dockbar" style="left:{540 - bar_w / 2:.1f}px;top:{DOCK_BOTTOM - bar_h}px;width:{bar_w:.1f}px;height:{bar_h}px"></div>{"".join(out)}'
            f'<i class="ddot" style="left:{pos[2][0] - 5:.0f}px;top:{DOCK_BOTTOM - 15}px"></i></div>')
    return html, pos


def kin(html, y=560, size=112):
    return f'<div class="kin" style="top:{y}px;font-size:{size}px">{html}</div>'


def pill(y, text, icon=True, pressed=False, caret=True, extra=""):
    ic = '<img class="pfi" src="assets/framer_icon_3d.png" alt="">' if icon else ""
    car = '<span class="car"></span>' if caret else ""
    snd = "send pressed" if pressed else "send"
    return (f'<div class="pill" style="top:{y}px;{extra}">{ic}<div class="ptxt">{text}{car}</div><span class="{snd}">{ARROW.format(s=40)}</span>'
            '<i class="psheen"></i></div>')


S = []

# D1 — dock, cursor passing over the icons (on "notes", one before Framer)
d, pos = dock(cur_x=540 - (5 * BASE + 4 * GAP) / 2 + BASE / 2 + (BASE + GAP) * 1 + 30)
cx, cy, cs = pos[1]
S.append(bg(900) + kin('<span>Open</span> <span class="acc soft">Framer.</span>', 540) + pool(1190, 760) + d + cursor(cx + cs * .30, cy + cs * .36, 1.0, -8))

# D2 — cursor on Framer: max magnification + pressed, neighbours settling down
d, pos = dock(cur_x=540, pressed=2, settle=0.92)
cx, cy, cs = pos[2]
S.append(bg(900, 10) + kin('<span>Open</span> <span class="acc">Framer.</span>', 540) + pool(1190, 760) + d + tap(cx + cs * .36, cy + cs * .40) + cursor(cx + cs * .36, cy + cs * .40, 1.0, -8, pressed=True))

# D3 — MORPH: the Framer tile stretches into the prompt pill (dark -> white), dock sinks away
d, pos = dock(cur_x=None, sink=1.0, bottom=1230)
d = d.replace('<img src="assets/framer_icon_3d.png" alt="">', '<i class="hole"></i>')
S.append(bg(900, 20) + d +
         '<div class="mghost g1"></div><div class="mghost g2"></div>'
         '<div class="mout pl"></div><div class="mout sq"></div>'
         '<div class="morph"><i class="mtrail"></i><img class="mfi" src="assets/framer_icon_3d.png" alt=""><div class="mtxt">Describe</div><i class="psheen"></i></div>'
         + pool(1010, 560) + cursor(850, 1060, .96, -6))

# D4 — prompt pill, one line, cursor clicks send
S.append(bg(880, 40) + kin('<span>Describe</span> <span>your</span> <span class="acc">site.</span>', 700) + pool(1090, 820, "190,228,255", .9) +
         pill(930, "Build a site for my coffee shop", pressed=True) + tap(930, 1015) + cursor(902, 1046, .94, -4, pressed=True))

# D5 — vertical 3D carousel of function chips (mid-rotation: "Sections" passing the centre, "Copy" coming up)
LI = {
    "Structure": '<path d="M4 5h16v5H4zM4 14h7v5H4zM14 14h6v5h-6z"/>',
    "Sections": '<path d="M4 5h16v4H4zM4 11.5h16v4H4zM4 18h10"/>',
    "Copy": '<path d="M5 7h14M5 12h14M5 17h9"/>',
    "CMS": '<path d="M12 4c4.4 0 8 1.3 8 3s-3.6 3-8 3-8-1.3-8-3 3.6-3 8-3zM4 7v5c0 1.7 3.6 3 8 3s8-1.3 8-3V7M4 12v5c0 1.7 3.6 3 8 3s8-1.3 8-3v-5"/>',
    "SEO": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
}
CY, PHASE = 950, 0.22   # centre of the drum; phase 0 = "Sections" exactly centred, 1 = "Copy" centred
chips = ""
for k, name in enumerate(["Structure", "Sections", "Copy", "CMS", "SEO"]):
    a = (k - 1 - PHASE) * 34.0            # angle on the drum in degrees (0 = front)
    if abs(a) > 88: continue
    r = math.radians(a)
    y = CY + math.sin(r) * 280            # vertical position on the drum
    z = math.cos(r)                       # 1 = front, 0 = edge
    sc = 0.56 + 0.44 * z ** 1.6
    op = max(0.0, min(1.0, 0.12 + 0.88 * z ** 2.2))
    bl = (1 - z) * 9
    front = abs(a) < 12
    ic = f'<svg viewBox="0 0 24 24" width="60" height="60" fill="none" stroke="{BLUE if front else "#5B6B85"}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{LI[name]}</svg>'
    chips += (f'<div class="chip{" front" if front else ""}" style="top:{y - 88:.0f}px;z-index:{int(z * 100)};opacity:{op:.2f};filter:blur({bl:.1f}px);'
              f'transform:perspective(1100px) rotateX({-a * .9:.1f}deg) scale({sc:.3f})">{ic}<span>{name}</span></div>')
S.append(bg(860, 70) + kin('<span>Agents</span> <span class="acc">build</span> <span>it.</span>', 470) + pool(1130, 700) + chips)

# D6 — Publish pill tapped, mid-morph into "Live"
S.append(bg(900, 100) + kin('<span>Live</span> <span>in</span> <span class="acc">seconds.</span>', 760) + pool(1150, 640, "190,245,215", .85) +
         '<div class="pubglow"></div><div class="pub"><span class="pl">Publish</span><span class="lv"><s></s>Live</span><i class="psheen"></i></div>'
         '<div class="url">emberroast.framer.website</div>' + tap(742, 1104, "22,179,100") + cursor(772, 1132, .96, -8, pressed=True))

# D7 — end card
S.append(bg(700, 130) + pool(1000, 520) + '<div class="eshadow"></div><div class="eicon"><img src="assets/framer_icon_3d.png" alt=""><i class="esweep"></i></div>'
         '<div class="eline">From prompt to <span class="acc">live site.</span></div>'
         '<div class="disc">Unofficial spec ad · not affiliated with Framer</div>')

CSS = f"""
@font-face{{font-family:Geist;font-weight:300;src:url(assets/geist-latin-300-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:400;src:url(assets/geist-latin-400-normal.woff2)}}
@font-face{{font-family:Geist;font-weight:500;src:url(assets/geist-latin-500-normal.woff2)}}
html,body{{margin:0;background:#fff;width:1080px;height:1920px;overflow:hidden;font-family:Geist,Inter,sans-serif;color:{INK}}}
.sc{{position:absolute;inset:0;overflow:hidden;background:#fff}}
.grain{{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none}}
.vig{{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 46%,rgba(20,50,110,0) 58%,rgba(20,50,110,.13) 100%);pointer-events:none}}
.bg{{position:absolute;inset:0;background:linear-gradient(180deg,#4E9CF2 0%,#7DB9F8 20%,#B5D8FB 42%,#E3F1FE 66%,#F8FBFF 100%)}}
.bg i{{position:absolute;border-radius:50%;filter:blur(90px)}}
.bg .b1{{left:calc(-260px + var(--d));top:120px;width:900px;height:620px;background:rgba(255,255,255,.75)}}
.bg .b2{{right:calc(-320px + var(--d));top:520px;width:860px;height:560px;background:rgba(214,244,255,.85)}}
.bg .b3{{left:calc(60px - var(--d));top:1280px;width:1000px;height:600px;background:rgba(255,255,255,.9)}}
.fgblob{{position:absolute;left:-240px;top:1480px;width:700px;height:520px;background:rgba(255,255,255,.95);border-radius:50%;filter:blur(70px);opacity:.9}}
.speck{{position:absolute;border-radius:50%;background:#fff;filter:blur(7px);opacity:.75}}
.pglow{{position:absolute;left:90px;width:900px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.95),rgba(255,255,255,0));filter:blur(40px)}}
.acc{{background:linear-gradient(90deg,#0068F0,#0AA5F5);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none}}
  .acc.soft{{filter:blur(3px);opacity:.8;display:inline-block;transform:translateY(10px)}}
.kin{{position:absolute;left:0;right:0;text-align:center;font-weight:500;letter-spacing:-.04em;line-height:1.05;text-shadow:0 2px 0 rgba(255,255,255,.5)}}
.kin span{{display:inline-block}}
/* cursor */
.cur{{position:absolute;width:165px;height:195px;transform-origin:8px 6px;z-index:9}}
.curshadow{{position:absolute;left:34px;top:60px;width:110px;height:120px;border-radius:50%;background:rgba(15,45,110,.42);filter:blur(22px);transform:translate(22px,30px)}}
.tap{{position:absolute;width:92px;height:92px;border-radius:50%;z-index:8}}
/* dock */
.dockwrap{{position:absolute;inset:0}}
.dockbar{{position:absolute;border-radius:42px;background:linear-gradient(180deg,rgba(40,95,180,.20),rgba(30,80,165,.28));
 -webkit-backdrop-filter:blur(14px) saturate(1.5) brightness(.97);backdrop-filter:blur(14px) saturate(1.5) brightness(.97);
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.72),inset 0 1.5px 0 rgba(255,255,255,.55),inset 0 -20px 30px -20px rgba(20,60,150,.28),0 2px 6px rgba(20,60,140,.14),0 36px 60px -24px rgba(20,65,155,.5)}}
.dockshadow{{position:absolute;height:60px;border-radius:50%;background:rgba(20,70,160,.38);filter:blur(34px)}}
.dic{{position:absolute;filter:drop-shadow(0 10px 12px rgba(15,45,110,.26)) drop-shadow(0 2px 3px rgba(15,45,110,.2))}}
.dic img{{width:100%;height:100%;display:block}}
.dic .hole{{display:block;width:100%;height:100%;border-radius:23%;background:rgba(255,255,255,.35);box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)}}
.ddot{{position:absolute;width:10px;height:10px;border-radius:50%;background:rgba(14,23,38,.55)}}
/* morph (D3) */
.morph{{position:absolute;left:260px;top:820px;width:560px;height:200px;border-radius:66px;overflow:hidden;
 background:linear-gradient(180deg,#A7AEBA,#8E96A3);
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55),inset 0 2px 0 rgba(255,255,255,.5),0 4px 10px rgba(30,70,140,.14),0 60px 100px -34px rgba(25,75,165,.55)}}
.mout{{position:absolute;border-radius:85px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.55);}}
.mout.sq{{left:438px;top:818px;width:204px;height:204px;border-radius:50px;box-shadow:inset 0 0 0 2px rgba(14,23,38,.14)}}
.mout.pl{{left:70px;top:835px;width:940px;height:170px;opacity:.9}}
.mtrail{{position:absolute;left:150px;top:36px;width:210px;height:128px;border-radius:30px;background:linear-gradient(90deg,rgba(20,20,22,0),rgba(20,20,22,.34));filter:blur(8px)}}
.mfi{{position:absolute;left:104px;top:30px;width:140px;height:140px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.35))}}
.mtxt{{position:absolute;left:290px;top:72px;font-size:44px;letter-spacing:-.025em;color:#fff;filter:blur(4px);opacity:.55;white-space:nowrap}}
.mghost{{position:absolute;border-radius:72px;background:rgba(255,255,255,.5);filter:blur(16px)}}
.g1{{left:330px;top:900px;width:420px;height:230px;opacity:.5}} .g2{{left:420px;top:1010px;width:240px;height:200px;opacity:.4;border-radius:60px}}
/* prompt pill */
.pill{{position:absolute;left:70px;width:940px;height:170px;border-radius:85px;box-sizing:border-box;display:flex;align-items:center;gap:26px;padding:0 30px 0 34px;overflow:hidden;
 background:linear-gradient(180deg,rgba(255,255,255,.98),rgba(255,255,255,.88));
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),inset 0 2px 0 #fff,inset 0 -3px 0 rgba(120,150,200,.10),0 2px 6px rgba(30,70,140,.08),0 22px 40px -18px rgba(0,153,255,.30),0 60px 100px -34px rgba(30,80,170,.42)}}
.pfi{{width:92px;height:92px;flex:none;filter:drop-shadow(0 6px 8px rgba(15,45,110,.25))}}
.ptxt{{flex:1;font-size:47px;letter-spacing:-.03em;white-space:nowrap}}
.car{{display:inline-block;width:5px;height:52px;margin-left:5px;vertical-align:-10px;background:{BLUE};border-radius:3px}}
.send{{width:108px;height:108px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;background:linear-gradient(180deg,#1E2A3D,#0B1322);box-shadow:0 10px 20px -6px rgba(10,20,40,.5)}}
.send.pressed{{background:linear-gradient(180deg,#22B0FF,#0A84FF);transform:scale(.93);box-shadow:0 0 0 10px rgba(0,153,255,.16),0 10px 22px -6px rgba(0,120,255,.6)}}
.psheen{{position:absolute;left:-10%;top:0;width:46%;height:100%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:skewX(-18deg);opacity:.5;pointer-events:none}}
/* roller capsule */
.caps{{position:absolute;left:150px;top:830px;width:780px;height:220px;border-radius:100px;box-sizing:border-box;display:flex;align-items:center;gap:30px;padding:0 44px 0 40px;overflow:hidden;
 background:linear-gradient(180deg,rgba(255,255,255,.98),rgba(255,255,255,.88));
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),inset 0 2px 0 #fff,0 2px 6px rgba(30,70,140,.08),0 22px 40px -18px rgba(0,153,255,.30),0 60px 100px -34px rgba(30,80,170,.42)}}
.caps .pfi{{width:120px;height:120px}}
.roll{{position:relative;flex:1;height:220px;-webkit-mask-image:linear-gradient(180deg,transparent 4%,#000 34%,#000 66%,transparent 96%);mask-image:linear-gradient(180deg,transparent 4%,#000 34%,#000 66%,transparent 96%)}}
.rw{{position:absolute;left:0;font-size:88px;font-weight:500;letter-spacing:-.04em;white-space:nowrap;line-height:1}}
.rw.cur2{{top:64px}} .rw.up{{top:-36px;filter:blur(4px);opacity:.5;transform:scale(.94);transform-origin:0 50%}} .rw.dn{{top:166px;filter:blur(4px);opacity:.5;transform:scale(.94);transform-origin:0 50%}}
.ticks{{position:relative;width:30px;height:200px;margin-top:10px;flex:none}} .ticks i{{position:absolute;right:0;height:4px;border-radius:2px;background:{INK}}}
.rdots{{position:absolute;left:0;right:0;top:1100px;display:flex;justify-content:center;gap:14px}} .rdots i{{width:12px;height:12px;border-radius:50%;background:rgba(14,23,38,.2)}}
.rdots i.on{{width:34px;border-radius:6px;background:{BLUE}}}
/* publish -> live */
.pub{{position:absolute;left:300px;top:980px;width:480px;height:180px;border-radius:90px;overflow:hidden;
 background:linear-gradient(90deg,#FFFFFF 0%,#FFFFFF 46%,#9AA6B8 66%,#0E1726 92%);
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.9),0 2px 6px rgba(30,70,140,.08),0 24px 44px -18px rgba(22,179,100,.42),0 60px 100px -34px rgba(30,80,170,.42)}}
.pub .pl{{position:absolute;right:28px;top:60px;font-size:50px;font-weight:500;letter-spacing:-.03em;color:#fff;filter:blur(3px);opacity:.7}}
.pub .lv{{position:absolute;left:62px;top:52px;display:flex;align-items:center;gap:22px;font-size:66px;font-weight:500;letter-spacing:-.035em;color:#0B7A3E}}
.pub .lv s{{width:30px;height:30px;border-radius:50%;background:#16B364;box-shadow:0 0 0 10px rgba(22,179,100,.22),0 0 30px rgba(22,179,100,.6)}}
.pubglow{{position:absolute;left:240px;top:950px;width:600px;height:260px;border-radius:50%;background:radial-gradient(closest-side,rgba(22,179,100,.22),rgba(22,179,100,0));filter:blur(20px)}}
.url{{position:absolute;left:0;right:0;top:1216px;text-align:center;font-size:34px;letter-spacing:-.01em;color:rgba(14,23,38,.62)}}
.pool{{position:absolute;height:240px;border-radius:50%;filter:blur(30px);opacity:.9}}
.pool2{{position:absolute;height:46px;border-radius:50%;background:rgba(20,70,160,.22);filter:blur(26px)}}
.chip{{position:absolute;left:180px;width:720px;height:176px;border-radius:50px;box-sizing:border-box;display:flex;align-items:center;gap:30px;padding:0 52px;
 font-size:80px;font-weight:500;letter-spacing:-.035em;color:#3B4A63;transform-origin:50% 50%;
 background:linear-gradient(180deg,rgba(255,255,255,.92),rgba(244,249,255,.80));
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),inset 0 2px 0 #fff,0 2px 6px rgba(30,70,140,.10),0 30px 50px -22px rgba(30,80,170,.45)}}
.chip.front{{color:#0E1726;background:linear-gradient(180deg,#fff,rgba(255,255,255,.94));
 box-shadow:inset 0 0 0 1.5px #fff,inset 0 2px 0 #fff,0 2px 6px rgba(30,70,140,.10),0 22px 40px -18px rgba(0,153,255,.34),0 60px 100px -34px rgba(30,80,170,.5)}}
/* end card */
.eshadow{{position:absolute;left:400px;top:960px;width:280px;height:56px;border-radius:50%;background:rgba(15,50,120,.5);filter:blur(30px)}}
.eicon{{position:absolute;left:420px;top:720px;width:240px;height:240px;filter:drop-shadow(0 22px 26px rgba(15,45,110,.34)) drop-shadow(0 4px 6px rgba(15,45,110,.25))}}
.eicon img{{width:100%;height:100%;display:block}}
.esweep{{position:absolute;inset:0;border-radius:23%;overflow:hidden;background:linear-gradient(112deg,rgba(255,255,255,0) 36%,rgba(255,255,255,.34) 48%,rgba(255,255,255,0) 60%)}}
.eline{{position:absolute;left:0;right:0;top:1050px;text-align:center;font-size:78px;font-weight:500;letter-spacing:-.035em}}
.disc{{position:absolute;left:0;right:0;top:1740px;text-align:center;font-size:24px;color:rgba(14,23,38,.45)}}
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
