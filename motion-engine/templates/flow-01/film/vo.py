"""flow-01 VO: cut the Sarah take ONLY inside its real silences and place each piece on the film's beats -> assets/vo_flow.mp3
(word timestamps of the take are ~0.15 s early, so cuts come from measured silences, not from them)."""
import subprocess
SRC = "assets/flow01_sarah.mp3"; D = 15.0
# (cut in, cut out, film time): "Christmas orders, flying in." / "Now Shopify works right in your chat." / "Connect your store once." /
# "Then just ask." / "Your best week this year, in seconds." / "Your store." / "Just ask."
SEG = [(0.0, 2.13, 0.10), (2.13, 4.45, 2.30), (4.45, 5.82, 4.70), (5.82, 7.05, 6.60), (7.05, 9.63, 9.55), (9.63, 10.45, 13.05), (10.45, 11.32, 13.85)]
f, parts = [], []
for k, (a, b, at) in enumerate(SEG):
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-0.01:.3f}:d=0.01,adelay={int(at*1000)}|{int(at*1000)}[s{k}]")
    parts.append(f"[s{k}]")
f.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0:duration=longest,apad=whole_dur={D}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(f), "-map", "[o]", "-t", str(D), "-ac", "2", "-ar", "48000", "assets/vo_flow.mp3"], check=True)
print("ok")
