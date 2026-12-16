"""python3 qa.py — frame-diff QA of renders/raw.mp4: stills > 0.5 s, spikes (jerks), per-beat sync table."""
import json, subprocess
import numpy as np
P = json.load(open('sound/plan.json')); T = P['T']; FPS = 30
w, h = 135, 240
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'renders/raw.mp4', '-vf', f'scale={w}:{h}', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
d = np.abs(np.diff(F, axis=0)).mean((1, 2))
print('frames', len(F), 'mean diff', round(d.mean(), 3), 'min', round(d.min(), 4), 'max', round(d.max(), 2), 'at', round(d.argmax() / FPS, 2))
still = d < 0.02; run = best = 0
for i, s in enumerate(still):
    run = run + 1 if s else 0; best = max(best, run)
print('longest near-still run (diff<0.02): %.2f s' % (best / FPS))
# spikes: a frame whose diff is > 3x both neighbours (a jerk / pop), ignoring tiny values
sp = [(round(i / FPS, 2), round(d[i], 2)) for i in range(1, len(d) - 1) if d[i] > 1.2 and d[i] > 3 * max(d[i - 1], d[i + 1])]
print('isolated spikes:', sp)
print('top 8 diffs:', [(round(i / FPS, 2), round(d[i], 2)) for i in np.argsort(d)[::-1][:8]])
S = {x['w'].lower(): x['s'] for x in P['words']}
rows = [('Open', S['open'], 'k1 "Open" in', S['open'] - .05), ('Framer', S['framer'], 'cursor lands on the Framer icon', T['land']), ('Describe', S['describe'], 'pill open, typing starts', T['type0']),
        ('site', S['site'], 'k2 "site." in', S['site'] - .05), ('Agents', S['agents'], 'carousel fans out', T['fan']), ('it', S['it'], 'k3 "it." in', S['it'] - .05),
        ('Live', S['live'], 'Publish -> Live morph', T['live']), ('seconds', S['seconds'], 'URL in', T['url'])]
for wd, ws, ev, et in rows: print(f'{wd:9s} {ws:6.2f}  {ev:32s} {et:6.2f}  d={et - ws:+.2f}')
