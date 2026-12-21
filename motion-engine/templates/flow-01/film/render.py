"""flow-01 film: render frames/scene.html (window.setT) at 30 fps -> renders/raw.mp4 (silent). Resumable.
Real motion blur (v4, Jan: "make it smooth like motion design"): inside the BLUR ranges every frame is the average of SUB
sub-frames spread over a 180-degree shutter (like AE motion blur), elsewhere one sample.
python3 render.py [dur]"""
import sys, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
H = Path(__file__).parent; SC = H.parent / "frames" / "scene.html"
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0; N = int(DUR * 30)
BLUR = [(0.0, 2.8), (3.66, 6.5), (8.8, 9.35)]; SUB = 8; SHUTTER = 0.5
fr = H / "renders" / "frames"; fr.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(SC.resolve().as_uri()); pg.wait_for_function("document.title==='ok'")
    tmp = fr / "_sub.png"
    for i in range(N):
        p = fr / f"f{i:04d}.jpg"
        if p.exists(): continue
        t = i / 30
        if any(a <= t <= z for a, z in BLUR):
            acc = None
            for k in range(SUB):
                pg.evaluate("t=>window.setT(t)", t + ((k + .5) / SUB - .5) * SHUTTER / 30)
                pg.screenshot(path=str(tmp)); im = np.asarray(Image.open(tmp).convert("RGB"), np.float32)
                acc = im if acc is None else acc + im
            Image.fromarray((acc / SUB).round().astype(np.uint8)).save(p, quality=93)
        else:
            pg.evaluate("t=>window.setT(t)", t); pg.screenshot(path=str(p), type="jpeg", quality=93)
    b.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(H / "renders" / "raw.mp4")], check=True)
print("ok", N)
