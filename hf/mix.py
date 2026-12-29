"""hf/mix.py <name>  -> remix the audio of hf/work/<name>/renders/final.mp4 from its stems (Jan, 2026-12-29).

Music ducks under the voice (sidechain): full level in the gaps where results play, ~10-12 dB lower while
the voice speaks, so the voice always sits clearly on top and the track breathes with more dynamics.
Then the whole mix is normalised to -14 LUFS / -1 dBTP (Reels/TikTok level). Video stream is copied untouched.

Stems come from the <audio> clips in hf/work/<name>/index.html: #vo (voice), #mus (music), #fx (sfx).
MUSIC_GAP (env, default 0.13) = music level where nobody talks; the data-volume in index.html is ignored.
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
gap = float(os.getenv("MUSIC_GAP", "0.13"))

def inp(c):
    return ["-i", str(W / c["src"])]

def place(i, c, vol, label):
    d = int(float(c.get("data-start", 0)) * 1000)
    return (f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=duration={c['data-duration']},"
            f"volume={vol},adelay={d}|{d},apad[{label}]")

args = ["ffmpeg", "-v", "error", "-y", "-i", str(final)] + inp(vo) + inp(mus) + (inp(fx) if fx else [])
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(final)],
                     capture_output=True, text=True).stdout.strip()
f = [place(1, vo, vo.get("data-volume", 1), "v"),
     place(2, mus, gap, "m"),
     "[v]asplit[v1][key]",
     # duck: fast attack, slow-ish release so the music swells back in the gaps without pumping between words
     "[m][key]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=450:knee=4[md]"]
mixin = "[v1][md]"
if fx:
    f.append(place(3, fx, fx.get("data-volume", 1), "x")); mixin += "[x]"
n = 3 if fx else 2
f.append(f"{mixin}amix=inputs={n}:normalize=0:duration=longest,atrim=duration={dur},"
         "loudnorm=I=-14:TP=-1:LRA=11,aresample=48000[out]")
tmp = final.with_name("final_mix.mp4")
subprocess.run(args + ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[out]", "-c:v", "copy",
                       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], check=True)
tmp.replace(final)
print(f"mix: ducked music (gap {gap}), -14 LUFS -> {final}")
