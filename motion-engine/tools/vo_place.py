"""Motion Engine: place a voice take on a film's beats without clipping words.
python3 motion-engine/tools/vo_place.py <take.mp3> <n_sentences> <beat1,beat2,...> <dur> <out.mp3>
Finds the n-1 longest real silences inside the take (word timestamps from TTS are ~0.15 s early, so we never cut on them),
cuts in the middle of each silence and puts sentence k at beat k (film seconds)."""
import subprocess, sys
import numpy as np
src, n, beats, D, out = sys.argv[1], int(sys.argv[2]), [float(x) for x in sys.argv[3].split(",")], float(sys.argv[4]), sys.argv[5]
assert len(beats) == n, "one beat per sentence"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(float) / 32768; SR = 16000; h = 80
e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + h] ** 2)) + 1e-9) for i in range(0, len(x) - h, h)])
q = e < -45; runs = []; i = 0
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        a, b = i * h / SR, j * h / SR
        if a > 0.2 and b < len(x) / SR - 0.1: runs.append((b - a, (a + b) / 2))
        i = j
    else: i += 1
cuts = sorted(c for _, c in sorted(runs, reverse=True)[:n - 1])
assert len(cuts) == n - 1, f"found only {len(cuts)} pauses for {n} sentences"
edges = [0.0] + cuts + [len(x) / SR]
f, parts = [], []
for k in range(n):
    a, b, at = edges[k], edges[k + 1], beats[k]
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-0.01:.3f}:d=0.01,adelay={int(at*1000)}|{int(at*1000)}[s{k}]"); parts.append(f"[s{k}]")
f.append("".join(parts) + f"amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={D}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(f), "-map", "[o]", "-t", str(D), "-ac", "2", "-ar", "48000", out], check=True)
print("cuts", [round(c, 3) for c in cuts], "->", out)
