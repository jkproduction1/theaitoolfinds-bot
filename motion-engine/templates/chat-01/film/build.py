#!/usr/bin/env python3
"""Chat Story film (chat-01). VO-anchored: every time in the film is derived from the 10 voice lines.
usage: build.py /path/to/esbuild   -> assets/vo.mp3, assets/film.js, index.html, sound/plan.json"""
import base64, json, pathlib, subprocess, sys, mimetypes
import numpy as np
here = pathlib.Path(__file__).parent
ESB = sys.argv[1] if len(sys.argv) > 1 else 'esbuild'
_b = sorted(p for p in (here.parent / 'brands').glob('*') if p.suffix.lower() in ('.svg', '.png', '.webp', '.jpg')) if (here.parent / 'brands').exists() else []
LOGO = ('brands/' + _b[0].name) if _b else None          # brand logo slot: path to the customer's/brand's own file, e.g. 'brands/logo.svg' (None = neutral "LOGO" tile)
MUSIC, MUSIC_START = 't1', 14.63
DOFN = 6             # lens samples in the close-up only (everything else = layered baked blur)
SR = 48000
NAMES = ['01_him', '02_her', '03_him', '04_her', '05_him', '06_her', '07_him', '08_her', '09_him', '10_her']

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def trim(x, thr=0.02):
    k = int(0.01 * SR); env = np.convolve(np.abs(x), np.ones(k) / k, 'same'); idx = np.where(env > thr * env.max() * 4)[0]
    a, b = max(0, idx[0] - int(0.015 * SR)), min(len(x), idx[-1] + int(0.06 * SR)); y = x[a:b].copy()
    f = int(0.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4); return y
lines = []
for n in NAMES:
    x = trim(load(here / f'assets/vo/chat_{n}.mp3'))
    act = x[np.abs(x) > 0.02]; x *= 0.11 / max(1e-6, np.sqrt((act ** 2).mean()))      # equal speech RMS for both voices
    lines.append(x)
d = [len(x) / SR for x in lines]

# ---- schedule (seconds). Lines 3-7 jump in on each other (overlap OV), 1-2 and 8-10 are clean.
OV = 0.14
s = [0.0] * 10
s[0] = 0.45
s[1] = s[0] + d[0] + 0.18
s[2] = s[1] + d[1] + 0.24
for i in range(3, 7): s[i] = s[i - 1] + d[i - 1] - OV
s[7] = s[6] + d[6] + 0.26
# measured onset of the word "Got" inside line 8: end of the longest internal pause, first sample back above 12 % of peak
x8 = lines[7]; k = int(0.02 * SR); env = np.convolve(np.abs(x8), np.ones(k) / k, 'same'); loud = env > 0.12 * env.max()
idx = np.where(loud)[0]; gaps = np.diff(idx); gi = int(np.argmax(gaps)); assert gaps[gi] > 0.08 * SR, 'no pause found in line 8'
got_off = idx[gi + 1] / SR
tG = s[7] + got_off                 # "Got one." pill is readable on the spoken word
tM = tG + 0.85                      # pill reshapes into the card while it flies out
tK = tM + 0.8                       # confirm click
s[8] = tK + 0.5                     # "You're the best." + heart
READ = 6 / 3 + 0.3                  # card: six words
tC = max(s[8] + d[8] + 0.2, tM + 0.58 + READ - 0.1)   # card text is fully in at tM+0.58, flip starts at tC+0.1
s[9] = tC + 0.5                     # tile faces the camera on the word "OpenTable"
tX = s[8] + d[8] + 0.05             # card starts morphing into the logo tile right after "You're the best." (fills the gap)
DUR = round(s[9] + d[9] + 0.65, 2)
T = dict(s=[round(v, 3) for v in s], d=[round(v, 3) for v in d], tA2=round(s[1] - 0.47, 3), tA3=round(s[2] - 0.5, 3),
         tG=round(tG, 3), tM=round(tM, 3), tK=round(tK, 3), tC=round(tC, 3), tX=round(tX, 3), got_off=round(got_off, 3))
print(json.dumps(T), 'DUR', DUR)

vo = np.zeros(int((DUR + 0.5) * SR))
for x, t in zip(lines, s):
    i = int(t * SR); vo[i:i + len(x)] += x
