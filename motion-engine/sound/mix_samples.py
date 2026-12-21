"""Motion Engine · mix with REAL samples (no synthesis): VO + approved sfx samples + ambience + music, mux with video.

python3 mix_samples.py <plan.json> <video.mp4> <out.mp4> [--music-dir DIR]
plan.json: {"dur", "music", "vo" (file next to plan's ../assets), "events": [[t, sample, gain_db, semitones, pan], ...],
            "sfx_dir", "beats"?, "music_start"?}
- sfx: each sample pitched by resampling (±semitones), panned, gain in dB (0 dB = sample as delivered)
- ambience_loop runs under everything (never a silent gap), music bed ducked -8 dB while the VO speaks
- final: two-pass loudnorm -14 LUFS integrated, true peak <= -1 dBTP
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

SR = 48000
plan_p, video, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
music_dir = Path(sys.argv[sys.argv.index("--music-dir") + 1]) if "--music-dir" in sys.argv else Path(__file__).parents[2] / "video/public/music"
P = json.loads(plan_p.read_text())
DUR = float(P["dur"]); N = int((DUR + 0.6) * SR)
tmp = Path(tempfile.mkdtemp())
sfx_dir = Path(P["sfx_dir"])
assets = plan_p.parent.parent / "assets"


def load(path, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float)


def place(buf, x, t):
    i = int(t * SR)
    if i >= len(buf): return
    n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n]


def wav(x, p):
    import wave
    y = np.clip(x, -1, 1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())


def lufs(x):
    p = tmp / "m.wav"; wav(x, p)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


cache = {}
sfx = np.zeros((N, 2))
for ev in P["events"]:
    t, name, g, st, pan = ev[:5]; dur = ev[5] if len(ev) > 5 else None
    if name not in cache: cache[name] = load(sfx_dir / f"{name}.mp3")
    x = cache[name]
    if dur:                                    # optional trim with a short fade-out
        n = int(dur * SR); x = x[:n].copy(); f = min(len(x), int(0.06 * SR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
    if st:                                     # pitch by resampling (changes length slightly, like a sampler)
        r = 2 ** (st / 12); idx = np.arange(0, len(x) - 1, r)
        x = np.stack([np.interp(idx, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    x = x * 10 ** (g / 20)
    l, rgt = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    x = x * np.array([l, rgt]) * np.sqrt(2)
    place(sfx, x, t)

# ambience under everything (looped, crossfaded)
amb = load(sfx_dir / "ambience_loop.mp3"); bed = np.zeros((N, 2)); pos = 0; xf = int(0.5 * SR)
while pos < N:
    seg = amb.copy()
    if pos: seg[:xf] *= np.linspace(0, 1, xf)[:, None]
    seg[-xf:] *= np.linspace(1, 0, xf)[:, None]
    place(bed, seg, pos / SR); pos += len(seg) - xf
bed *= 10 ** (-26 / 20) / max(1e-6, np.sqrt((amb ** 2).mean()) / 0.1)   # quiet room tone

# VO
vo = np.zeros((N, 2))
if P.get("vo"): v = load(assets / P["vo"]); place(vo, v, 0.0)   # "vo" optional (music + sfx only films)
env = np.abs(vo).max(1); k = int(0.08 * SR)
env = np.convolve(env, np.ones(k) / k, "same")
speaking = np.convolve((env > 0.02).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same").clip(0, 1)

# music bed
m0 = float(P.get("music_start", 81.0))
mus = load(music_dir / f"{P['music']}.mp3", m0, DUR + 0.6)[:N]
mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
t = np.arange(N) / SR
g = np.clip(t / 0.04, 0, 1) * np.clip((DUR - t) / 0.5, 0, 1)
mus = mus * g[:, None]
cur = lufs(mus); mus *= 10 ** ((float(P.get("music_lufs", -21)) - cur) / 20)   # optional plan key, default -21
mus *= (10 ** (float(P.get("duck_db", -8)) * speaking / 20))[:, None]   # duck under VO (plan key duck_db, default -8 dB)

# VO level ~ -16 LUFS alone, sfx relative to it as planned
if P.get("vo"): cv = lufs(vo); vo *= 10 ** ((-16 - cv) / 20)
mix = vo + sfx * 10 ** (-6 / 20) + mus + bed
mix = mix[:int(DUR * SR)]
wav(np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1), tmp / "mix.wav")
p1 = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp / "mix.wav"), "-af", "loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
js = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "mix.wav"), "-af", ln + ",alimiter=limit=0.8:level=false", "-ar", "48000", str(tmp / "final.wav")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", str(tmp / "final.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
                "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0].strip()
TP = r.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0].strip()
# silence check (50 ms windows below -50 dBFS)
y = mix; w = int(0.05 * SR); rms = [np.sqrt((y[i:i + w] ** 2).mean()) for i in range(0, len(y) - w, w)]
silw = [round(i * 0.05, 2) for i, x in enumerate(rms) if 20 * np.log10(x + 1e-9) < -50]; sil = f"{len(silw)} {silw[:12]}"
print(f"done {out}  I={I} LUFS  TP={TP} dBTP  silent_50ms_windows={sil}")
