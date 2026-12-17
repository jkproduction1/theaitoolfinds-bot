#!/usr/bin/env python3
"""Screen to Flat stills (Linear spec ad): bundles src/main.js and writes s/index.html.
Own monitor design + own UI (no real device or app UI copied). Fonts are inlined (base64) so canvas text is ready synchronously."""
import base64, pathlib, subprocess, sys
here = pathlib.Path(__file__).parent
ESB = sys.argv[1] if len(sys.argv) > 1 else 'esbuild'
subprocess.run([ESB, str(here/'src/main.js'), '--bundle', '--format=iife', '--minify',
                f'--outfile={here/"s/assets/screen.js"}', '--log-level=warning'], check=True)
faces = ''
for w in (400, 500):
    b = base64.b64encode((here/f's/assets/geist-latin-{w}-normal.woff2').read_bytes()).decode()
    faces += f"@font-face{{font-family:'Geist';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
CSS = faces + """
html,body{margin:0;background:#06060C}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#06060C;font-family:Geist}
canvas.sh{position:absolute;inset:0;width:1080px;height:1920px}
#grain{position:absolute;inset:0;width:1080px;height:1920px;opacity:.045;mix-blend-mode:overlay;pointer-events:none}
#vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%);pointer-events:none}
.pre{position:absolute;opacity:0;font-family:Geist}
"""
scenes = ''.join(f'<canvas class="sh" id="c{i}" width="1080" height="1920"></canvas>' for i in range(1, 6))
scenes += '<canvas id="grain" width="1080" height="1920"></canvas>'
scenes += '<span class="pre" style="font-weight:400">a</span><span class="pre" style="font-weight:500">a</span>'
N = 5
JS = "const tl=gsap.timeline({paused:true});" + "".join(
    f"tl.set('#c{i}',{{opacity:{1 if i==1 else 0}}},0);" for i in range(1, N+1)) + "".join(
    f"tl.set('#c{i}',{{opacity:0}},{i});tl.set('#c{i+1}',{{opacity:1}},{i});" for i in range(1, N)) + (
    f"tl.to({{}},{{duration:1}},{N-1});window.__timelines=window.__timelines||{{}};window.__timelines['main']=tl;tl.seek(0);")
html = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
        '<style>'+CSS+'</style></head><body>'
        f'<div id="root" data-composition-id="main" data-start="0" data-duration="{N}" data-width="1080" data-height="1920" data-motion-blur="off">'
        f'<div class="clip" data-start="0" data-duration="{N}" data-track-index="1" style="position:absolute;inset:0">'+scenes+'</div></div>'
        '<script src="assets/screen.js"></script><script>'+JS+'</script>'
        '<script>Promise.all([document.fonts.load("400 40px Geist"),document.fonts.load("500 40px Geist")]).then(()=>window.__screenGo(),()=>window.__screenGo());</script>'
        '</body></html>')
(here/'s/index.html').write_text(html)
print('ok', len(html))
