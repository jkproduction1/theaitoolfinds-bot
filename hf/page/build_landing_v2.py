"""Sales page v2 (2026-12-08, Jan): 3 new styles (documentary, simulate, how-it-works) -> 15 styles.
Source = landing.live.html (Jan's current D:\\theaitoolfinds\\landing\\landing.html, sent 2026-12-08). Never overwritten.
Output = landing-v2.html, a NEW file next to it. Jan publishes it himself:
    cd D:\\theaitoolfinds\\landing; gumroad products page publish wbsqwp ./landing-v2.html

Pages may only load media from Gumroad, so the 3 showcase videos are uploaded by Jan as product covers in the Gumroad editor
(files in hf/videos/styles_update/launch/). Put their public-files URLs in VIDEOS below and re-run; while one is missing the
script refuses to write a publishable page (it writes landing-v2.PREVIEW.html with local paths instead, for checking only).
"""
import base64, re, sys
from pathlib import Path

H = Path(__file__).parent
L = H.parent / "videos" / "styles_update" / "launch"
s = (H / "landing.live.html").read_text(encoding="utf-8")

VIDEOS = {  # public-files.gumroad.com URLs after Jan uploads the covers
    "doc": "",
    "sim": "",
    "hiw": "",
}
FILES = {"doc": "Documentary-Mona-Lisa", "sim": "Simulate-Comet-Jupiter", "hiw": "How-It-Works-Shop-Gates"}


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80])
    s = s.replace(old, new)


def poster(k):
    return "data:image/jpeg;base64," + base64.b64encode((L / (FILES[k] + ".jpg")).read_bytes()).decode()


preview = "--preview" in sys.argv or not all(VIDEOS.values())
src = {k: (VIDEOS[k] or f"../videos/styles_update/launch/{FILES[k]}.mp4") for k in FILES}

# ---- 12 -> 15 everywhere it is the style count
rep('in <b>12 styles tuned to grab attention.</b>', 'in <b>15 styles tuned to grab attention.</b>')
rep('<div class="stat"><b class="g">12</b><span>visual styles</span></div>', '<div class="stat"><b class="g">15</b><span>visual styles</span></div>')
rep('</svg>12 styles</li>', '</svg>15 styles</li>')
rep('On any topic you want, in 12 tuned styles.', 'On any topic you want, in 15 tuned styles.')
rep('<h2 id="h-styles">12 styles. <span class="g">Pick your look.</span></h2>', '<h2 id="h-styles">15 styles. <span class="g">Pick your look.</span></h2>')
rep('9 styles for full stories. 3 for intros and single shots.', '12 styles for full stories. 3 for intros and single shots.')
rep('<h3>12 visual styles</h3><p>Paper, paint, flat, 3D.</p>', '<h3>15 visual styles</h3><p>Paper, paint, flat, 3D and cinematic.</p>')
rep('You get 12 styles, a daily video,', 'You get 15 styles, a daily video,')
assert s.replace('12 styles for full stories', '').count('12 styles') == 0 and '12 visual' not in s, 'a "12 styles" left'

# ---- hero: second "new" pill
PILL_B = '--pillA' not in sys.argv   # B (default): one stand-out pill instead of the two orange-bordered "New:" pills
if PILL_B:
    rep('<p class="pill new"><span><b>New:</b> set it up from your phone · iPhone &amp; Android</span></p>',
        '<p class="pill nw"><span class="nwt">NEW</span><span>3 cinematic styles · set up on your phone</span></p>')
else:
    rep('<p class="pill new"><span><b>New:</b> set it up from your phone · iPhone &amp; Android</span></p>',
        '<p class="pill new"><span><b>New:</b> 3 cinematic styles</span></p>'
        '<p class="pill new"><span><b>New:</b> set it up from your phone · iPhone &amp; Android</span></p>')

# ---- new section "3 new styles" right after the stats
NEW = [
    ("doc", "Documentary", "True stories, told like a premium museum documentary: painted 3D scenes, a moving cinema camera, film grain, real dates and places. For history, mysteries, heists and disasters.",
     "/story the 1911 Mona Lisa theft | documentary"),
    ("sim", "Simulate", "Real physics, real numbers. Impacts, orbits and explosions are computed, not just animated, with a live sci-fi readout of the real values.",
     "/story the comet that hit Jupiter | simulate"),
    ("hiw", "How It Works", "A premium 3D product film that shows what happens inside everyday things: cards, shop gates, locks, appliances, cars.",
     "/story how shop security gates work | how-it-works"),
]
cards = "".join(
    f'<figure class="nwc rv" style="--d:{i}"><div class="nwv" role="button" tabindex="0" aria-label="Example video in the {name} style. Tap for sound">'
    f'<video src="{src[k]}" poster="{poster(k)}" autoplay muted loop playsinline preload="metadata"></video>'
    f'<span class="nwb">New</span><span class="nws">Tap for sound</span></div>'
    f'<figcaption><h3>{name}</h3><p>{desc}</p><code>{cmd}</code></figcaption></figure>'
    for i, (k, name, desc, cmd) in enumerate(NEW))
