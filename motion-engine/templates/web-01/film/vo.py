"""web-01 VO: cut the Sarah take only inside its measured silences, place each piece on the film's beats -> assets/vo_web.mp3"""
import subprocess
SRC = "assets/web01_sarah.mp3"; D = 15.0
SEG = [(0.0, 1.31, .15), (1.31, 2.69, 1.9), (2.69, 3.92, 3.9), (3.92, 4.59, 6.5), (4.59, 5.28, 8.1), (5.28, 6.06, 9.68), (6.06, 7.37, 11.6), (7.37, 8.42, 13.0), (8.42, 9.45, 13.9)]
f, parts = [], []
for k, (a, b, at) in enumerate(SEG):
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-0.01:.3f}:d=0.01,adelay={int(at*1000)}|{int(at*1000)}[s{k}]"); parts.append(f"[s{k}]")
f.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0:duration=longest,apad=whole_dur={D}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(f), "-map", "[o]", "-t", str(D), "-ac", "2", "-ar", "48000", "assets/vo_web.mp3"], check=True); print("ok")
