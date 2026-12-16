"""Sales page of Motion Engine (Gumroad product draft `uvpqvk`, permalink motion-engine, custom landing page).

Same conventions as hf/page/build_landing.py (Viral Styles Launchpad): ONE self-contained HTML file, inline CSS,
Google Fonts via preconnect, media ONLY from https://public-files.gumroad.com, posters inline as base64 JPEG,
buy buttons = <a href="#" data-gumroad-action="buy">.

Publish (Jan, PowerShell):  cd D:\\theaitoolfinds;  gumroad products page publish uvpqvk ./motion-engine-landing.html

Steps for Jan:
  1. In the Gumroad editor of "Motion Engine" upload the two films as covers
     (motion-engine/templates/morph-01/film/renders/airbnb_full_v4.mp4 and
      motion-engine/templates/saas-01/film/renders/notion_v3_1.mp4).
  2. Copy each cover's https://public-files.gumroad.com/... URL and paste it into VIDEO_AIRBNB / VIDEO_NOTION below.
  3. python3 hf/page/motion-engine/build_landing.py      -> motion-engine-landing.html (refuses while placeholders remain)
     python3 hf/page/motion-engine/build_landing.py --draft -> motion-engine-landing.DRAFT.html (posters only, for review)
  4. Publish with the PowerShell line above.
Copy rule: nothing on this page that is not in the product. Phone support is NOT verified yet (FAQ says so).
"""
import base64
import subprocess
import sys
import tempfile
from pathlib import Path

VIDEO_AIRBNB = "PASTE_GUMROAD_PUBLIC_FILES_URL"
VIDEO_NOTION = "PASTE_GUMROAD_PUBLIC_FILES_URL"
PRICE = "$79"

H = Path(__file__).parent
ROOT = H.parent.parent.parent
SRC_AIRBNB = ROOT / "motion-engine/templates/morph-01/film/renders/airbnb_full_v4.mp4"
SRC_NOTION = ROOT / "motion-engine/templates/saas-01/film/renders/notion_v3_1.mp4"
DRAFT = "--draft" in sys.argv
PH = "PASTE_GUMROAD_PUBLIC_FILES_URL"

if not DRAFT and PH in (VIDEO_AIRBNB, VIDEO_NOTION):
    sys.exit("Paste the two Gumroad public-files video URLs into VIDEO_AIRBNB / VIDEO_NOTION first (or run with --draft).")
for u in (VIDEO_AIRBNB, VIDEO_NOTION):
    if u != PH and not u.startswith("https://public-files.gumroad.com/"):
        sys.exit("Video URLs must be https://public-files.gumroad.com/... (Gumroad pages may only load media from Gumroad): " + u)


def poster(mp4, t):
    """Frame at t s -> small JPEG data URI (<= ~80 KB)."""
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "p.jpg"
        for q in (4, 6, 8, 10, 12):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(mp4), "-frames:v", "1",
                            "-vf", "scale=540:-2", "-q:v", str(q), str(out)], check=True)
            if out.stat().st_size <= 80_000:
                break
        return "data:image/jpeg;base64," + base64.b64encode(out.read_bytes()).decode()


P_AIRBNB = poster(SRC_AIRBNB, 3.7)
P_NOTION = poster(SRC_NOTION, 5.0)


def film(url, post, label, tag, hero=False):
    cls = "film hero-film" if hero else "film"
    if url == PH:
        media = f'<img src="{post}" alt="{label}" loading="lazy">'
    else:
        media = (f'<video src="{url}" poster="{post}" autoplay muted loop playsinline preload="metadata" '
                 f'aria-label="{label}"></video>')
    return (f'<figure class="{cls}"><div class="frame">{media}</div>'
            f'<figcaption><b>{tag}</b><span>{label} · unofficial spec ad</span></figcaption></figure>')


def q(question, answer):
    return f'<details class="qa"><summary>{question}<i aria-hidden="true"></i></summary><p>{answer}</p></details>'


CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>')
_W = [("<em>Premium</em>", True)] + [(w, False) for w in "motion design. One prompt. Zero skills.".split()]
H1 = " ".join((f'<em class="w" style="--i:{i}">Premium</em>' if em else f'<span class="w" style="--i:{i}">{w}</span>') for i, (w, em) in enumerate(_W))
BUY = f'<a class="btn" href="#" data-gumroad-action="buy">Get Motion Engine&nbsp;·&nbsp;{PRICE}</a>'

