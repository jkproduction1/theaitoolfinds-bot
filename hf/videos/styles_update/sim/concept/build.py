import json, sys
from pathlib import Path
H = Path(__file__).parent; sc = (H.parent / 'script.txt').read_text().strip(); vj = H.parent / 'voice' / 'v.json'
if vj.exists():
    v = json.load(open(vj)); m = []
    for w in v:
        if m and not any(ch.isalnum() for ch in w['word']): m[-1]['end'] = w['end']
        else: m.append(w)
else:  # estimate: 2.7 words/s, pause after sentences
    m, t = [], .2
    for w in sc.split(): m.append({'word': w, 'start': t, 'end': t + .3}); t += .37 + (.25 if w[-1] in '.!?' else 0)
assert len(m) == len(sc.split()), (len(m), len(sc.split()))
name = sys.argv[1]; s = (H / (name + '.html')).read_text().replace('/*WORDS*/[]', json.dumps(m)).replace("/*SCRIPT*/''", json.dumps(sc))
(H / (name + '_built.html')).write_text(s); print('built', len(m), m[-1]['end'])