SECTION = ('<section class="sec" aria-labelledby="h-new">\n  <div class="wrap">\n    <div class="hd rv">\n'
           '      <p class="kick"><span class="spark" aria-hidden="true"></span>New in the system</p>\n'
           '      <h2 id="h-new">3 new styles. <span class="g">Cinematic.</span></h2>\n'
           '      <p>Now 15 styles in total. Added for everyone who has the system, at no extra cost. Each video below is one full story made with it.</p>\n'
           f'    </div>\n    <div class="nwg">{cards}</div>\n  </div>\n</section>\n\n')
rep('<section class="sec" aria-labelledby="h-proof">', SECTION + '<section class="sec" aria-labelledby="h-proof">')

CSS = ('.pill.nw{display:flex;width:max-content;max-width:100%;margin:10px auto 0;gap:10px;padding:5px 16px 5px 6px;color:#fff;font-weight:600;border:1.5px solid transparent;'
       'background:linear-gradient(var(--bg),var(--bg)) padding-box,linear-gradient(90deg,#7c3aed,#c084fc) border-box;box-shadow:0 0 26px -8px rgba(168,85,247,.7)}'
       '@media (max-width:420px){.pill.nw{font-size:13px;gap:8px}}.pill.nw span:last-child{white-space:nowrap}'
       '.nwt{background:#ff4b1f;color:#fff;font-weight:800;font-size:11.5px;letter-spacing:.1em;padding:4px 9px;border-radius:999px}'
       '.nwg{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;max-width:980px;margin:0 auto}'
       '@media (max-width:760px){.nwg{grid-template-columns:1fr;max-width:360px}}'
       '.nwc{margin:0;text-align:left}'
       '.nwv{position:relative;border-radius:24px;overflow:hidden;border:1px solid var(--line2);background:#0a0610;box-shadow:0 0 50px -16px var(--glow),0 26px 60px -24px rgba(0,0,0,.7);cursor:pointer}'
       '.nwv video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#111}'
       '.nwb{position:absolute;left:12px;top:12px;padding:4px 10px;border-radius:999px;background:#ff4b1f;color:#fff;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase}'
       '.nws{position:absolute;right:12px;top:12px;padding:5px 10px;border-radius:999px;background:rgba(12,7,20,.72);color:#fff;font-size:12px;font-weight:600}'
       '.nwv.snd .nws{display:none}'
       '.nwc figcaption h3{margin-top:16px}.nwc figcaption p{color:var(--mut);margin-top:6px;font-size:16px;line-height:1.45}'
       '.nwc code{display:block;margin-top:12px;padding:10px 12px;border-radius:12px;background:#08040f;border:1px solid var(--line);color:var(--p3);font:500 13px/1.4 "JetBrains Mono",monospace;white-space:normal;word-break:break-word}')
rep('</style>', CSS + '</style>')
JS = ('<script>document.querySelectorAll(".nwv").forEach(function(b){function t(){var v=b.querySelector("video");'
      'document.querySelectorAll(".nwv video").forEach(function(o){if(o!==v){o.muted=true;o.parentNode.classList.remove("snd")}});'
      'v.muted=!v.muted;if(!v.muted){v.play();b.classList.add("snd")}else b.classList.remove("snd")}'
      'b.addEventListener("click",t);b.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();t()}})});</script>')
rep('</body>', JS + '\n</body>')

# ---- the 3 new looks also in the style grid (first, with a "New" badge)
GRID = "".join(
    f'<figure class="sc rv" style="--d:{i};background-image:url({poster(k)})" role="img" aria-label="{name} style example, new"><figcaption>'
    f'<span class="badge" style="background:rgba(255,75,31,.95)"><span class="spark" aria-hidden="true"></span>New</span>{name}</figcaption></figure>\n      '
    for i, (k, name, _, _) in enumerate(NEW))
rep('<div class="sgrid">\n      ', '<div class="sgrid">\n      ' + GRID)

out = H / (("landing-v2.PREVIEW" + ("" if PILL_B else "-A") + ".html") if preview else "landing-v2.html")
out.write_text(s, encoding="utf-8")
print("wrote", out.name, "(preview: videos not uploaded yet)" if preview else "")
