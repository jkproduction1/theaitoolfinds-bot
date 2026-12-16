"""Motion Engine · mix sound events + music bed and mux with a rendered video.

python3 mix.py <events.json> <video.mp4> <out.mp4> [--music-dir DIR]
events.json: {"dur", "music", "m0", "T", "events": [[t, name, gain_db, kwargs], ...]} (written by a template's build.py)
Music sits ~ -22 LUFS under the sfx, ducks hard during the "tension" window (T4..TZ), fades only in the last 0.5 s.
Final: two-pass loudnorm to -14 LUFS integrated, true peak <= -1 dBTP.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from sfx import SR, render_events  # noqa: E402

ev_path, video, out = sys.argv[1], sys.argv[2], sys.argv[3]
music_dir = Path(sys.argv[sys.argv.index("--music-dir") + 1]) if "--music-dir" in sys.argv else Path(__file__).parents[2] / "video/public/music"
cfg = json.loads(Path(ev_path).read_text())
DUR, T = cfg["dur"], cfg["T"]
tmp = Path(tempfile.mkdtemp())


def lufs(x):
    p = tmp / "m.wav"; _wav(x, p)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])


def _wav(x, p):
    import wave
    y = np.clip(x, -1, 1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y * 32767).astype("<i2").tobytes())


# --- sfx
sfx = render_events([(e[0], e[1], e[2], e[3]) for e in cfg["events"]], DUR)

# --- music bed
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(cfg["m0"]), "-t", str(DUR + 0.5), "-i", str(music_dir / f"{cfg['music']}.mp3"),
                      "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
mus = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)[:len(sfx)]
mus = np.pad(mus, ((0, len(sfx) - len(mus)), (0, 0)))
t = np.arange(len(mus)) / SR
g = np.ones_like(t)
g *= np.clip(t / 0.25, 0, 1)                                           # tiny fade-in (frame 0 already moving)
g *= np.clip((DUR - t) / 0.5, 0, 1)                                    # fade only the last 0.5 s
# duck hard for the tension beat ("Still searching.") and a short dip under the zoom whoosh
duck = np.interp(t, [T["T4"] - 0.15, T["T4"] + 0.1, T["TZ"] - 0.1, T["TL"] + 0.05], [1, 0.18, 0.18, 1])
g *= np.where((t > T["T4"] - 0.15) & (t < T["TL"] + 0.05), duck, 1)
mus *= g[:, None]
# target: music alone ≈ -22 LUFS (measure on the un-ducked bed)
cur = lufs(mus * 1.0)
mus *= 10 ** ((-22 - cur) / 20)
mix = sfx + mus
_wav(np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1), tmp / "mix.wav")

# --- two-pass loudnorm to -14 LUFS / -1 dBTP
p1 = subprocess.run(["ffmpeg", "-nostats", "-i", str(tmp / "mix.wav"), "-af", "loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
js = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "mix.wav"), "-af", ln + ",alimiter=limit=0.8:level=false", "-ar", "48000", str(tmp / "final.wav")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", str(tmp / "final.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
                "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
r = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = r.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0].strip()
TP = r.split("True peak:")[1].split("Peak:")[1].split("dBFS")[0].strip()
print(f"done {out}  I={I} LUFS  TP={TP} dBTP  music_raw={cur:.1f} LUFS")
