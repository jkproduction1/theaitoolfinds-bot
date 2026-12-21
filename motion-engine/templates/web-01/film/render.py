"""web-01 film: render frames/scene.html (three.js, window.setT) at 30 fps -> renders/raw.mp4 (silent). Resumable.
Real motion blur only where the camera speed-ramps (SUB sub-frames over a 180-degree shutter), one sample elsewhere (3D is slow).
python3 render.py [dur] [first] [last]   (frame range lets two processes share the work)"""
import sys, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
H = Path(__file__).parent; SC = H.parent / "frames" / "scene.html"
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0; N = int(DUR * 30)
A = int(sys.argv[2]) if len(sys.argv) > 2 else 0; B = int(sys.argv[3]) if len(sys.argv) > 3 else N - 1
BLUR = [(2.95, 3.8), (5.85, 6.5), (7.55, 8.1), (9.15, 9.7), (10.75, 11.55)]; SUB = 5; SHUTTER = 0.5
fr = H / "renders" / "frames"; fr.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(SC.resolve().as_uri()); pg.wait_for_function("document.title==='ok'", timeout=120000)
    tmp = fr / f"_sub{A}.png"
    for i in range(A, B + 1):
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
if len(list(fr.glob("f*.jpg"))) >= N:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-frames:v", str(N), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(H / "renders" / "raw.mp4")], check=True)
    print("ok", N)
else: print("partial", A, B)
