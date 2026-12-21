"""island-01 VO: cut the Sarah take only inside its measured silences, place each piece on the film's beats -> assets/vo_island.mp3"""
import subprocess
SRC = "assets/island01_sarah.mp3"; D = 15.0
SEG = [(0.0, 1.17, .35), (1.17, 1.99, 3.8), (1.99, 2.77, 5.9), (2.77, 4.3, 7.05), (4.3, 5.45, 10.05), (5.45, 6.89, 12.8), (6.89, 7.77, 14.1)]
f, parts = [], []
for k, (a, b, at) in enumerate(SEG):
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-0.01:.3f}:d=0.01,adelay={int(at*1000)}|{int(at*1000)}[s{k}]"); parts.append(f"[s{k}]")
f.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0:duration=longest,apad=whole_dur={D}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(f), "-map", "[o]", "-t", str(D), "-ac", "2", "-ar", "48000", "assets/vo_island.mp3"], check=True); print("ok")
