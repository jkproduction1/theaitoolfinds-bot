"""Place VO sentences on the film's beats: python3 vo.py <name>  -> assets/vo_<name>.mp3 (14.85 s)"""
import json, subprocess, sys
n = sys.argv[1]; W = json.load(open(f"assets/glow01_{n}.json"))
# sentence = (first word index, last word index, start time in film)
SENT = [(0, 2, 0.05), (3, 5, 1.65), (6, 10, 3.85), (11, 18, 6.95), (19, 22, 10.3), (23, 26, 12.6)]
f, parts = [], []
for k, (a, b, at) in enumerate(SENT):
    s0 = max(0, W[a]["start"] - 0.04); s1 = W[b]["end"] + 0.12
    f.append(f"[0:a]atrim={s0:.3f}:{s1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={s1-s0-0.06:.3f}:d=0.06,adelay={int(at*1000)}|{int(at*1000)}[s{k}]")
    parts.append(f"[s{k}]")
f.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0:duration=longest,apad=whole_dur=14.85[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"assets/glow01_{n}.mp3", "-filter_complex", ";".join(f), "-map", "[o]", "-t", "14.85", "-ac", "2", "-ar", "48000", f"assets/vo_{n}.mp3"], check=True)
print("ok", n)
