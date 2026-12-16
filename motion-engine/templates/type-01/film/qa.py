"""python3 qa.py [video] — frame-diff QA (stills > 0.5 s, jerks) + per-word sync table measured from the rendered frames:
for every spoken word, the first frame at which the word's screen region has reached 60 % of its settled ink."""
import json, subprocess, sys
import numpy as np
P = json.load(open('sound/plan.json')); FPS = 30
V = sys.argv[1] if len(sys.argv) > 1 else 'renders/raw.mp4'
def frames(w, h):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', V, '-vf', f'scale={w}:{h}', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
F = frames(135, 240)
d = np.abs(np.diff(F, axis=0)).mean((1, 2))
print('frames', len(F), 'dur %.2f' % (len(F) / FPS), 'mean diff', round(d.mean(), 3), 'min', round(d.min(), 4), 'max', round(d.max(), 2), 'at', round(d.argmax() / FPS, 2))
for th in (0.02, 0.05):
    run = best = 0
    for x in d < th: run = run + 1 if x else 0; best = max(best, run)
    print('longest run with diff<%.2f: %.2f s' % (th, best / FPS))
sp = [(round(i / FPS, 2), round(d[i], 2)) for i in range(1, len(d) - 1) if d[i] > 1.2 and d[i] > 3 * max(d[i - 1], d[i + 1])]
print('isolated spikes:', sp)
print('top 6 diffs:', [(round(i / FPS, 2), round(d[i], 2)) for i in np.argsort(d)[::-1][:6]])
# sync, measured from the frames: mask = pixels bright once the word has settled (ref) and dark just before it (pre);
# on-screen = first frame where >= 60 % of that mask is lit. Odometer digits: first frame the outline stops moving.
G = frames(540, 960); TH = 105
rows = [(w['w'], w['s']) for w in P['words'] if w['w'] != 'hundred']
rows = [r for r in rows if r[0] != 'seventy-seven'] + [('7 (2nd)', P['T']['d2']), ('7 (3rd)', P['T']['d3'])]
rows = sorted([('7 (1st)', s) if n == 'Seven' else (n, s) for n, s in rows], key=lambda r: r[1])
print('\nword        spoken  on-screen  d(frames)'); worst = 0
fi = lambda t: int(min(len(G) - 1, max(0, round(t * FPS))))
for j, (n, s) in enumerate(rows):
    nxt = rows[j + 1][1] if j + 1 < len(rows) else s + 9
    ref = min(s + (0.12 if n.startswith('7') else 0.20), nxt - 0.09); pre = s - (0.30 if n.startswith('7') else 0.13)
    if n == 'Music': ref, pre = s + 0.1, None
    m = (G[fi(ref)] > TH) & ((G[fi(pre)] < 80) if pre is not None else True)
    ink = (G[:, m] > TH).mean(1); full = ink[fi(ref)]
    lo = [i for i in range(0, fi(ref) + 1) if ink[i] < 0.6 * full]
    on = (lo[-1] + 1) if lo else 0
    df = on - round(s * FPS); worst = max(worst, abs(df) if n != 'Music' else 0)
    print(f"{n:11s} {s:6.2f}  {on / FPS:6.2f}     {df:+d}" + ('   (opening frame: on screen from the start by design)' if n == 'Music' else ''))
print('worst |d| (after the opening word) =', worst, 'frames')