GET = [
    ("Premium film templates", "each one hand-tuned to motion-studio quality. New templates added as free updates."),
    ("Your brand, not a template look", "your name, logo, colours and copy go into the film."),
    ("Voice in sync", "a natural AI voiceover, and every word on screen lands exactly on the voice."),
    ("Sound design", "music plus a sound for every move, mixed and ready to post."),
    ("Quality check built in", "every frame is checked for overlaps, cut-offs and jerky motion before you see it."),
    ("Ready-to-post 9:16 MP4", "for Reels, TikTok and Shorts."),
]

CSS = r"""
:root{color-scheme:dark;
  --bg:#0a0809;--ink:#f7f3f4;--mut:#b9adb2;--dim:#8a7f84;
  --coral:#ff5a5f;--coral2:#ff8a7a;--plum:#7a2357;
  --glass:rgba(22,16,20,.72);--line:rgba(255,255,255,.12);--line2:rgba(255,255,255,.22);
  --f:"Geist","Inter",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --s:"Instrument Serif",Georgia,"Times New Roman",serif}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;background:var(--bg)}
body{background:transparent;color:var(--ink);font-family:var(--f);font-size:17px;line-height:1.55;overflow-x:hidden;
  -webkit-font-smoothing:antialiased}
a{color:inherit}
.wrap{width:100%;max-width:1080px;margin:0 auto;padding:0 20px}
.top{position:sticky;top:0;z-index:20;background:rgba(10,8,9,.72);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:60px}
.brand{font-weight:600;letter-spacing:-.01em;display:flex;align-items:center;gap:10px}
.brand i{width:22px;height:22px;border-radius:7px;background:radial-gradient(circle at 30% 30%,#ffb1a6,var(--coral) 45%,var(--plum));
  box-shadow:0 0 18px rgba(255,90,95,.55)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 26px;border-radius:999px;
  background:linear-gradient(180deg,#ff7469,#ff4f55);color:#fff;font-weight:600;font-size:17px;text-decoration:none;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 10px 30px -8px rgba(255,90,95,.65);transition:transform .2s ease}
.btn:hover{transform:translateY(-1px)}
.btn.sm{min-height:40px;padding:0 16px;font-size:15px}
.hero{position:relative;padding:64px 0 40px;text-align:center;overflow:hidden;isolation:isolate}
.aurora{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;background:radial-gradient(120% 80% at 50% 0%,#1a0e14 0%,var(--bg) 60%)}
.aurora b{position:absolute;border-radius:50%;filter:blur(60px);will-change:transform,opacity}
.aurora b:nth-child(1){width:70vmax;height:52vmax;left:-12vmax;top:-8vmax;background:radial-gradient(circle,rgba(255,90,95,.55),rgba(255,90,95,0) 68%);animation:a1 22s ease-in-out infinite alternate}
.aurora b:nth-child(2){width:64vmax;height:60vmax;right:-18vmax;top:10vmax;background:radial-gradient(circle,rgba(122,35,87,.75),rgba(122,35,87,0) 68%);animation:a2 27s ease-in-out infinite alternate}
.aurora b:nth-child(3){width:46vmax;height:34vmax;left:20vmax;top:46vh;background:radial-gradient(circle,rgba(255,150,130,.32),rgba(255,150,130,0) 70%);animation:a3 31s ease-in-out infinite alternate}
.aurora b:nth-child(4){width:58vmax;height:44vmax;left:-6vmax;bottom:-20vmax;background:radial-gradient(circle,rgba(170,40,110,.45),rgba(170,40,110,0) 70%);animation:a2 35s ease-in-out infinite alternate-reverse}
@keyframes a1{0%{transform:translate3d(0,0,0) scale(1);opacity:.85}50%{opacity:1}100%{transform:translate3d(14vw,10vh,0) scale(1.18);opacity:.7}}
@keyframes a2{0%{transform:translate3d(0,0,0) scale(1);opacity:.8}50%{opacity:.55}100%{transform:translate3d(-16vw,12vh,0) scale(.88);opacity:.95}}
@keyframes a3{0%{transform:translate3d(0,0,0) scale(.9);opacity:.6}100%{transform:translate3d(-10vw,-14vh,0) scale(1.2);opacity:1}}
@media (prefers-reduced-motion:reduce){.aurora b{animation:none}}
.eyebrow{display:inline-block;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);
  border:1px solid var(--line);border-radius:999px;padding:7px 14px;background:rgba(255,255,255,.03);margin-bottom:22px}
h1{font-size:clamp(40px,9vw,76px);line-height:1.02;letter-spacing:-.035em;font-weight:600;max-width:900px;margin:0 auto}
h1 em{font-family:var(--s);font-style:italic;font-weight:400;letter-spacing:-.01em;color:var(--coral2);
  text-shadow:0 0 28px rgba(255,90,95,.45)}
.sub{font-size:clamp(18px,3.6vw,21px);color:var(--mut);max-width:640px;margin:20px auto 30px}
.sub b{color:var(--ink);font-weight:600}
.note{font-size:14px;color:var(--dim);margin-top:14px}
.hero-film{max-width:360px;margin:44px auto 0}
.film .frame{position:relative;border-radius:28px;overflow:hidden;aspect-ratio:9/16;background:#120d10;
  border:1px solid var(--line2);box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 40px 90px -30px rgba(255,90,95,.55),0 20px 60px -20px rgba(0,0,0,.8)}
.film video,.film img{width:100%;height:100%;object-fit:cover;display:block}
.film figcaption{display:flex;flex-direction:column;align-items:center;gap:2px;margin-top:14px;font-size:14px;color:var(--dim)}
.film figcaption b{color:var(--ink);font-weight:600;font-size:15px}
section{padding:72px 0}
h2{font-size:clamp(30px,6vw,46px);line-height:1.08;letter-spacing:-.03em;font-weight:600;text-align:center;margin-bottom:14px}
h2 em{font-family:var(--s);font-style:italic;font-weight:400;color:var(--coral2)}
.lead{text-align:center;color:var(--mut);max-width:620px;margin:0 auto 40px}
.films{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,300px));justify-content:center;gap:28px}
.more{text-align:center;color:var(--dim);font-size:15px;margin-top:26px}
.card{background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.015)),var(--glass);border:1px solid var(--line);
  border-radius:24px;box-shadow:inset 0 1px 0 rgba(255,255,255,.10),inset 0 -1px 0 rgba(0,0,0,.4),0 24px 60px -30px rgba(0,0,0,.9);
  padding:26px}
.steps{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.step .n{font-family:var(--s);font-style:italic;font-size:44px;line-height:1;color:var(--coral2);text-shadow:0 0 22px rgba(255,90,95,.4)}
.step h3{font-size:20px;font-weight:600;letter-spacing:-.01em;margin:12px 0 6px}
.step p{color:var(--mut);font-size:16px}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em;background:rgba(255,255,255,.07);
  border:1px solid var(--line);border-radius:8px;padding:1px 7px}
.list{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.li{display:flex;gap:14px;align-items:flex-start}
.li svg{flex:none;width:26px;height:26px;padding:4px;border-radius:50%;color:#fff;background:linear-gradient(180deg,#ff7469,#ff4f55);
  box-shadow:0 0 16px rgba(255,90,95,.45)}
.li b{font-weight:600}
.li span{color:var(--mut)}
.vs{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.vs h3{font-size:19px;font-weight:600;margin-bottom:6px}
.vs p{color:var(--mut);font-size:16px}
.for{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.for span{border:1px solid var(--line2);border-radius:999px;padding:11px 18px;background:rgba(255,255,255,.04);font-weight:500}
.price{max-width:520px;margin:0 auto;text-align:center;padding:36px 28px;position:relative}
.price::before{content:"";position:absolute;inset:auto 10% -40px;height:80px;background:radial-gradient(closest-side,rgba(255,90,95,.45),transparent);
  filter:blur(20px);z-index:-1}
.price .tag{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--coral2)}
.price .amt{font-size:84px;font-weight:300;letter-spacing:-.04em;line-height:1;margin:14px 0 6px}
.price .one{color:var(--mut);margin-bottom:22px}
.price ul{list-style:none;text-align:left;display:grid;gap:10px;margin:0 auto 26px;max-width:380px}
.price li{display:flex;gap:10px;color:var(--mut);font-size:16px}
.price li svg{flex:none;width:20px;height:20px;color:var(--coral2);margin-top:3px}
.price .btn{width:100%}
.faq{max-width:760px;margin:0 auto;display:grid;gap:12px}
.qa{border:1px solid var(--line);border-radius:18px;background:var(--glass);padding:0 20px}
.qa summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;
  padding:19px 0;font-weight:600;font-size:17px}
.qa summary::-webkit-details-marker{display:none}
.qa summary i{flex:none;width:12px;height:12px;border-right:2px solid var(--mut);border-bottom:2px solid var(--mut);transform:rotate(45deg) translateY(-3px);transition:transform .2s}
.qa[open] summary i{transform:rotate(225deg)}
.qa p{color:var(--mut);padding:0 0 20px;font-size:16px}
.final{text-align:center}

/* load intro: headline assembles, glass frame flies in, CTA last (<=1.8 s); no intro with reduced motion */
.js .hero h1 .w{display:inline-block;opacity:0;filter:blur(14px);transform:translate3d(0,28px,0) scale(.96)}
.js.go .hero h1 .w{animation:wIn .9s cubic-bezier(.16,1,.3,1) forwards;animation-delay:calc(var(--i)*55ms)}
@keyframes wIn{to{opacity:1;filter:blur(0);transform:none}}
.js .hero h1 em{display:inline-block}
.js.go .hero h1 em{animation:wIn .9s cubic-bezier(.16,1,.3,1) forwards,emSettle 1.1s cubic-bezier(.34,1.4,.64,1) .1s both}
@keyframes emSettle{0%{transform:scale(1.35);letter-spacing:.06em}100%{transform:none;letter-spacing:-.01em}}
.js .hero .sub,.js .hero .note{opacity:0;transform:translate3d(0,14px,0)}
.js.go .hero .sub{animation:fadeUp .8s cubic-bezier(.16,1,.3,1) .55s forwards}
.js.go .hero .note{animation:fadeUp .8s cubic-bezier(.16,1,.3,1) 1.05s forwards}
@keyframes fadeUp{to{opacity:1;transform:none}}
.js .hero > .wrap > .btn{opacity:0;transform:scale(.6)}
.js.go .hero > .wrap > .btn{animation:pop .7s cubic-bezier(.34,1.56,.64,1) .95s forwards}
@keyframes pop{to{opacity:1;transform:none}}
.js .hero-film .frame{opacity:0;border-radius:999px;transform:translate3d(0,120px,0) scale(.35,.12)}
.js.go .hero-film .frame{animation:pill2frame 1.15s cubic-bezier(.16,1,.3,1) .45s forwards}
@keyframes pill2frame{0%{opacity:0;border-radius:999px;transform:translate3d(0,120px,0) scale(.35,.12)}
  35%{opacity:1;border-radius:999px;transform:translate3d(0,40px,0) scale(.55,.14)}
  100%{opacity:1;border-radius:28px;transform:none}}
.js .hero-film figcaption{opacity:0}
.js.go .hero-film figcaption{animation:fadeUp .6s ease 1.3s forwards}
@media (prefers-reduced-motion:reduce){.js .hero h1 .w,.js .hero .sub,.js .hero .note,.js .hero > .wrap > .btn,.js .hero-film .frame,.js .hero-film figcaption{opacity:1!important;filter:none!important;transform:none!important;animation:none!important;border-radius:28px}}
footer{border-top:1px solid var(--line);padding:30px 0 60px;color:var(--dim);font-size:13px;text-align:center}
@media (max-width:560px){section{padding:56px 0}.hero{padding-top:44px}.card{padding:22px}.price .amt{font-size:72px}}
"""

