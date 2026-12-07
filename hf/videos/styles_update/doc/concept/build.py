import json, sys
from pathlib import Path
H = Path(__file__).parent
v = json.load(open(H.parent / 'voice' / 'v.json'))
m = []
for w in v:
    if m and not any(ch.isalnum() for ch in w['word']): m[-1]['end'] = w['end']
    else: m.append(w)
sc = (H.parent / 'script.txt').read_text().strip()
assert len(m) == len(sc.split()), (len(m), len(sc.split()))
s = (H / 'doc_story.html').read_text().replace('/*WORDS*/[]', json.dumps(m)).replace("/*SCRIPT*/''", json.dumps(sc))
(H / 'doc_story_built.html').write_text(s); print('built', len(m), m[-1]['end'])
