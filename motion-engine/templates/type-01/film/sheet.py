"""python3 sheet.py <snapshot_dir|latest> <out.jpg> [cols] — contact sheet of the snapshot frames"""
import sys, glob, os
from PIL import Image
d = sys.argv[1]
if d == "latest": d = max(glob.glob(".hyperframes/artifacts/snapshots/*/"), key=os.path.getmtime)
fs = sorted(glob.glob(d + "/frame-*.png")); cols = int(sys.argv[3]) if len(sys.argv) > 3 else 9
w, h, g = 216, 384, 6; rows = -(-len(fs) // cols)
o = Image.new("RGB", (cols * (w + g) - g, rows * (h + g) - g), (40, 40, 40))
for i, f in enumerate(fs): o.paste(Image.open(f).convert("RGB").resize((w, h)), ((i % cols) * (w + g), (i // cols) * (h + g)))
o.save(sys.argv[2], quality=88); print(len(fs), o.size)