body = f"""
<div class="aurora" aria-hidden="true"><b></b><b></b><b></b><b></b></div>
<header class="top"><div class="wrap">
  <div class="brand"><i aria-hidden="true"></i><span>Motion Engine</span></div>
  <a class="btn sm" href="#" data-gumroad-action="buy">Get it&nbsp;·&nbsp;{PRICE}</a>
</div></header>
<main>
<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <h1 id="h1">{H1}</h1>
    <p class="sub"><b>No After Effects. No animation skills.</b> Your brand, a finished ad with voice and sound.</p>
    {BUY}
    <p class="note">Founding price · first 20 buyers · 7-day money-back</p>
    {film(VIDEO_AIRBNB, P_AIRBNB, "Airbnb", "Morph · App", hero=True)}
  </div>
</section>

<section aria-labelledby="h-show"><div class="wrap">
  <h2 id="h-show">Made with <em>Motion Engine</em></h2>
  <p class="lead">Each template is a hand-tuned film. Your brand goes in, the motion quality stays.</p>
  <div class="films">
    {film(VIDEO_AIRBNB, P_AIRBNB, "Airbnb", "Morph · App")}
    {film(VIDEO_NOTION, P_NOTION, "Notion", "Paper · SaaS")}
  </div>
  <p class="more">More templates coming as free updates.</p>
</div></section>

<section aria-labelledby="h-how"><div class="wrap">
  <h2 id="h-how">How it <em>works</em></h2>
  <p class="lead">Three steps. No timeline, no keyframes, no editor.</p>
  <div class="steps">
    <div class="card step"><div class="n">1</div><h3>Add it to Claude</h3><p>Download <code>motion-engine.zip</code> right after you buy and add it to Claude. It sets itself up.</p></div>
    <div class="card step"><div class="n">2</div><h3>Type one prompt</h3><p>Your product, your website or a few words about it.</p></div>
    <div class="card step"><div class="n">3</div><h3>Approve 3 frames</h3><p>Motion Engine animates, adds voice and sound, checks every frame and exports a finished MP4.</p></div>
  </div>
</div></section>

<section aria-labelledby="h-get"><div class="wrap">
  <h2 id="h-get">What you <em>get</em></h2>
  <div class="card"><div class="list">
    {''.join(f'<div class="li">{CHECK}<p><b>{a}:</b> <span>{b}</span></p></div>' for a, b in GET)}
  </div></div>
</div></section>

<section aria-labelledby="h-vs"><div class="wrap">
  <h2 id="h-vs">Not another <em>prompt library</em></h2>
  <p class="lead">You don't copy a giant prompt and rewrite it for your brand. You type one line.</p>
  <div class="vs">
    <div class="card"><h3>One prompt, not 5,000 words</h3><p>Tell it about your product. The film's structure, camera and timing are already tuned.</p></div>
    <div class="card"><h3>Voice and words in sync</h3><p>Every word on screen lands exactly when the voice says it, whatever your copy is.</p></div>
    <div class="card"><h3>Sound, check and export in one go</h3><p>Music, a sound for every move, a frame-by-frame quality check and a ready MP4.</p></div>
  </div>
</div></section>

<section aria-labelledby="h-for"><div class="wrap">
  <h2 id="h-for">Made <em>for</em></h2>
  <div class="for"><span>Founders launching an app or SaaS</span><span>Freelancers &amp; agencies</span><span>Marketers without a motion studio</span></div>
</div></section>

<section aria-labelledby="h-price"><div class="wrap">
  <div class="card price">
    <div class="tag">Founding price</div>
    <div class="amt" id="h-price">{PRICE}</div>
    <div class="one">One-time payment</div>
    <ul>
      <li>{CHECK}<span>Founding price for the first 20 buyers. Then the price goes up.</span></li>
      <li>{CHECK}<span>New templates added as free updates</span></li>
      <li>{CHECK}<span>7-day money-back guarantee</span></li>
      <li>{CHECK}<span>One user. Commercial use for your own and your clients' ads.</span></li>
    </ul>
    {BUY}
  </div>
</div></section>

<section aria-labelledby="h-faq"><div class="wrap">
  <h2 id="h-faq">Questions</h2>
  <div class="faq">
    {q("Do I need After Effects or any skills?", "No. You never open an editor. You type one prompt, approve three frames and get a finished MP4.")}
    {q("What do I need?", "A Claude Pro plan ($20/month, paid to Anthropic). Motion Engine works in Claude on desktop; phone support is coming.")}
    {q("Can I make ads for my clients?", "Yes. Use their logo, colours and copy and use the videos in their ads. You are responsible for having the rights to the brand assets you use.")}
    {q("Is the voice included?", "The voiceover uses ElevenLabs with your own account, which you connect once. You can also make videos without a voice. Commercial use of the voice follows your ElevenLabs plan.")}
    {q("Is it safe to pay? I'm not in the US.", "Yes. You pay through Gumroad, a US platform for digital products. It accepts international cards and you get your files instantly.")}
    {q("What if it's not for me?", "You have 7 days. Message us and you get a full refund.")}
  </div>
</div></section>

<section class="final"><div class="wrap">
  <h2>Your next ad, <em>one prompt</em> away.</h2>
  <p class="lead">Founding price {PRICE} · first 20 buyers · 7-day money-back</p>
  {BUY}
</div></section>
</main>
<footer><div class="wrap">Made by <a href="https://www.instagram.com/theaitoolfinds/" target="_blank" rel="noopener">@theaitoolfinds</a></div></footer>
"""

JS = """<script>(function(){var d=document.documentElement;if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;d.classList.add('js');requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('go')})});setTimeout(function(){d.classList.add('go')},1200)})();</script>"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Motion Engine</title>
<meta name="description" content="Premium motion design. One prompt. Zero skills. No After Effects.">
<meta name="color-scheme" content="dark">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
{JS}
{body}</body>
</html>
"""

out = H / ("motion-engine-landing.DRAFT.html" if DRAFT else "motion-engine-landing.html")
out.write_text(html, encoding="utf-8")
print("wrote", out, f"{out.stat().st_size/1024:.0f} KB")
