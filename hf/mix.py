"""hf/mix.py <name>  -> remix the audio of hf/work/<name>/renders/final.mp4 from its stems (Jan, 2026-12-29).

Voice loud, music one steady low level under it (no ducking: Jan, 2026-12-29, "one level, voice loud, music quieter").
Then the whole mix is normalised to -14 LUFS / -1.5 dBTP (Instagram level, clean: no clipping, voice quality kept). Video stream is copied untouched.

Stems come from the <audio> clips in hf/work/<name>/index.html: #vo (voice), #mus (music), #fx (sfx).
MUSIC_VOL (env, default 0.07) = steady music level; the data-volume in index.html is ignored.
Called automatically at the end of hf/render.sh; safe to re-run on its own (no re-render needed).
"""
import os, re, subprocess, sys
from pathlib import Path

W = Path(__file__).parent / "work" / sys.argv[1]
html = (W / "index.html").read_text()
clips = {}
for tag in re.findall(r"<audio[^>]*>", html):
    a = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
    clips[a.get("id")] = a
vo, mus, fx = clips.get("vo"), clips.get("mus"), clips.get("fx")
if not (vo and mus):
    sys.exit("mix: no #vo/#mus clip, keeping the rendered audio")
final = W / "renders" / "final.mp4"
gap = float(os.getenv("MUSIC_VOL", "0.07"))

def inp(c):
    return ["-i", str(W / c["src"])]

def place(i, c, vol, label):
    d = int(float(c.get("data-start", 0)) * 1000)
    return (f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=duration={c['data-duration']},"
            f"volume={vol},adelay={d}|{d},apad[{label}]")

args = ["ffmpeg", "-v", "error", "-y", "-i", str(final)] + inp(vo) + inp(mus) + (inp(fx) if fx else [])
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(final)],
                     capture_output=True, text=True).stdout.strip()
f = [place(1, vo, vo.get("data-volume", 1), "v0"),
     # voice: gentle compression only (keeps the ElevenLabs quality; no squashing)
     "[v0]acompressor=threshold=0.1:ratio=2:attack=10:release=150:makeup=1.5[v]",
     place(2, mus, gap, "m"),
     ]
mixin = "[v][m]"
if fx:
    f.append(place(3, fx, fx.get("data-volume", 1), "x")); mixin += "[x]"
n = 3 if fx else 2
f.append(f"{mixin}amix=inputs={n}:normalize=0:duration=longest,atrim=duration={dur}[out]")
wav = final.with_name("mix.wav")
subprocess.run(args + ["-filter_complex", ";".join(f), "-map", "[out]", "-ar", "48000", str(wav)], check=True)
# Instagram level: -14 LUFS, true peak -1.5 dBTP, two-pass linear loudnorm = one clean gain change, no limiter distortion
import json
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
      f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}")
tmp = final.with_name("final_mix.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-af", ln + ",aresample=48000",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
tmp.replace(final); wav.unlink()
print(f"mix: voice + steady music {gap}, -14 LUFS / -1.5 dBTP -> {final}")