import wave
with wave.open(str(here / 'assets/vo.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo, -1, 1) * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(here / 'assets/vo.wav'), '-b:a', '192k', str(here / 'assets/vo.mp3')], check=True)
(here / 'assets/vo.wav').unlink()

# ---- sound plan (approved sample set only)
ev = [[0.02, 'whoosh_soft_a', -7, -3, 0.0]]
pops = ['pop_soft_1', 'pop_soft_2']
ev += [[s[0] - 0.02, 'pop_soft_1', -9, 0, -0.25], [T['tA2'] + 0.05, 'whoosh_soft_a', -11, 3, 0.2], [s[1] - 0.02, 'pop_soft_2', -9, 2, 0.25],
       [T['tA3'] + 0.05, 'whoosh_soft_a', -10, 0, -0.1]]
for i in range(2, 7): ev.append([s[i] - 0.02, pops[i % 2], -8 + (i - 2) * 0.6, [0, 3, -2, 5, -4][i - 2], [-0.3, 0.3, 0.0, -0.3, 0.15][i - 2]])
for i in range(3, 7): ev.append([s[i] + 0.05, 'word_flick', -20, i, 0.2 * (-1) ** i])
ev += [[s[7] - 0.02, 'pop_soft_2', -9, -2, 0.0], [s[7] + 0.0, 'snap_soft', -13, -4, 0.0], [s[7] + 0.1, 'typing_soft', 10, 0, 0.0, max(0.2, got_off - 0.16)],
       [tG - 0.12, 'whoosh_soft_a', -10, 5, 0.0], [tG - 0.02, 'pop_soft_1', -8, -3, 0.0], [tG + 0.04, 'snap_soft', -11, -1, 0.0],
       [tM + 0.0, 'whoosh_soft_a', -6, -2, 0.0], [tM + 0.2, 'word_flick', -15, 0, -0.2], [tM + 0.36, 'word_flick', -15, 3, 0.2], [tM + 0.56, 'snap_soft', -12, -3, 0.0],
       [tK, 'click_soft', -6, 0, -0.1], [tK + 0.16, 'ping_done', -9, 0, 0.0],
       [s[8] - 0.02, 'pop_soft_1', -9, 4, -0.2],
       [tX + 0.0, 'whoosh_soft_a', -8, 1, 0.0], [tX + 0.42, 'word_flick', -16, 2, 0.0], [s[9] - 0.03, 'snap_soft', -10, -2, 0.0], [s[9] + 0.07, 'ping_done', -17, 5, 0.0],
       [s[9] + d[9] + 0.1, 'word_flick', -21, 6, 0.0]]
ev.sort(key=lambda e: e[0])
plan = dict(dur=DUR, music=MUSIC, music_start=MUSIC_START, music_lufs=-25, vo='vo.mp3', T=T, events=ev,
            sfx_dir=str((here / '../../../sound/library').resolve()))
(here / 'sound/plan.json').write_text(json.dumps(plan, indent=1))

# ---- page
subprocess.run([ESB, str(here / 'src/film.js'), '--bundle', '--format=iife', '--minify', f'--outfile={here / "assets/film.js"}', '--log-level=warning'], check=True)
faces = ''
for w in (400, 500):
    b = base64.b64encode((here / f'assets/geist-latin-{w}-normal.woff2').read_bytes()).decode()
    faces += f"@font-face{{font-family:'Geist';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
logo = 'null'
if LOGO:
    p = here.parent / LOGO; mt = mimetypes.guess_type(p.name)[0] or 'image/png'
    logo = json.dumps(f'data:{mt};base64,' + base64.b64encode(p.read_bytes()).decode())
CSS = faces + """
html,body{margin:0;background:#0A0507}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0507;font-family:Geist}
#out{position:absolute;inset:0;width:1080px;height:1920px}
#grain{position:absolute;inset:0;width:1080px;height:1920px;opacity:.055;mix-blend-mode:overlay;pointer-events:none}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%);pointer-events:none}
.pre{position:absolute;opacity:0;font-family:Geist}
"""
BODY = ('<canvas id="out" width="1080" height="1920"></canvas><canvas id="grain" width="1080" height="1920"></canvas><div id="vig"></div>'
        '<span class="pre" style="font-weight:400">a</span><span class="pre" style="font-weight:500">a</span>')
JS = (f"window.__CHAT={{T:{json.dumps(T)},DUR:{DUR},DOFN:{DOFN},LOGO:{logo}}};")
JS2 = (f"const proxy={{_t:0}};Object.defineProperty(proxy,'t',{{get(){{return this._t}},set(v){{this._t=v;window.__chatRender(v)}}}});"
       f"const tl=gsap.timeline({{paused:true}});tl.to(proxy,{{t:{DUR},duration:{DUR},ease:'none'}},0);"
       "window.__timelines=window.__timelines||{};window.__timelines['main']=tl;tl.seek(0);"
       "const go=()=>{const L=window.__CHAT.LOGO;if(!L)return window.__chatGo(null);const im=new Image();im.onload=()=>window.__chatGo(im);im.onerror=()=>window.__chatGo(null);im.src=L;};"
       "Promise.all([document.fonts.load('400 40px Geist'),document.fonts.load('500 40px Geist')]).then(go,go);")
html = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
        '<style>' + CSS + '</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{DUR}" data-track-index="1" style="position:absolute;inset:0">{BODY}</div></div>'
        '<script>' + JS + '</script><script src="assets/film.js"></script><script>' + JS2 + '</script></body></html>')
(here / 'index.html').write_text(html)
print('ok', len(html))
