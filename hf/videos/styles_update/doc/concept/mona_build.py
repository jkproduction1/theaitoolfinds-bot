"""Build the Mona Lisa blind test v2 (kit fixes: lighter/shorter wipes, bigger stamps, no lens HUD) for local rendering:
local three.js + fonts, and the real ElevenLabs voice timings if voice/mona_v.json exists."""
import json
from pathlib import Path
H = Path(__file__).parent
s = (H.parent / 'blindtest' / 'story2.html').read_text()
s = s.replace('https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js', './three.module.js')
ff = ("<style>@font-face{font-family:'EB Garamond';font-style:italic;font-weight:500;src:url(eb-garamond-latin-500-italic.woff2)}"
      "@font-face{font-family:'DM Serif Display';src:url(dm-serif-display-latin-400-normal.woff2)}"
      "@font-face{font-family:'JetBrains Mono';src:url(jetbrains-mono-latin-400-normal.woff2)}"
      "@font-face{font-family:'Inter';font-weight:900;src:url(inter-latin-800-normal.woff2)}</style>")
s = s.replace('</head>', ff + '</head>', 1)
vj = H.parent / 'voice' / 'mona_v.json'
if vj.exists():
    m = []
    for w in json.load(open(vj)):
        if m and not any(c.isalnum() for c in w['word']): m[-1]['end'] = w['end']
        else: m.append(w)
    sc = (H.parent / 'blindtest' / 'script.txt').read_text().strip()
    assert len(m) == len(sc.split()), (len(m), len(sc.split()))
    i = s.index('const WORDS = ['); j = s.index('\n', i); old = json.loads(s[i + len('const WORDS = '):s.index('}], SCRIPT', i) + 2])
    assert len(old) == len(m)
    # time warp: the story keeps its own timeline (old word times); export maps voice time -> story time at every word start
    warp = [[0, 0]] + [[round(n['start'], 3), o['start']] for n, o in zip(m, old)] + [[round(m[-1]['end'] + 1.2, 3), old[-1]['end'] + 1.2]]
    s = s.replace('</head>', '<script>window.WARP=' + json.dumps(warp) + ';</script></head>', 1)
    print('voice words', len(m), m[-1]['end'])
(H / 'mona_built.html').write_text(s); print('built')
